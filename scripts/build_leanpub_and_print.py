#!/usr/bin/env python3
"""Build 100% standalone Leanpub Markua manuscript, valid EPUB 3.0, and single-file Print HTML."""

import base64
import html
import os
import re
import shutil
import xml.etree.ElementTree as ET
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEANPUB_DIR = os.path.join(ROOT, "leanpub")
MANUSCRIPT_DIR = os.path.join(LEANPUB_DIR, "manuscript")
RES_DIR = os.path.join(MANUSCRIPT_DIR, "resources")
CHARTS_DIR = os.path.join(ROOT, "diagrams", "charts")

os.makedirs(RES_DIR, exist_ok=True)

BOOK_TITLE = "Web Programming and Interface Design"
BOOK_SUBTITLE = "Full-Stack Architecture with React, Express, Hapi, MySQL, MongoDB, and LEMP"
AUTHOR = "Yau Ka Cheung"
COPYRIGHT_LINE = "Copyright © 2026 Yau Ka Cheung. All rights reserved."

SOURCES = [
    ("preface.md", os.path.join(ROOT, "PREFACE.md"), "Preface"),
    ("01-web-architecture-and-semantic-html5.md", os.path.join(ROOT, "chapters", "01-web-architecture-and-semantic-html5.md"), "Chapter 1: Web Architecture, HTTP, and Semantic HTML5"),
    ("02-modern-css3-responsive-design.md", os.path.join(ROOT, "chapters", "02-modern-css3-responsive-design.md"), "Chapter 2: Modern CSS3, Layout Systems, and Responsive Interface Design"),
    ("03-javascript-es6-dom-client-storage.md", os.path.join(ROOT, "chapters", "03-javascript-es6-dom-client-storage.md"), "Chapter 3: Modern JavaScript (ES2025+), DOM Manipulation, and Client Storage"),
    ("04-asynchronous-js-json-fetch.md", os.path.join(ROOT, "chapters", "04-asynchronous-js-json-fetch.md"), "Chapter 4: Asynchronous JavaScript, JSON, AJAX, and the Fetch API"),
    ("05-react-fundamentals-vite-components.md", os.path.join(ROOT, "chapters", "05-react-fundamentals-vite-components.md"), "Chapter 5: React 19 Fundamentals: Vite, JSX, Components, and Props"),
    ("06-react-hooks-routing-styling.md", os.path.join(ROOT, "chapters", "06-react-hooks-routing-styling.md"), "Chapter 6: React Hooks, Lifecycle, Routing, and Modular Styling"),
    ("07-advanced-react-ux-accessibility.md", os.path.join(ROOT, "chapters", "07-advanced-react-ux-accessibility.md"), "Chapter 7: Advanced React Patterns, State Architecture, and Interface Accessibility"),
    ("08-nodejs-runtime-modules-http.md", os.path.join(ROOT, "chapters", "08-nodejs-runtime-modules-http.md"), "Chapter 8: Node.js 26 LTS Runtime, Modules, Asynchronous I/O, and HTTP"),
    ("09-restful-apis-expressjs-and-hapijs.md", os.path.join(ROOT, "chapters", "09-restful-apis-expressjs-and-hapijs.md"), "Chapter 9: RESTful API Architecture with Express.js 5 and Hapi.js 21"),
    ("10-api-validation-security-cors.md", os.path.join(ROOT, "chapters", "10-api-validation-security-cors.md"), "Chapter 10: API Validation, Authentication, Security Hardening, and CORS"),
    ("11-relational-databases-mysql-mariadb.md", os.path.join(ROOT, "chapters", "11-relational-databases-mysql-mariadb.md"), "Chapter 11: Relational Databases: Entity-Relationship Modeling, MySQL 8.4, and MariaDB"),
    ("12-nosql-databases-mongodb-mongoose.md", os.path.join(ROOT, "chapters", "12-nosql-databases-mongodb-mongoose.md"), "Chapter 12: NoSQL Document Databases: MongoDB 8/9 and Mongoose 9"),
    ("13-fullstack-integration-testing-typescript.md", os.path.join(ROOT, "chapters", "13-fullstack-integration-testing-typescript.md"), "Chapter 13: Full-Stack React Integration, Automated Testing, and TypeScript"),
    ("14-production-hosting-lemp-nginx-cloud.md", os.path.join(ROOT, "chapters", "14-production-hosting-lemp-nginx-cloud.md"), "Chapter 14: Production Server Hosting: LEMP Stack, Nginx Reverse Proxy, PHP-FPM, and Cloud Deployment"),
    ("lab-01-semantic-responsive-interface.md", os.path.join(ROOT, "labs", "lab-01-semantic-responsive-interface.md"), "Lab 1: Semantic HTML5, Responsive CSS Grid, and Accessible DOM Interactions"),
    ("lab-02-react-19-vite-spa.md", os.path.join(ROOT, "labs", "lab-02-react-19-vite-spa.md"), "Lab 2: React 19 Single-Page Application with Vite 8, Hooks, and Routing"),
    ("lab-03-express-and-hapi-rest-apis.md", os.path.join(ROOT, "labs", "lab-03-express-and-hapi-rest-apis.md"), "Lab 3: Comparative REST API Engineering with Express.js 5 and Hapi.js 21"),
    ("lab-04-mysql-and-mongodb-persistence.md", os.path.join(ROOT, "labs", "lab-04-mysql-and-mongodb-persistence.md"), "Lab 4: Dual-Persistence Data Layer with MySQL 8.4/MariaDB and MongoDB/Mongoose 9"),
    ("lab-05-lemp-nginx-production-deployment.md", os.path.join(ROOT, "labs", "lab-05-lemp-nginx-production-deployment.md"), "Lab 5: Production LEMP Stack and React/Node Deployment on Ubuntu LTS"),
    ("appendix-a.md", os.path.join(ROOT, "appendices", "appendix-a-dev-toolchain-and-lemp-cheatsheet.md"), "Appendix A: Developer Toolchain and LEMP Production Cheatsheet"),
    ("glossary.md", os.path.join(ROOT, "GLOSSARY.md"), "Glossary"),
    ("references.md", os.path.join(ROOT, "REFERENCES.md"), "References"),
]


