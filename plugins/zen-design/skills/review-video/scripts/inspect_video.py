#!/usr/bin/env python3
"""Deterministic video telemetry & keyframe extractor for the video-reviewer subagent.

Uses only the Python 3 standard library plus `ffprobe` / `ffmpeg` (when installed).
Outputs:
  - <out_dir>/report.json         Structured container, temporal, motion cadence, audio, and delivery-readiness telemetry
  - <out_dir>/overview_sheet.png  3x3 timestamped overview contact sheet
  - <out_dir>/keyframe_*.png      Full-resolution keyframes (hook, mid, cuts, end)
  - <out_dir>/cadence_burst_*.png Auto-extracted 12-frame native 1:1 strip on worst choppy motion run (if any)
  - <out_dir>/burst_sheet.png     Optional 8-frame micro-transition burst sheet (--burst START END)
  - <out_dir>/native_burst_*.png  Optional N consecutive native source frames (--native-burst START [COUNT])
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any


def run_cmd(cmd: list[str], timeout: int = 120) -> tuple[int, str, str]:
    proc = subprocess.run(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        timeout=timeout,
    )
    return proc.returncode, proc.stdout, proc.stderr


def parse_fraction(value: str | None) -> float | None:
    if not value or value in {"0/0", "N/A"}:
        return None
    if "/" in value:
        num, den = value.split("/", 1)
        try:
            den_f = float(den)
            return round(float(num) / den_f, 3) if den_f else None
        except ValueError:
            return None
    try:
        return round(float(value), 3)
    except ValueError:
        return None


def probe_video(ffprobe: str, video_path: Path) -> dict[str, Any]:
    code, out, err = run_cmd(
        [
            ffprobe,
            "-v",
            "error",
            "-print_format",
            "json",
            "-show_format",
            "-show_streams",
            str(video_path),
        ]
    )
    if code != 0:
        raise RuntimeError(f"ffprobe failed ({code}): {err.strip()}")
    data = json.loads(out)

    fmt = data.get("format", {})
    streams = data.get("streams", [])
    v_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    a_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)

    duration = float(fmt.get("duration") or (v_stream or {}).get("duration") or 0.0)
    size_bytes = int(fmt.get("size") or video_path.stat().st_size)

    video_info: dict[str, Any] = {}
    if v_stream:
        width = int(v_stream.get("width") or 0)
        height = int(v_stream.get("height") or 0)
        fps = parse_fraction(v_stream.get("avg_frame_rate")) or parse_fraction(
            v_stream.get("r_frame_rate")
        )
        video_info = {
            "codec": v_stream.get("codec_name"),
            "profile": v_stream.get("profile"),
            "pix_fmt": v_stream.get("pix_fmt"),
            "width": width,
            "height": height,
            "aspect_ratio": round(width / height, 3) if width and height else None,
            "fps": fps,
            "nb_frames": int(v_stream["nb_frames"])
            if str(v_stream.get("nb_frames", "")).isdigit()
            else None,
            "bit_rate_kbps": round(int(v_stream["bit_rate"]) / 1000, 1)
            if str(v_stream.get("bit_rate", "")).isdigit()
            else None,
        }

    audio_info: dict[str, Any] | None = None
    if a_stream:
        audio_info = {
            "codec": a_stream.get("codec_name"),
            "sample_rate_hz": int(a_stream["sample_rate"])
            if str(a_stream.get("sample_rate", "")).isdigit()
            else None,
            "channels": a_stream.get("channels"),
            "duration_s": round(float(a_stream.get("duration") or duration), 3),
            "bit_rate_kbps": round(int(a_stream["bit_rate"]) / 1000, 1)
            if str(a_stream.get("bit_rate", "")).isdigit()
            else None,
        }

    return {
        "file": str(video_path.resolve()),
        "file_size_mb": round(size_bytes / (1024 * 1024), 3),
        "duration_s": round(duration, 3),
        "format": fmt.get("format_name"),
        "video": video_info,
        "audio": audio_info,
    }


def analyze_temporal_video(ffmpeg: str, video_path: Path, duration: float) -> dict[str, Any]:
    """Detect black frames, frozen segments, and top visual scene transitions."""
    vf = "blackdetect=d=0.1:pix_th=0.10,freezedetect=n=-50dB:d=0.45,scdet=t=12"
    code, _, err = run_cmd(
        [ffmpeg, "-hide_banner", "-i", str(video_path), "-vf", vf, "-an", "-f", "null", "-"],
        timeout=180,
    )
    if code != 0:
        return {"error": f"temporal filter pass failed ({code})", "stderr_tail": err[-400:]}

    black_segments = [
        {
            "start_s": round(float(m.group(1)), 3),
            "end_s": round(float(m.group(2)), 3),
            "duration_s": round(float(m.group(3)), 3),
        }
        for m in re.finditer(
            r"black_start:([\d.]+)\s+black_end:([\d.]+)\s+black_duration:([\d.]+)", err
        )
    ]

    frozen_segments: list[dict[str, float]] = []
    pending_start: float | None = None
    pending_duration: float | None = None
    for line in err.splitlines():
        if "freeze_start:" in line:
            m = re.search(r"freeze_start:\s*([\d.]+)", line)
            if m:
                if pending_start is not None:
                    end_f = duration
                    frozen_segments.append(
                        {
                            "start_s": round(pending_start, 3),
                            "end_s": round(end_f, 3),
                            "duration_s": round(max(0.0, end_f - pending_start), 3),
                        }
                    )
                pending_start = float(m.group(1))
                pending_duration = None
        elif "freeze_duration:" in line:
            m = re.search(r"freeze_duration:\s*([\d.]+)", line)
            if m:
                pending_duration = float(m.group(1))
        elif "freeze_end:" in line:
            m = re.search(r"freeze_end:\s*([\d.]+)", line)
            if m and pending_start is not None:
                end_f = float(m.group(1))
                dur_f = pending_duration if pending_duration is not None else max(0.0, end_f - pending_start)
                frozen_segments.append(
                    {
                        "start_s": round(pending_start, 3),
                        "end_s": round(end_f, 3),
                        "duration_s": round(dur_f, 3),
                    }
                )
                pending_start = None
                pending_duration = None
    if pending_start is not None:
        frozen_segments.append(
            {
                "start_s": round(pending_start, 3),
                "end_s": round(duration, 3),
                "duration_s": round(max(0.0, duration - pending_start), 3),
            }
        )

    scene_cuts: list[dict[str, float]] = []
    for m in re.finditer(r"lavfi\.scd\.score:\s*([\d.]+),\s*lavfi\.scd\.time:\s*([\d.]+)", err):
        scene_cuts.append({"time_s": round(float(m.group(2)), 3), "score": round(float(m.group(1)), 2)})
    scene_cuts.sort(key=lambda c: c["score"], reverse=True)

    return {
        "black_segments": black_segments,
        "frozen_segments": frozen_segments,
        "scene_cuts_top": scene_cuts[:8],
    }


def analyze_motion_cadence(
    ffmpeg: str, video_path: Path, nominal_fps: float | None
) -> dict[str, Any]:
    """Measure true effective unique FPS during active motion runs to catch frame duplication / judder.

    Uses C/SIMD `tblend=all_mode=difference` at 480x270 grayscale so even small moving objects
    (like a 26px mouse cursor) register cleanly while completing in <1s for typical 10-20s clips.
    Bridges gaps up to ~55ms (3 frames at 60fps) so 15-30fps frame-duplication stutter is captured
    inside a single motion run without falsely bridging intentional >=65ms human hover/click pauses.
    """
    nom_fps = float(nominal_fps) if nominal_fps and nominal_fps > 0 else 60.0
    w, h = 480, 270
    stride = w * h
    thresh_table = bytes(1 if i >= 12 else 0 for i in range(256))

    proc = subprocess.run(
        [
            ffmpeg,
            "-hide_banner",
            "-v",
            "error",
            "-i",
            str(video_path),
            "-vf",
            f"scale={w}:{h},format=gray,tblend=all_mode=difference",
            "-an",
            "-f",
            "rawvideo",
            "-",
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=180,
    )
    if proc.returncode != 0:
        return {"error": f"cadence diff pass failed ({proc.returncode})", "stderr_tail": proc.stderr.decode("utf-8", "replace")[-400:]}

    raw = proc.stdout
    n_frames = len(raw) // stride
    if n_frames < 5:
        return {"nominal_fps": round(nom_fps, 2), "frames_analyzed": n_frames, "active_runs": [], "stutter_runs": []}

    counts = [
        raw[i * stride : (i + 1) * stride].translate(thresh_table).count(1)
        for i in range(n_frames)
    ]

    # >=15 changed pixels at 480x270 cleanly catches a moving cursor while ignoring 1-2px codec shimmer.
    active_px = 15
    max_bridge = max(2, round(nom_fps * 0.055))
    min_run_frames = max(12, round(nom_fps * 0.25))

    runs: list[tuple[int, int]] = []
    start: int | None = None
    last_active: int | None = None
    for i, c in enumerate(counts):
        if c >= active_px:
            if start is None:
                start = i
            last_active = i
        elif start is not None and last_active is not None and (i - last_active) > max_bridge:
            if (last_active - start + 1) >= min_run_frames:
                runs.append((start, last_active))
            start = None
            last_active = None
    if start is not None and last_active is not None and (last_active - start + 1) >= min_run_frames:
        runs.append((start, last_active))

    run_reports: list[dict[str, Any]] = []
    tot_span = 0
    tot_upd = 0
    stutter_fps_cutoff = nom_fps * 0.78

    for a, b in runs:
        seg = counts[a : b + 1]
        span = len(seg)
        upd = sum(1 for c in seg if c >= active_px)
        tot_span += span
        tot_upd += upd
        eff_fps = round((upd / span) * nom_fps, 1)
        dup_pct = round((1.0 - upd / span) * 100.0, 1)
        cur_dup = 0
        max_dup = 0
        for c in seg:
            if c < active_px:
                cur_dup += 1
                if cur_dup > max_dup:
                    max_dup = cur_dup
            else:
                cur_dup = 0
        run_reports.append(
            {
                "start_s": round(a / nom_fps, 2),
                "end_s": round(b / nom_fps, 2),
                "duration_s": round(span / nom_fps, 2),
                "effective_fps": eff_fps,
                "dup_pct": dup_pct,
                "max_dup_run": max_dup,
            }
        )

    overall_eff_fps = round((tot_upd / tot_span) * nom_fps, 1) if tot_span else None
    overall_dup_pct = round((1.0 - tot_upd / tot_span) * 100.0, 1) if tot_span else None
    stutter_runs = [
        r for r in run_reports if r["effective_fps"] < stutter_fps_cutoff and r["duration_s"] >= 0.35
    ]
    stutter_runs_sorted = sorted(stutter_runs, key=lambda r: r["effective_fps"])
    worst_run = min(run_reports, key=lambda r: r["effective_fps"]) if run_reports else None

    return {
        "nominal_fps": round(nom_fps, 2),
        "frames_analyzed": n_frames,
        "overall_effective_fps": overall_eff_fps,
        "overall_dup_pct": overall_dup_pct,
        "active_runs_count": len(run_reports),
        "stutter_runs_count": len(stutter_runs),
        "worst_run": worst_run,
        "stutter_runs": stutter_runs_sorted[:6],
    }


def build_native_frame_strip(
    ffmpeg: str,
    video_path: Path,
    start_s: float,
    count: int,
    out_path: Path,
    tile_width: int = 480,
    with_timestamps: bool = True,
) -> bool:
    """Extract `count` consecutive 1:1 native source frames (no fps resampling) to expose frame duplication/judder."""
    count = max(4, min(24, count))
    cols = 4
    rows = (count + cols - 1) // cols
    filters = [f"scale={tile_width}:-2"]
    if with_timestamps:
        if start_s > 0:
            filters.append(f"setpts=PTS+{start_s:.3f}/TB")
        filters.append(
            "drawtext=text='%{pts\\:hms} #%{n}':x=8:y=8:fontsize=16:fontcolor=white:"
            "box=1:boxcolor=black@0.65:boxborderw=3"
        )
    filters.append(f"tile={cols}x{rows}:padding=4:margin=4:color=0x111111")
    code, _, _ = run_cmd(
        [
            ffmpeg,
            "-hide_banner",
            "-y",
            "-ss",
            f"{max(0.0, start_s):.3f}",
            "-i",
            str(video_path),
            "-vf",
            ",".join(filters),
            "-frames:v",
            "1",
            str(out_path),
        ]
    )
    return code == 0 and out_path.exists()


def analyze_audio(ffmpeg: str, video_path: Path, duration: float = 0.0) -> dict[str, Any]:
    """Measure loudness (LUFS), true peak, volume stats, silence gaps, and opening/tail 1s RMS."""
    af = "ebur128=peak=true,volumedetect,silencedetect=noise=-45dB:d=0.4"
    code, _, err = run_cmd(
        [ffmpeg, "-hide_banner", "-i", str(video_path), "-vn", "-af", af, "-f", "null", "-"],
        timeout=120,
    )
    if code != 0:
        return {"error": f"audio filter pass failed ({code})", "stderr_tail": err[-400:]}

    def match_float(pattern: str, text: str = err) -> float | None:
        matches = re.findall(pattern, text)
        return round(float(matches[-1]), 2) if matches else None

    def slice_rms_db(start_s: float, dur_s: float) -> float | None:
        c, _, e = run_cmd(
            [
                ffmpeg, "-hide_banner", "-ss", f"{max(0.0, start_s):.3f}", "-t", f"{dur_s:.3f}",
                "-i", str(video_path), "-vn", "-af", "volumedetect", "-f", "null", "-",
            ],
            timeout=30,
        )
        return match_float(r"mean_volume:\s*(-?[\d.]+)\s*dB", e) if c == 0 else None

    integrated_lufs = match_float(r"I:\s*(-?[\d.]+)\s*LUFS")
    lra_lu = match_float(r"LRA:\s*(-?[\d.]+)\s*LU")
    true_peak_dbtp = match_float(r"Peak:\s*(-?[\d.]+)\s*dBFS")
    mean_volume_db = match_float(r"mean_volume:\s*(-?[\d.]+)\s*dB")
    max_volume_db = match_float(r"max_volume:\s*(-?[\d.]+)\s*dB")
    open_1s_rms_db = slice_rms_db(0.0, min(1.0, duration if duration > 0 else 1.0))
    tail_1s_rms_db = slice_rms_db(max(0.0, duration - 1.0), 1.0) if duration >= 1.5 else None

    silences = [
        {
            "end_s": round(float(m.group(1)), 3),
            "duration_s": round(float(m.group(2)), 3),
        }
        for m in re.finditer(r"silence_end:\s*([\d.]+)\s*\|\s*silence_duration:\s*([\d.]+)", err)
    ]

    return {
        "integrated_lufs": integrated_lufs,
        "loudness_range_lu": lra_lu,
        "true_peak_dbtp": true_peak_dbtp,
        "mean_volume_db": mean_volume_db,
        "max_volume_db": max_volume_db,
        "open_1s_rms_db": open_1s_rms_db,
        "tail_1s_rms_db": tail_1s_rms_db,
        "clipping_risk": (true_peak_dbtp is not None and true_peak_dbtp > -1.0)
        or (max_volume_db is not None and max_volume_db >= -0.1),
        "silence_segments": silences[:10],
    }


def ffmpeg_has_drawtext(ffmpeg: str) -> bool:
    code, out, _ = run_cmd([ffmpeg, "-hide_banner", "-filters"])
    return code == 0 and "drawtext" in out


def extract_keyframe(ffmpeg: str, video_path: Path, timestamp: float, out_path: Path) -> bool:
    code, _, _ = run_cmd(
        [
            ffmpeg,
            "-hide_banner",
            "-y",
            "-ss",
            f"{max(0.0, timestamp):.3f}",
            "-i",
            str(video_path),
            "-frames:v",
            "1",
            str(out_path),
        ]
    )
    return code == 0 and out_path.exists()


def build_contact_sheet(
    ffmpeg: str,
    video_path: Path,
    start_s: float,
    end_s: float,
    cols: int,
    rows: int,
    out_path: Path,
    tile_width: int = 640,
    with_timestamps: bool = True,
) -> bool:
    span = max(0.05, end_s - start_s)
    total_frames = cols * rows
    fps = total_frames / span

    filters = [f"fps={fps:.4f}", f"scale={tile_width}:-2"]
    if with_timestamps:
        # Offset PTS by start_s so burst sheets display absolute video timestamps.
        if start_s > 0:
            filters.append(f"setpts=PTS+{start_s:.3f}/TB")
        filters.append(
            "drawtext=text='%{pts\\:hms}':x=10:y=10:fontsize=20:fontcolor=white:"
            "box=1:boxcolor=black@0.65:boxborderw=4"
        )
    filters.append(f"tile={cols}x{rows}:padding=4:margin=4:color=0x111111")

    code, _, _ = run_cmd(
        [
            ffmpeg,
            "-hide_banner",
            "-y",
            "-ss",
            f"{max(0.0, start_s):.3f}",
            "-to",
            f"{end_s:.3f}",
            "-i",
            str(video_path),
            "-vf",
            ",".join(filters),
            "-frames:v",
            "1",
            str(out_path),
        ]
    )
    return code == 0 and out_path.exists()


def build_vertical_safe_zone_sheet(
    ffmpeg: str,
    video_path: Path,
    duration: float,
    out_path: Path,
    tile_width: int = 360,
) -> bool:
    """Render a 3-tile vertical safe-zone sheet (hook, mid, late) using TRUE Universal Phone Safe Zones
    (iPhone 14/15/16 19.5:9 + Samsung/Pixel 20:9 aspect-fill crop + inward TikTok/Shorts/Reels HUD)."""
    if duration <= 0:
        return False
    times = [
        min(1.0, duration * 0.15),
        duration * 0.5,
        max(0.0, duration - 1.2),
    ]
    # True Universal Flagship Phone Hazard Zones on 1080x1920:
    # - Top HUD / Dynamic Island: y < 220 (11.46%)
    # - Bottom caption / nav bar: y > 1520 (79.17% -> 100%)
    # - Left/Right 20:9 & 19.5:9 phone-bezel aspect-fill crop: x < 108 (10.0%) and x > 972 (90.0%)
    # - Right TikTok/Reels action stack INSIDE cropped phone width: x > 805 (74.54%) below y = 880 (45.83%)
    # - Safe Lime Boxes (with >= 28px breathing margin inside bezel):
    #     Upper (y 220..880):  x = 136..944 (12.59% .. 87.41%, w = 74.82%)
    #     Lower (y 880..1500): x = 136..805 (12.59% .. 74.54%, w = 61.95%)
    safe_vf = (
        f"scale={tile_width}:-2:flags=lanczos,"
        "drawbox=x=0:y=0:w=iw:h=ih*0.1146:color=red@0.35:t=fill,"
        "drawbox=x=0:y=ih*0.7917:w=iw:h=ih*0.2084:color=red@0.35:t=fill,"
        "drawbox=x=0:y=ih*0.1146:w=iw*0.1000:h=ih*0.6771:color=orange@0.32:t=fill,"
        "drawbox=x=iw*0.9000:y=ih*0.1146:w=iw*0.1000:h=ih*0.6771:color=orange@0.32:t=fill,"
        "drawbox=x=iw*0.7454:y=ih*0.4583:w=iw*0.1546:h=ih*0.3334:color=red@0.35:t=fill,"
        "drawbox=x=iw*0.1259:y=ih*0.1146:w=iw*0.7482:h=ih*0.3437:color=lime@0.85:t=2,"
        "drawbox=x=iw*0.1259:y=ih*0.4583:w=iw*0.6195:h=ih*0.3229:color=lime@0.85:t=2"
    )
    cmd = [ffmpeg, "-y", "-v", "error"]
    for t in times:
        cmd.extend(["-ss", f"{t:.3f}", "-i", str(video_path)])
    filter_parts = [f"[{i}:v]{safe_vf}[t{i}]" for i in range(3)]
    filter_parts.append("[t0][t1][t2]hstack=inputs=3[out]")
    cmd.extend(["-filter_complex", ";".join(filter_parts), "-map", "[out]", "-frames:v", "1", str(out_path)])
    code, _, _ = run_cmd(cmd, timeout=90)
    return code == 0 and out_path.exists()


def build_phone_preview_sheet(
    ffmpeg: str,
    video_path: Path,
    duration: float,
    out_path: Path,
    with_labels: bool = False,
) -> bool:
    """Render a 2-row realistic flagship phone TikTok mockup preview:
    Row 1: 3 tiles of iPhone 14/15/16 (19.5:9, 390x844, crop=iw*0.8222, x=96..984) + Dynamic Island + TikTok HUD
    Row 2: 3 tiles of Android / Pixel (20:9, 390x867, crop=iw*0.8000, x=108..972) + punch-hole camera + TikTok HUD
    Sampled at hook, mid-zoom/caption, and thermal climax."""
    if duration <= 0:
        return False
    t_late = min(duration - 2.4, duration * 0.72) if duration > 3.2 else duration * 0.72
    times = [
        max(0.0, min(0.8, duration * 0.08)),
        max(0.0, duration * 0.50),
        max(0.0, t_late),
    ]

    def iphone_vf(ts: float) -> str:
        parts = [
            "crop=iw*0.8222:ih:(iw-iw*0.8222)/2:0",
            "scale=390:844:flags=lanczos",
            "format=rgb24",
            # Dynamic Island notch
            "drawbox=x=135:y=12:w=120:h=30:color=black@0.92:t=fill",
            # Top 'Following | For You' subtle bar
            "drawbox=x=105:y=56:w=180:h=22:color=white@0.22:t=fill",
            # Right TikTok action column (Avatar + Like + Comment + Bookmark + Share)
            "drawbox=x=330:y=396:w=46:h=46:color=white@0.28:t=fill",
            "drawbox=x=334:y=462:w=38:h=38:color=white@0.28:t=fill",
            "drawbox=x=334:y=520:w=38:h=38:color=white@0.28:t=fill",
            "drawbox=x=334:y=578:w=38:h=38:color=white@0.28:t=fill",
            "drawbox=x=334:y=636:w=38:h=38:color=white@0.28:t=fill",
            # Bottom username + 2-line caption + bottom nav bar
            "drawbox=x=14:y=690:w=270:h=18:color=white@0.26:t=fill",
            "drawbox=x=14:y=716:w=295:h=34:color=white@0.20:t=fill",
            "drawbox=x=0:y=778:w=390:h=66:color=black@0.85:t=fill",
            # Outer thin phone bezel divider
            "drawbox=x=0:y=0:w=390:h=844:color=gray@0.6:t=2",
        ]
        if with_labels:
            parts.append(
                f"drawtext=text='iPhone 19.5\\:9 (390x844)  {ts:.2f}s':x=14:y=802:fontsize=15:fontcolor=white@0.85"
            )
        return ",".join(parts)

    def android_vf(ts: float) -> str:
        parts = [
            "crop=iw*0.8000:ih:(iw-iw*0.8000)/2:0",
            "scale=390:867:flags=lanczos",
            "format=rgb24",
            # Centered punch-hole selfie camera
            "drawbox=x=185:y=14:w=20:h=20:color=black@0.94:t=fill",
            # Top 'Following | For You' subtle bar
            "drawbox=x=105:y=56:w=180:h=22:color=white@0.22:t=fill",
            # Right TikTok action column (Avatar + Like + Comment + Bookmark + Share)
            "drawbox=x=330:y=414:w=46:h=46:color=white@0.28:t=fill",
            "drawbox=x=334:y=480:w=38:h=38:color=white@0.28:t=fill",
            "drawbox=x=334:y=538:w=38:h=38:color=white@0.28:t=fill",
            "drawbox=x=334:y=596:w=38:h=38:color=white@0.28:t=fill",
            "drawbox=x=334:y=654:w=38:h=38:color=white@0.28:t=fill",
            # Bottom username + 2-line caption + bottom nav bar
            "drawbox=x=14:y=712:w=270:h=18:color=white@0.26:t=fill",
            "drawbox=x=14:y=738:w=295:h=34:color=white@0.20:t=fill",
            "drawbox=x=0:y=801:w=390:h=66:color=black@0.85:t=fill",
            # Outer thin phone bezel divider
            "drawbox=x=0:y=0:w=390:h=867:color=gray@0.6:t=2",
        ]
        if with_labels:
            parts.append(
                f"drawtext=text='Android 20\\:9 (390x867)  {ts:.2f}s':x=14:y=825:fontsize=15:fontcolor=white@0.85"
            )
        return ",".join(parts)

    cmd = [ffmpeg, "-y", "-v", "error"]
    for t in times:
        cmd.extend(["-ss", f"{t:.3f}", "-i", str(video_path)])

    filter_parts: list[str] = []
    for i, t in enumerate(times):
        filter_parts.append(f"[{i}:v]split=2[s{i}a][s{i}b]")
        filter_parts.append(f"[s{i}a]{iphone_vf(t)}[ip{i}]")
        filter_parts.append(f"[s{i}b]{android_vf(t)}[an{i}]")
    filter_parts.append("[ip0][ip1][ip2]hstack=inputs=3[row1]")
    filter_parts.append("[an0][an1][an2]hstack=inputs=3[row2]")
    filter_parts.append("[row1][row2]vstack=inputs=2[out]")

    cmd.extend(["-filter_complex", ";".join(filter_parts), "-map", "[out]", "-frames:v", "1", str(out_path)])
    code, _, _ = run_cmd(cmd, timeout=90)
    return code == 0 and out_path.exists()


def evaluate_x_checks(
    meta: dict[str, Any],
    temporal: dict[str, Any],
    cadence: dict[str, Any] | None,
    audio: dict[str, Any] | None,
) -> list[str]:
    warnings: list[str] = []
    dur = meta.get("duration_s") or 0.0
    v = meta.get("video") or {}
    is_vertical = (v.get("height") or 0) > (v.get("width") or 0)

    if dur <= 0:
        warnings.append("Duration is 0s or unreadable.")
    elif is_vertical and dur > 48.0:
        warnings.append(
            f"Vertical Short is {dur:.1f}s (exceeds 15-48s TikTok/Shorts/Reels retention sweet spot; verify every 3-4s adds a visual beat)."
        )
    elif not is_vertical and dur > 35.0:
        warnings.append(
            f"Clip is {dur:.1f}s (exceeds 15-35s showcase range; verify every bar earns its runtime)."
        )

    if v.get("codec") and v["codec"] != "h264":
        warnings.append(f"Video codec is '{v['codec']}' (H.264 / yuv420p is safest for TikTok/Shorts/Reels/web uploads).")
    if v.get("pix_fmt") and v["pix_fmt"] != "yuv420p":
        warnings.append(f"Pixel format is '{v['pix_fmt']}' (yuv420p avoids mobile/platform playback quirks).")
    if v.get("fps") and v["fps"] < 29.5:
        warnings.append(f"Low frame rate ({v['fps']} fps); prefer 60 fps for motion graphics or UI captures.")

    if cadence and not cadence.get("error"):
        nom = cadence.get("nominal_fps") or 0.0
        eff = cadence.get("overall_effective_fps")
        dup = cadence.get("overall_dup_pct")
        if nom >= 45.0 and eff is not None and eff < nom * 0.78:
            warnings.append(
                f"CHOPPY CADENCE / FRAME DUPLICATION: effective motion rate is only {eff} fps vs {nom:.0f} nominal fps "
                f"({dup}% duplicated frames across active motion; likely capture encoder drop or seek stutter)."
            )
        for sr in cadence.get("stutter_runs", [])[:3]:
            warnings.append(
                f"Stutter window {sr['start_s']:.2f}s-{sr['end_s']:.2f}s ({sr['duration_s']:.2f}s): "
                f"{sr['effective_fps']} effective fps vs {nom:.0f} nominal ({sr['dup_pct']}% duplicated frames, "
                f"max {sr['max_dup_run']} consecutive duplicate frames)."
            )

    for seg in temporal.get("black_segments", []):
        if seg["start_s"] < 0.5:
            warnings.append(f"Black frame at opening ({seg['start_s']}s-{seg['end_s']}s) hurts the X scroll hook.")
        else:
            warnings.append(f"Black segment detected ({seg['start_s']}s-{seg['end_s']}s).")

    for seg in temporal.get("frozen_segments", []):
        if seg["duration_s"] >= 0.8:
            warnings.append(
                f"Static/frozen segment of {seg['duration_s']}s ({seg['start_s']}s-{seg['end_s']}s)."
            )

    if audio and audio.get("clipping_risk"):
        warnings.append(
            f"Audio clipping risk (true peak {audio.get('true_peak_dbtp')} dBTP / max {audio.get('max_volume_db')} dB)."
        )
    if is_vertical and audio and not audio.get("error"):
        lufs = audio.get("integrated_lufs")
        open_db = audio.get("open_1s_rms_db")
        tail_db = audio.get("tail_1s_rms_db")
        if lufs is not None and lufs < -18.5:
            warnings.append(
                f"Quiet vertical mix ({lufs} LUFS; viral 10M+ corpus sits at -17.7 to -13.3 LUFS, target -15 LUFS)."
            )
        if open_db is not None and open_db < -24.0:
            warnings.append(
                f"Weak 0:00-1:00 opening audio energy ({open_db} dB RMS; 85% of 10M+ hits exceed -22 dB in first 1s)."
            )
        if tail_db is not None and tail_db < -30.0:
            warnings.append(
                f"Quiet/faded final 1s tail ({tail_db} dB RMS; 52% of 10M+ hits end hot >= -25 dB via hard cut/loop)."
            )

    return warnings


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract deterministic telemetry & keyframes for video review.")
    parser.add_argument("video", help="Path to video file (.mp4, .mov, .webm, etc.)")
    parser.add_argument("--out-dir", help="Output directory for report.json and PNGs")
    parser.add_argument(
        "--burst",
        nargs=2,
        type=float,
        metavar=("START_S", "END_S"),
        help="Optional transition window (seconds) to render an 8-frame high-density burst sheet",
    )
    parser.add_argument(
        "--native-burst",
        nargs="+",
        type=float,
        metavar="START_S",
        help="Optional START_S [COUNT=12] to render consecutive 1:1 native source frames (exposes cursor jumps / frame duplication)",
    )
    args = parser.parse_args()

    video_path = Path(args.video).expanduser()
    if not video_path.exists():
        print(json.dumps({"error": f"Video file not found: {video_path}"}), file=sys.stderr)
        return 1

    slug = re.sub(r"[^a-zA-Z0-9._-]+", "_", video_path.stem)[:48]
    out_dir = Path(args.out_dir) if args.out_dir else Path(tempfile.mkdtemp(prefix=f"video-reviewer-{slug}-"))
    out_dir.mkdir(parents=True, exist_ok=True)

    ffprobe = shutil.which("ffprobe")
    ffmpeg = shutil.which("ffmpeg")

    if not ffprobe or not ffmpeg:
        report = {
            "file": str(video_path.resolve()),
            "file_size_mb": round(video_path.stat().st_size / (1024 * 1024), 3),
            "tools_available": {"ffprobe": bool(ffprobe), "ffmpeg": bool(ffmpeg)},
            "warnings": [
                "ffprobe/ffmpeg not found on PATH; telemetry and keyframe extraction skipped. "
                "Inspect the video natively with view_file and flag missing deterministic telemetry."
            ],
            "artifacts": {"out_dir": str(out_dir)},
        }
        (out_dir / "report.json").write_text(json.dumps(report, indent=2))
        print(json.dumps(report, indent=2))
        return 0

    meta = probe_video(ffprobe, video_path)
    duration = meta["duration_s"]
    temporal = analyze_temporal_video(ffmpeg, video_path, duration)
    cadence = analyze_motion_cadence(ffmpeg, video_path, (meta.get("video") or {}).get("fps"))
    audio = analyze_audio(ffmpeg, video_path, duration) if meta.get("audio") else None
    has_drawtext = ffmpeg_has_drawtext(ffmpeg)

    artifacts: dict[str, Any] = {"out_dir": str(out_dir), "keyframes": []}

    if duration > 0:
        v_meta = meta.get("video") or {}
        is_vertical = (v_meta.get("height") or 0) > (v_meta.get("width") or 0)
        overview_path = out_dir / "overview_sheet.png"
        if build_contact_sheet(
            ffmpeg,
            video_path,
            start_s=0.0,
            end_s=duration,
            cols=3,
            rows=3,
            out_path=overview_path,
            tile_width=360 if is_vertical else 640,
            with_timestamps=has_drawtext,
        ):
            artifacts["overview_sheet"] = str(overview_path)

        if is_vertical:
            safe_zone_path = out_dir / "safe_zone_sheet.png"
            if build_vertical_safe_zone_sheet(ffmpeg, video_path, duration, safe_zone_path):
                artifacts["safe_zone_sheet"] = str(safe_zone_path)
            phone_preview_path = out_dir / "phone_preview.png"
            if build_phone_preview_sheet(ffmpeg, video_path, duration, phone_preview_path, with_labels=has_drawtext):
                artifacts["phone_preview"] = str(phone_preview_path)

        # Full-resolution keyframes at hook, early beat, mid, top scene cut, and end.
        sample_points: list[tuple[str, float]] = [
            ("open", min(0.05, duration * 0.05)),
            ("hook_1s", min(1.0, duration * 0.2)),
            ("mid", duration * 0.5),
            ("end", max(0.0, duration - 0.1)),
        ]
        top_cuts = temporal.get("scene_cuts_top") or []
        for idx, cut in enumerate(top_cuts[:2], start=1):
            t_cut = min(duration - 0.05, cut["time_s"] + 0.08)
            if t_cut > 0.2 and all(abs(t_cut - existing_t) > 0.35 for _, existing_t in sample_points):
                sample_points.append((f"cut{idx}", t_cut))

        for label, ts in sorted(sample_points, key=lambda x: x[1]):
            kf_path = out_dir / f"keyframe_{label}_{ts:.2f}s.png"
            if extract_keyframe(ffmpeg, video_path, ts, kf_path):
                artifacts["keyframes"].append({"label": label, "time_s": round(ts, 3), "path": str(kf_path)})

        if args.burst:
            b_start, b_end = max(0.0, args.burst[0]), min(duration, args.burst[1])
            if b_end > b_start:
                burst_path = out_dir / f"burst_{b_start:.2f}s_{b_end:.2f}s.png"
                if build_contact_sheet(
                    ffmpeg,
                    video_path,
                    start_s=b_start,
                    end_s=b_end,
                    cols=4,
                    rows=2,
                    out_path=burst_path,
                    tile_width=540,
                    with_timestamps=has_drawtext,
                ):
                    artifacts["burst_sheet"] = str(burst_path)

        if cadence and cadence.get("stutter_runs"):
            worst = cadence["stutter_runs"][0]
            # Sample 12 consecutive native frames near the middle of the worst stutter window
            mid_stutter = min(max(0.0, duration - 0.25), worst["start_s"] + worst["duration_s"] * 0.3)
            cadence_path = out_dir / f"cadence_burst_{mid_stutter:.2f}s.png"
            if build_native_frame_strip(
                ffmpeg,
                video_path,
                start_s=mid_stutter,
                count=12,
                out_path=cadence_path,
                tile_width=480,
                with_timestamps=has_drawtext,
            ):
                artifacts["cadence_burst"] = str(cadence_path)

        if args.native_burst:
            nb_start = max(0.0, args.native_burst[0])
            nb_count = int(args.native_burst[1]) if len(args.native_burst) >= 2 else 12
            nb_path = out_dir / f"native_burst_{nb_start:.2f}s_{nb_count}f.png"
            if build_native_frame_strip(
                ffmpeg,
                video_path,
                start_s=nb_start,
                count=nb_count,
                out_path=nb_path,
                tile_width=480,
                with_timestamps=has_drawtext,
            ):
                artifacts["native_burst"] = str(nb_path)

    warnings = evaluate_x_checks(meta, temporal, cadence, audio)

    report = {
        "meta": meta,
        "temporal": temporal,
        "motion_cadence": cadence,
        "audio": audio,
        "warnings": warnings,
        "artifacts": artifacts,
    }
    report_path = out_dir / "report.json"
    report_path.write_text(json.dumps(report, indent=2))
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
