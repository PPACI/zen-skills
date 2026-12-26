#!/usr/bin/env python3
"""Generic Apple Books-ready EPUB 3 builder & validator (Ligne Claire Éditoriale style).

Usage:
  python3 build_epub.py book.json --out /path/to/output.epub

Manifest schema (book.json):
{
  "title": "Book Title",
  "author": "Author Name",
  "language": "fr",
  "description": "Short summary",
  "cover": "/abs/or/rel/path/to/cover.jpg",
  "cover_alt": "Cover description",
  "images": {
    "img-ecosystem": "/abs/or/rel/path/to/plate1.jpg"
  },
  "chapters": [
    {
      "id": "ch01",
      "title": "1. Chapter Title",
      "body_html": "<h1>...</h1><p>...</p>"
    }
  ]
}
Inside chapter body_html, reference images as `images/<key>.jpg`.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import uuid
import xml.etree.ElementTree as ET
import zipfile

LIGNE_CLAIRE_CSS = """\
@charset "UTF-8";

:root {
  color-scheme: light dark;
}

body {
  font-family: -apple-system, "SF Pro Text", "Helvetica Neue", Helvetica, Arial, sans-serif;
  line-height: 1.64;
  color: #18181B;
  margin: 0;
  padding: 0 4.5%;
  -webkit-hyphens: auto;
  hyphens: auto;
}

h1 {
  font-family: "New York", "Iowan Old Style", Georgia, "Times New Roman", serif;
  font-size: 1.8em;
  font-weight: 700;
  letter-spacing: -0.02em;
  line-height: 1.16;
  color: #18181B;
  margin: 0.35em 0 0.75em 0;
  padding-bottom: 0.38em;
  border-bottom: 1.5px solid #18181B;
}

h2 {
  font-family: "New York", "Iowan Old Style", Georgia, "Times New Roman", serif;
  font-size: 1.28em;
  font-weight: 700;
  letter-spacing: -0.01em;
  line-height: 1.24;
  color: #18181B;
  margin: 1.45em 0 0.5em 0;
  page-break-after: avoid;
}

h3 {
  font-family: -apple-system, "SF Pro Display", "Helvetica Neue", sans-serif;
  font-size: 1.02em;
  font-weight: 700;
  color: #1D4ED8;
  margin: 1.1em 0 0.35em 0;
  page-break-after: avoid;
}

p {
  margin: 0.55em 0;
}

ul, ol {
  margin: 0.5em 0 0.85em 0;
  padding-left: 1.35em;
}

li {
  margin: 0.34em 0;
}

.kicker {
  display: inline-block;
  font-size: 0.72em;
  font-weight: 800;
  letter-spacing: 0.09em;
  text-transform: uppercase;
  color: #1D4ED8;
  margin-bottom: 0.28em;
}

.callout {
  background-color: #FAFAFA;
  border: 1px solid #E4E4E7;
  border-left: 3.5px solid #18181B;
  border-radius: 6px;
  padding: 0.85em 1.05em;
  margin: 1.05em 0;
  page-break-inside: avoid;
}

.callout-blue {
  background-color: #F8FAFF;
  border-color: #DBEAFE;
  border-left: 3.5px solid #1D4ED8;
}

.callout-red {
  background-color: #FEF7F7;
  border-color: #FECACA;
  border-left: 3.5px solid #DC2626;
}

.callout-dark {
  background-color: #1D1D1F;
  color: #FFFFFF;
  border: 1px solid #1D1D1F;
  border-left: 3.5px solid #93C5FD;
  border-radius: 8px;
  padding: 0.95em 1.15em;
  margin: 1.05em 0;
  page-break-inside: avoid;
}

.callout-dark strong {
  color: #93C5FD;
}

.callout-title {
  font-size: 0.76em;
  font-weight: 800;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  margin: 0 0 0.38em 0;
  color: #52525B;
}