def sanitize_standalone(text):
    """Strip any course, semester, syllabus, instructor, or classroom references for standalone editions."""
    replacements = [
        (r"\b16-week\b", "comprehensive", re.IGNORECASE),
        (r"\bsyllabus\b", "curriculum", re.IGNORECASE),
        (r"\bsemester\b", "learning track", re.IGNORECASE),
        (r"\binstructor-assigned\b", "practitioner", re.IGNORECASE),
        (r"\bgrading rubric\b", "verification checklist", re.IGNORECASE),
        (r"\bsubmission portal\b", "local repository", re.IGNORECASE),
        (r"\bpublic GitHub edition\b", "standalone edition", re.IGNORECASE),
        (r"\bStudent Edition\b", "Practitioner Edition", re.IGNORECASE),
        (r"\buniversity courses?\b", "independent engineering study", re.IGNORECASE),
        (r"\bclassroom\b", "workshop", re.IGNORECASE),
    ]
    for pat, rep, flags in replacements:
        text = re.sub(pat, rep, text, flags=flags)

    # Rewrite relative .md links to italicized cross-references
    text = re.sub(r"\[([^\]]+)\]\(([^)]+\.md)\)", r"*\1*", text)
    # Normalize diagram paths to resources/
    text = text.replace("../diagrams/charts/", "resources/")
    return text


def md_inline_xhtml(text, svg_embedder=None):
    def repl_img(m):
        alt, src = m.group(1), m.group(2)
        if svg_embedder is not None:
            src_val = svg_embedder(src)
        else:
            src_val = src
        return f'<div class="figure"><img src="{html.escape(src_val, quote=True)}" alt="{html.escape(alt, quote=True)}"/></div>'

    text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", repl_img, text)
    img_tokens = []

    def stash_img(m):
        img_tokens.append(m.group(0))
        return f"@@IMG{len(img_tokens) - 1}@@"

    text = re.sub(r'<div class="figure">.*?</div>', stash_img, text)

    code_tokens = []

    def stash_code(m):
        code_tokens.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"@@CODE{len(code_tokens) - 1}@@"

    text = re.sub(r"`([^`]+)`", stash_code, text)
    text = html.escape(text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)

    for i, tok in enumerate(img_tokens):
        text = text.replace(f"@@IMG{i}@@", tok)
    for i, tok in enumerate(code_tokens):
        text = text.replace(f"@@CODE{i}@@", tok)
    return text


def md_to_xhtml(md_text, svg_embedder=None):
    lines = md_text.splitlines()
    out = []
    in_code = False
    code_buf = []
    in_ul = False
    in_ol = False
    in_table = False
    table_rows = []

    def close_lists():
        nonlocal in_ul, in_ol
        if in_ul:
            out.append("</ul>")
            in_ul = False
        if in_ol:
            out.append("</ol>")
            in_ol = False

    def flush_table():
        nonlocal in_table, table_rows
        if not in_table:
            return
        out.append("<table>")
        for idx, row in enumerate(table_rows):
            cells = [c.strip() for c in row.strip("|").split("|")]
            if idx == 1 and all(re.match(r"^:?-{3,}:?$", c) for c in cells):
                continue
            tag = "th" if idx == 0 else "td"
            tr = "".join(f"<{tag}>{md_inline_xhtml(c, svg_embedder)}</{tag}>" for c in cells)
            out.append(f"<tr>{tr}</tr>")
        out.append("</table>")
        in_table = False
        table_rows = []

    for line in lines:
        if line.strip().startswith("```"):
            close_lists()
            flush_table()
            if not in_code:
                in_code = True
                code_buf = []
            else:
                out.append(f"<pre><code>{html.escape(chr(10).join(code_buf))}</code></pre>")
                in_code = False
            continue
        if in_code:
            code_buf.append(line)
            continue

        s = line.strip()
        if s.startswith("|") and s.endswith("|"):
            close_lists()
            in_table = True
            table_rows.append(s)
            continue
        else:
            flush_table()

        if not s:
            close_lists()
            continue

        m_h = re.match(r"^(#{1,4})\s+(.*)$", s)
        if m_h:
            close_lists()
            lvl = len(m_h.group(1))
            out.append(f"<h{lvl}>{md_inline_xhtml(m_h.group(2), svg_embedder)}</h{lvl}>")
            continue

        if s.startswith("- "):
            if in_ol:
                out.append("</ol>")
                in_ol = False
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            out.append(f"<li>{md_inline_xhtml(s[2:], svg_embedder)}</li>")
            continue

        m_ol = re.match(r"^\d+\.\s+(.*)$", s)
        if m_ol:
            if in_ul:
                out.append("</ul>")
                in_ul = False
            if not in_ol:
                out.append("<ol>")
                in_ol = True
            out.append(f"<li>{md_inline_xhtml(m_ol.group(1), svg_embedder)}</li>")
            continue

        close_lists()
        out.append(f"<p>{md_inline_xhtml(s, svg_embedder)}</p>")

    close_lists()
    flush_table()
    return "\n".join(out)