.callout-blue .callout-title { color: #1D4ED8; }
.callout-red .callout-title { color: #DC2626; }
.callout-dark .callout-title { color: #93C5FD; }

figure {
  margin: 1.15em 0;
  padding: 0.55em;
  background-color: #FAFAFA;
  border: 1px solid #18181B;
  border-radius: 6px;
  text-align: center;
  page-break-inside: avoid;
}

figure img {
  max-width: 100%;
  height: auto;
  display: block;
  margin: 0 auto;
  border-radius: 3px;
}

figcaption {
  font-size: 0.82em;
  color: #3F3F46;
  margin-top: 0.55em;
  padding-top: 0.45em;
  border-top: 1px solid #E4E4E7;
  line-height: 1.44;
  text-align: left;
}

table {
  width: 100%;
  border-collapse: collapse;
  margin: 0.95em 0;
  font-size: 0.87em;
  page-break-inside: avoid;
}

th {
  background-color: #18181B;
  color: #FFFFFF;
  text-align: left;
  font-weight: 700;
  padding: 0.55em 0.65em;
  border: 1px solid #18181B;
}

td {
  padding: 0.5em 0.65em;
  border: 1px solid #E4E4E7;
  vertical-align: top;
}

tr:nth-child(even) td {
  background-color: #FAFAFA;
}

.badge {
  display: inline-block;
  font-size: 0.78em;
  font-weight: 700;
  padding: 0.12em 0.48em;
  border-radius: 4px;
  vertical-align: baseline;
}

.badge-dark { background-color: #18181B; color: #FFFFFF; }
.badge-blue { background-color: #EFF6FF; color: #1D4ED8; border: 1px solid #BFDBFE; }
.badge-red { background-color: #FFFFFF; color: #DC2626; border: 1.5px solid #DC2626; }
.badge-green { background-color: #ECFDF5; color: #047857; border: 1px solid #A7F3D0; }

code {
  font-family: "SF Mono", Menlo, Monaco, Consolas, monospace;
  font-size: 0.86em;
  background-color: #F4F4F5;
  padding: 0.1em 0.32em;
  border-radius: 3px;
}

.qa-card {
  background-color: #FFFFFF;
  border: 1px solid #D4D4D8;
  border-top: 2.5px solid #18181B;
  border-radius: 6px;
  padding: 0.82em 1em;
  margin: 0.85em 0;
  page-break-inside: avoid;
}

.qa-q {
  font-family: "New York", "Iowan Old Style", Georgia, serif;
  font-weight: 700;
  color: #18181B;
  margin: 0 0 0.42em 0;
}

.qa-a {
  margin: 0;
  color: #3F3F46;
}

.cover-body {
  margin: 0;
  padding: 0;
  text-align: center;
}

.cover-body img {
  max-width: 100%;
  max-height: 98vh;
  height: auto;
  display: block;
  margin: 0 auto;
}

@media (prefers-color-scheme: dark) {
  body { color: #F4F4F5; }
  h1, h2 { color: #FFFFFF; border-bottom-color: #52525B; }
  h3, .kicker { color: #93C5FD; }
  .callout { background-color: #27272A; border-color: #3F3F46; border-left-color: #F4F4F5; }
  .callout-blue { background-color: #1E293B; border-color: #1D4ED8; border-left-color: #60A5FA; }
  .callout-red { background-color: #2A1618; border-color: #991B1B; border-left-color: #F87171; }
  .callout-title { color: #D4D4D8; }
  .callout-blue .callout-title { color: #93C5FD; }
  .callout-red .callout-title { color: #FCA5A5; }
  figure { background-color: #FAFAFA; border-color: #52525B; }
  figcaption { color: #27272A; border-top-color: #D4D4D8; }
  th { background-color: #27272A; border-color: #52525B; }
  td { border-color: #3F3F46; }
  tr:nth-child(even) td { background-color: #1F1F23; }
  code { background-color: #27272A; color: #E4E4E7; }
  .qa-card { background-color: #27272A; border-color: #3F3F46; border-top-color: #93C5FD; }
  .qa-q { color: #FFFFFF; }
  .qa-a { color: #D4D4D8; }
}
"""


def xhtml_doc(title: str, body: str, lang: str, body_class: str = "") -> str:
    cls = f' class="{body_class}"' if body_class else ""
    safe_title = html.escape(title)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="{lang}" lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <title>{safe_title}</title>
  <link rel="stylesheet" type="text/css" href="styles.css" />
</head>
<body{cls}>
{body}
</body>
</html>
"""


def optimize_image(src: pathlib.Path, dst: pathlib.Path, max_dim: int) -> None:
    if not src.exists():
        raise FileNotFoundError(f"Missing image: {src}")
    if shutil.which("sips"):
        subprocess.run(
            [
                "sips",
                "-s",
                "format",
                "jpeg",
                "-s",
                "formatOptions",
                "88",
                "-Z",
                str(max_dim),
                str(src),
                "--out",
                str(dst),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        return
    try:
        from PIL import Image  # type: ignore

        with Image.open(src) as im:
            im = im.convert("RGB")
            im.thumbnail((max_dim, max_dim))
            im.save(dst, format="JPEG", quality=88, optimize=True)
            return
    except ImportError:
        shutil.copy2(src, dst)


def validate_epub(epub_path: pathlib.Path) -> tuple[int, int, int]:
    with zipfile.ZipFile(epub_path) as zf:
        infos = zf.infolist()
        if not infos or infos[0].filename != "mimetype" or infos[0].compress_type != zipfile.ZIP_STORED:
            raise ValueError("EPUB spec violation: mimetype must be first entry and ZIP_STORED")
        if zf.read("mimetype") != b"application/epub+zip":
            raise ValueError("EPUB spec violation: invalid mimetype content")
        names = {i.filename for i in infos}
        xml_count = 0
        img_count = 0
        for info in infos:
            if info.filename.endswith((".xml", ".opf", ".ncx", ".xhtml")):
                root = ET.fromstring(zf.read(info.filename))
                for el in root.iter():
                    if el.tag.endswith("img"):
                        src = el.attrib.get("src", "")
                        if f"OEBPS/{src}" not in names:
                            raise ValueError(f"Missing referenced image OEBPS/{src} in {info.filename}")
                xml_count += 1
            elif info.filename.endswith((".jpg", ".jpeg", ".png")):
                if info.file_size < 10_000:
                    raise ValueError(f"Suspiciously small image ({info.file_size} B): {info.filename}")
                img_count += 1
        return len(infos), xml_count, img_count


def build_from_manifest(manifest_path: pathlib.Path, out_path: pathlib.Path) -> None:
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    base_dir = manifest_path.parent
    lang = data.get("language", "en")
    title = data["title"]
    author = data.get("author", "")
    description = data.get("description", "")
    chapters = data["chapters"]
    css_text = LIGNE_CLAIRE_CSS
    if data.get("custom_css_path"):
        css_text = (base_dir / data["custom_css_path"]).read_text(encoding="utf-8")

    with tempfile.TemporaryDirectory() as tmp:
        opt_dir = pathlib.Path(tmp)
        optimized: list[tuple[str, str, pathlib.Path]] = []

        cover_src = (base_dir / data["cover"]).resolve()
        cover_dst = opt_dir / "cover.jpg"
        optimize_image(cover_src, cover_dst, max_dim=1200)
        optimized.append(("cover", "cover.jpg", cover_dst))

        for img_id, raw_path in data.get("images", {}).items():
            src = (base_dir / raw_path).resolve()
            dst = opt_dir / f"{img_id}.jpg"
            optimize_image(src, dst, max_dim=1600)
            optimized.append((img_id, f"{img_id}.jpg", dst))

        book_uuid = str(uuid.uuid4())
        modified = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

        container_xml = """<?xml version="1.0" encoding="UTF-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles>
    <rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml" />
  </rootfiles>
</container>
"""
        ibooks_xml = """<?xml version="1.0" encoding="UTF-8"?>
<display_options>
  <platform name="*">
    <option name="specified-fonts">true</option>
  </platform>
</display_options>
"""
        cover_alt = html.escape(data.get("cover_alt", f"Cover — {title}"))
        cover_xhtml = xhtml_doc(
            f"Cover — {title}",
            f'<img src="images/cover.jpg" alt="{cover_alt}" />',
            lang=lang,
            body_class="cover-body",
        )

        toc_heading = "Sommaire" if lang.startswith("fr") else "Contents"
        nav_items = "\n".join(
            f'        <li><a href="{c["id"]}.xhtml">{html.escape(c["title"])}</a></li>'
            for c in chapters
        )
        nav_xhtml = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="{lang}" lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <title>{toc_heading}</title>
  <link rel="stylesheet" type="text/css" href="styles.css" />
</head>
<body>
  <nav epub:type="toc" id="toc">
    <h1>{toc_heading}</h1>
    <ol>
{nav_items}
    </ol>
  </nav>
</body>
</html>
"""

        ncx_points = [
            f"""    <navPoint id="navPoint-{idx}" playOrder="{idx}">
      <navLabel><text>{html.escape(c["title"])}</text></navLabel>
      <content src="{c["id"]}.xhtml" />
    </navPoint>"""
            for idx, c in enumerate(chapters, start=1)
        ]
        toc_ncx = f"""<?xml version="1.0" encoding="UTF-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">
  <head>
    <meta name="dtb:uid" content="urn:uuid:{book_uuid}" />
    <meta name="dtb:depth" content="1" />
    <meta name="dtb:totalPageCount" content="0" />
    <meta name="dtb:maxPageNumber" content="0" />
  </head>
  <docTitle><text>{html.escape(title)}</text></docTitle>
  <navMap>
{chr(10).join(ncx_points)}
  </navMap>
</ncx>
"""

        manifest_items = [
            '    <item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav" />',
            '    <item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml" />',
            '    <item id="css" href="styles.css" media-type="text/css" />',
            '    <item id="cover-page" href="cover.xhtml" media-type="application/xhtml+xml" />',
        ]
        for img_id, dst_name, _ in optimized:
            props = ' properties="cover-image"' if img_id == "cover" else ""
            manifest_items.append(
                f'    <item id="{img_id}" href="images/{dst_name}" media-type="image/jpeg"{props} />'
            )

        spine_items = ['    <itemref idref="cover-page" linear="yes" />']
        for c in chapters:
            cid = c["id"]
            manifest_items.append(
                f'    <item id="{cid}" href="{cid}.xhtml" media-type="application/xhtml+xml" />'
            )
            spine_items.append(f'    <itemref idref="{cid}" />')

        content_opf = f"""<?xml version="1.0" encoding="UTF-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="BookId" xml:lang="{lang}">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="BookId">urn:uuid:{book_uuid}</dc:identifier>
    <dc:title>{html.escape(title)}</dc:title>
    <dc:creator>{html.escape(author)}</dc:creator>
    <dc:language>{lang}</dc:language>
    <dc:date>{modified[:10]}</dc:date>
    <dc:description>{html.escape(description)}</dc:description>
    <meta property="dcterms:modified">{modified}</meta>
    <meta name="cover" content="cover" />
  </metadata>
  <manifest>
{chr(10).join(manifest_items)}
  </manifest>
  <spine toc="ncx">
{chr(10).join(spine_items)}
  </spine>
  <guide>
    <reference type="cover" title="Cover" href="cover.xhtml" />
    <reference type="toc" title="{toc_heading}" href="nav.xhtml" />
  </guide>
</package>
"""

        out_path.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(out_path, "w") as zf:
            zf.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
            zf.writestr("META-INF/container.xml", container_xml, compress_type=zipfile.ZIP_DEFLATED)
            zf.writestr("META-INF/com.apple.ibooks.display-options.xml", ibooks_xml, compress_type=zipfile.ZIP_DEFLATED)
            zf.writestr("OEBPS/content.opf", content_opf, compress_type=zipfile.ZIP_DEFLATED)
            zf.writestr("OEBPS/nav.xhtml", nav_xhtml, compress_type=zipfile.ZIP_DEFLATED)
            zf.writestr("OEBPS/toc.ncx", toc_ncx, compress_type=zipfile.ZIP_DEFLATED)
            zf.writestr("OEBPS/styles.css", css_text, compress_type=zipfile.ZIP_DEFLATED)
            zf.writestr("OEBPS/cover.xhtml", cover_xhtml, compress_type=zipfile.ZIP_DEFLATED)
            for c in chapters:
                body_html = c["body_html"] if "body_html" in c else (base_dir / c["body_path"]).read_text(encoding="utf-8")
                zf.writestr(
                    f'OEBPS/{c["id"]}.xhtml',
                    xhtml_doc(c["title"], body_html, lang=lang),
                    compress_type=zipfile.ZIP_DEFLATED,
                )
            for _, dst_name, dst_path in optimized:
                zf.write(dst_path, f"OEBPS/images/{dst_name}", compress_type=zipfile.ZIP_DEFLATED)

    total_files, xml_count, img_count = validate_epub(out_path)
    size_mb = out_path.stat().st_size / (1024 * 1024)
    print(f"EPUB VALID: {out_path} ({total_files} files, {xml_count} XML/XHTML, {img_count} images, {size_mb:.2f} MB)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build and validate an Apple Books EPUB 3.")
    parser.add_argument("manifest", type=pathlib.Path, help="Path to book.json manifest")
    parser.add_argument("--out", required=True, type=pathlib.Path, help="Output .epub path")
    args = parser.parse_args()
    build_from_manifest(args.manifest.resolve(), args.out.resolve())


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        sys.exit(1)