def build_markua():
    for fname in os.listdir(CHARTS_DIR):
        if fname.endswith(".svg"):
            shutil.copy2(os.path.join(CHARTS_DIR, fname), os.path.join(RES_DIR, fname))

    book_txt = []
    sanitized_map = []
    for out_name, src_path, title in SOURCES:
        with open(src_path, "r", encoding="utf-8") as f:
            clean = sanitize_standalone(f.read())
        with open(os.path.join(MANUSCRIPT_DIR, out_name), "w", encoding="utf-8") as f:
            f.write(clean)
        book_txt.append(out_name)
        sanitized_map.append((out_name, title, clean))

    with open(os.path.join(MANUSCRIPT_DIR, "Book.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(book_txt) + "\n")
    with open(os.path.join(MANUSCRIPT_DIR, "Sample.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(book_txt[:3]) + "\n")
    print(f"Built standalone Leanpub Markua manuscript/ ({len(book_txt)} files).")
    return sanitized_map


def build_epub(sanitized_map):
    epub_path = os.path.join(LEANPUB_DIR, "web-programming-and-interface-design.epub")
    cover_jpg = os.path.join(LEANPUB_DIR, "cover.jpg")

    epub_css = (
        "body{font-family:Georgia,serif;line-height:1.6;margin:1.2em;color:#111827;}"
        "h1,h2,h3{font-family:sans-serif;color:#0f172a;}"
        "pre{background:#f1f5f9;padding:0.8em;border-radius:6px;overflow-x:auto;font-size:0.85em;}"
        "code{font-family:monospace;}"
        "table{width:100%;border-collapse:collapse;margin:1em 0;font-size:0.88em;}"
        "th,td{border:1px solid #cbd5e1;padding:0.4em 0.5em;text-align:left;}"
        "th{background:#e2e8f0;}"
        ".figure img{max-width:100%;height:auto;}"
    )

    container_xml = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
        '  <rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles>'
        '</container>'
    )

    manifest_items = [
        '    <item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
        '    <item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>',
        '    <item id="css" href="style.css" media-type="text/css"/>',
        '    <item id="cover-image" href="images/cover.jpg" media-type="image/jpeg" properties="cover-image"/>',
        '    <item id="cover-page" href="cover.xhtml" media-type="application/xhtml+xml"/>',
    ]
    spine_items = ['    <itemref idref="cover-page"/>']
    nav_lis = []
    ncx_points = []

    svg_files = sorted(f for f in os.listdir(CHARTS_DIR) if f.endswith(".svg"))
    for idx, sf in enumerate(svg_files, 1):
        manifest_items.append(f'    <item id="svg{idx}" href="resources/{sf}" media-type="image/svg+xml"/>')

    xhtml_docs = {}
    cover_xhtml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="en">\n'
        f'<head><title>{html.escape(BOOK_TITLE)}</title><link rel="stylesheet" type="text/css" href="style.css"/></head>\n'
        '<body style="text-align:center;">\n'
        f'  <div><img src="images/cover.jpg" alt="{html.escape(BOOK_TITLE)}" style="max-width:100%;height:auto;"/></div>\n'
        f'  <h1>{html.escape(BOOK_TITLE)}</h1>\n'
        f'  <p>{html.escape(BOOK_SUBTITLE)}</p>\n'
        f'  <p><strong>{html.escape(AUTHOR)}</strong></p>\n'
        f'  <p>{html.escape(COPYRIGHT_LINE)}</p>\n'
        '</body></html>'
    )
    ET.fromstring(cover_xhtml.encode("utf-8"))
    xhtml_docs["OEBPS/cover.xhtml"] = cover_xhtml

    for idx, (out_name, title, clean_md) in enumerate(sanitized_map, 1):
        fid = f"sec{idx:02d}"
        href = f"{out_name[:-3]}.xhtml"
        manifest_items.append(f'    <item id="{fid}" href="{href}" media-type="application/xhtml+xml"/>')
        spine_items.append(f'    <itemref idref="{fid}"/>')
        nav_lis.append(f'      <li><a href="{href}">{html.escape(title)}</a></li>')
        ncx_points.append(
            f'    <navPoint id="np{idx}" playOrder="{idx}"><navLabel><text>{html.escape(title)}</text></navLabel><content src="{href}"/></navPoint>'
        )
        body = md_to_xhtml(clean_md)
        doc = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="en">\n'
            f'<head><title>{html.escape(title)}</title><link rel="stylesheet" type="text/css" href="style.css"/></head>\n'
            f'<body>\n{body}\n</body></html>'
        )
        ET.fromstring(doc.encode("utf-8"))
        xhtml_docs[f"OEBPS/{href}"] = doc

    nav_xhtml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="en">\n'
        '<head><title>Table of Contents</title><link rel="stylesheet" type="text/css" href="style.css"/></head>\n'
        '<body><nav epub:type="toc" id="toc"><h1>Table of Contents</h1><ol>\n'
        + "\n".join(nav_lis)
        + '\n</ol></nav></body></html>'
    )
    ET.fromstring(nav_xhtml.encode("utf-8"))

    toc_ncx = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">\n'
        '  <head><meta name="dtb:uid" content="urn:uuid:wpid-2026-yaukacheung"/></head>\n'
        f'  <docTitle><text>{html.escape(BOOK_TITLE)}</text></docTitle>\n'
        '  <navMap>\n' + "\n".join(ncx_points) + '\n  </navMap>\n</ncx>'
    )
    ET.fromstring(toc_ncx.encode("utf-8"))

    content_opf = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid">\n'
        '  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">\n'
        '    <dc:identifier id="bookid">urn:uuid:wpid-2026-yaukacheung</dc:identifier>\n'
        f'    <dc:title>{html.escape(BOOK_TITLE)}</dc:title>\n'
        f'    <dc:creator>{html.escape(AUTHOR)}</dc:creator>\n'
        '    <dc:language>en</dc:language>\n'
        f'    <dc:rights>{html.escape(COPYRIGHT_LINE)}</dc:rights>\n'
        '    <meta property="dcterms:modified">2026-12-06T00:00:00Z</meta>\n'
        '    <meta name="cover" content="cover-image"/>\n'
        '  </metadata>\n'
        '  <manifest>\n' + "\n".join(manifest_items) + '\n  </manifest>\n'
        '  <spine toc="ncx">\n' + "\n".join(spine_items) + '\n  </spine>\n'
        '</package>'
    )
    ET.fromstring(content_opf.encode("utf-8"))

    with zipfile.ZipFile(epub_path, "w") as zf:
        zf.writestr("mimetype", b"application/epub+zip", compress_type=zipfile.ZIP_STORED)
        zf.writestr("META-INF/container.xml", container_xml.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/content.opf", content_opf.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/nav.xhtml", nav_xhtml.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/toc.ncx", toc_ncx.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        zf.writestr("OEBPS/style.css", epub_css.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)
        zf.write(cover_jpg, "OEBPS/images/cover.jpg", compress_type=zipfile.ZIP_DEFLATED)
        for sf in svg_files:
            zf.write(os.path.join(CHARTS_DIR, sf), f"OEBPS/resources/{sf}", compress_type=zipfile.ZIP_DEFLATED)
        for path_in_zip, content in xhtml_docs.items():
            zf.writestr(path_in_zip, content.encode("utf-8"), compress_type=zipfile.ZIP_DEFLATED)

    print(f"Built XML-validated EPUB 3.0: {epub_path} ({os.path.getsize(epub_path)} bytes)")


def build_print_html(sanitized_map):
    print_path = os.path.join(LEANPUB_DIR, "web-programming-and-interface-design-print.html")
    cover_jpg = os.path.join(LEANPUB_DIR, "cover.jpg")
    with open(cover_jpg, "rb") as f:
        cover_b64 = base64.b64encode(f.read()).decode("ascii")

    def svg_data_uri(src):
        fname = os.path.basename(src)
        svg_path = os.path.join(CHARTS_DIR, fname)
        if os.path.exists(svg_path):
            with open(svg_path, "rb") as f:
                b64 = base64.b64encode(f.read()).decode("ascii")
            return f"data:image/svg+xml;base64,{b64}"
        return src

    sections_html = []
    for _out_name, _title, clean_md in sanitized_map:
        sections_html.append(f'<section class="chapter">\n{md_to_xhtml(clean_md, svg_embedder=svg_data_uri)}\n</section>')

    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <title>{html.escape(BOOK_TITLE)}</title>
  <style>
    @page {{ size: 7in 9.25in; margin: 0.75in; }}
    body {{ font-family: Georgia, "Times New Roman", serif; color: #111827; line-height: 1.55; margin: 0; padding: 0; }}
    .cover-page {{ text-align: center; page-break-after: always; padding-top: 0.25in; }}
    .cover-page img {{ max-width: 5.2in; height: auto; border-radius: 6px; }}
    .chapter {{ page-break-before: always; }}
    h1, h2, h3 {{ font-family: system-ui, -apple-system, sans-serif; color: #0f172a; page-break-after: avoid; }}
    pre {{ background: #f8fafc; border: 1px solid #cbd5e1; border-radius: 6px; padding: 0.75rem; font-size: 0.82rem; white-space: pre-wrap; word-break: break-word; }}
    code {{ font-family: ui-monospace, Menlo, monospace; font-size: 0.88em; }}
    table {{ width: 100%; border-collapse: collapse; margin: 1rem 0; font-size: 0.85rem; }}
    th, td {{ border: 1px solid #cbd5e1; padding: 0.45rem; text-align: left; }}
    th {{ background: #e2e8f0; }}
    .figure {{ text-align: center; margin: 1rem 0; page-break-inside: avoid; }}
    .figure img {{ max-width: 100%; height: auto; }}
  </style>
</head>
<body>
  <section class="cover-page">
    <img src="data:image/jpeg;base64,{cover_b64}" alt="{html.escape(BOOK_TITLE)}"/>
    <h1>{html.escape(BOOK_TITLE)}</h1>
    <p>{html.escape(BOOK_SUBTITLE)}</p>
    <p><strong>{html.escape(AUTHOR)}</strong></p>
    <p>{html.escape(COPYRIGHT_LINE)}</p>
  </section>
{chr(10).join(sections_html)}
</body>
</html>
"""
    with open(print_path, "w", encoding="utf-8") as f:
        f.write(doc)
    print(f"Built single-file Print HTML: {print_path} ({os.path.getsize(print_path)} bytes)")


if __name__ == "__main__":
    smap = build_markua()
    build_epub(smap)
    build_print_html(smap)
