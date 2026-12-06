#!/usr/bin/env python3
"""Build the GitHub Pages HTML site (docs/) with search index and zero broken links."""

import html
import json
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS_DIR = os.path.join(ROOT, "docs")
os.makedirs(DOCS_DIR, exist_ok=True)

CHAPTER_FILES = [
    ("01-web-architecture-and-semantic-html5.md", "Ch 1: Web Architecture & HTML5"),
    ("02-modern-css3-responsive-design.md", "Ch 2: Modern CSS3 & Responsive UI"),
    ("03-javascript-es6-dom-client-storage.md", "Ch 3: ES2025+ JS, DOM & Storage"),
    ("04-asynchronous-js-json-fetch.md", "Ch 4: Async JS, JSON & Fetch"),
    ("05-react-fundamentals-vite-components.md", "Ch 5: React 19 & Vite 8"),
    ("06-react-hooks-routing-styling.md", "Ch 6: Hooks, Actions & Router"),
    ("07-advanced-react-ux-accessibility.md", "Ch 7: Context, Hooks & WCAG 2.2"),
    ("08-nodejs-runtime-modules-http.md", "Ch 8: Node.js 26 LTS & HTTP"),
    ("09-restful-apis-expressjs-and-hapijs.md", "Ch 9: Express 5 & Hapi 21 APIs"),
    ("10-api-validation-security-cors.md", "Ch 10: Joi, Auth, Security & CORS"),
    ("11-relational-databases-mysql-mariadb.md", "Ch 11: MySQL 8.4 & MariaDB"),
    ("12-nosql-databases-mongodb-mongoose.md", "Ch 12: MongoDB 8/9 & Mongoose 9"),
    ("13-fullstack-integration-testing-typescript.md", "Ch 13: Full-Stack, Testing & TS"),
    ("14-production-hosting-lemp-nginx-cloud.md", "Ch 14: LEMP, Nginx & Cloud Hosting"),
]

WEEK_NUMS = [1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15]


def md_inline(text, link_rewriter):
    # Images first
    def repl_img(m):
        alt, src = m.group(1), link_rewriter(m.group(2))
        return f'<figure class="diagram"><img src="{html.escape(src, quote=True)}" alt="{html.escape(alt, quote=True)}" loading="lazy"/></figure>'

    text = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", repl_img, text)

    # Inline code
    code_tokens = []

    def stash_code(m):
        code_tokens.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"@@CODE{len(code_tokens) - 1}@@"

    text = re.sub(r"`([^`]+)`", stash_code, text)

    # Escape raw HTML outside code tokens
    # Preserve img tags we just inserted
    img_tokens = []

    def stash_img(m):
        img_tokens.append(m.group(0))
        return f"@@IMG{len(img_tokens) - 1}@@"

    text = re.sub(r"<figure class=\"diagram\">.*?</figure>", stash_img, text)
    text = html.escape(text)

    # Links
    def repl_link(m):
        label, href = m.group(1), link_rewriter(html.unescape(m.group(2)))
        return f'<a href="{html.escape(href, quote=True)}">{label}</a>'

    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl_link, text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)

    for i, tok in enumerate(img_tokens):
        text = text.replace(f"@@IMG{i}@@", tok)
    for i, tok in enumerate(code_tokens):
        text = text.replace(f"@@CODE{i}@@", tok)
    return text


def md_to_html(md_text, link_rewriter):
    lines = md_text.splitlines()
    out = []
    in_code = False
    code_buf = []
    code_lang = ""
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
        out.append('<div class="table-wrap"><table>')
        for idx, row in enumerate(table_rows):
            cells = [c.strip() for c in row.strip("|").split("|")]
            if idx == 1 and all(re.match(r"^:?-{3,}:?$", c) for c in cells):
                continue
            tag = "th" if idx == 0 else "td"
            tr = "".join(f"<{tag}>{md_inline(c, link_rewriter)}</{tag}>" for c in cells)
            out.append(f"<tr>{tr}</tr>")
        out.append("</table></div>")
        in_table = False
        table_rows = []

    for line in lines:
        if line.strip().startswith("```"):
            close_lists()
            flush_table()
            if not in_code:
                in_code = True
                code_lang = line.strip()[3:].strip()
                code_buf = []
            else:
                lang_cls = f' class="lang-{html.escape(code_lang)}"' if code_lang else ""
                out.append(f"<pre><code{lang_cls}>{html.escape(chr(10).join(code_buf))}</code></pre>")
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
            out.append(f"<h{lvl}>{md_inline(m_h.group(2), link_rewriter)}</h{lvl}>")
            continue

        if s.startswith("- "):
            if in_ol:
                out.append("</ol>")
                in_ol = False
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            out.append(f"<li>{md_inline(s[2:], link_rewriter)}</li>")
            continue

        m_ol = re.match(r"^\d+\.\s+(.*)$", s)
        if m_ol:
            if in_ul:
                out.append("</ul>")
                in_ul = False
            if not in_ol:
                out.append("<ol>")
                in_ol = True
            out.append(f"<li>{md_inline(m_ol.group(1), link_rewriter)}</li>")
            continue

        close_lists()
        out.append(f"<p>{md_inline(s, link_rewriter)}</p>")

    close_lists()
    flush_table()
    return "\n".join(out)


def build_sidebar(prefix):
    ch_links = "\n".join(
        f'      <li><a href="{prefix}{fname[:-3]}.html">{html.escape(label)}</a></li>'
        for fname, label in CHAPTER_FILES
    )
    lab_links = "\n".join(
        f'      <li><a href="{prefix}labs/week-{w:02d}-lab.html">Week {w} Lab</a></li>'
        for w in WEEK_NUMS
    )
    return f"""
    <nav class="sidebar" aria-label="Book Navigation">
      <div class="brand"><a href="{prefix}index.html">Web Programming &amp; Interface Design</a></div>
      <input type="search" id="search-box" placeholder="Search chapters &amp; labs..." aria-label="Search site"/>
      <div id="search-results" class="search-results"></div>
      <h3>Front Matter</h3>
      <ul>
        <li><a href="{prefix}index.html">Overview</a></li>
        <li><a href="{prefix}preface.html">Preface</a></li>
        <li><a href="{prefix}syllabus-mapping.html">16-Week Syllabus Mapping</a></li>
        <li><a href="{prefix}playground.html">Interactive Demo Playground</a></li>
      </ul>
      <h3>Chapters</h3>
      <ul>
{ch_links}
      </ul>
      <h3>Hands-On Lab Manual</h3>
      <ul>
{lab_links}
      </ul>
      <h3>Reference</h3>
      <ul>
        <li><a href="{prefix}diagrams-index.html">Diagrams &amp; Figures</a></li>
        <li><a href="{prefix}appendix-a.html">Appendix A: Toolchain &amp; LEMP</a></li>
        <li><a href="{prefix}glossary.html">Glossary</a></li>
        <li><a href="{prefix}references.html">References</a></li>
      </ul>
    </nav>"""


CSS = """
:root { --bg:#0f172a; --panel:#111c33; --surface:#1e293b; --text:#e2e8f0; --muted:#94a3b8; --accent:#38bdf8; --border:#334155; }
* { box-sizing:border-box; }
body { margin:0; font-family:system-ui,-apple-system,Segoe UI,sans-serif; background:var(--bg); color:var(--text); display:flex; min-height:100vh; line-height:1.65; }
.sidebar { width:290px; flex:0 0 290px; background:var(--panel); border-right:1px solid var(--border); padding:1.25rem; overflow-y:auto; position:sticky; top:0; height:100vh; }
.brand a { color:#f8fafc; font-weight:800; font-size:1.05rem; text-decoration:none; display:block; margin-bottom:0.9rem; }
#search-box { width:100%; padding:0.5rem 0.7rem; border-radius:8px; border:1px solid var(--border); background:var(--surface); color:var(--text); margin-bottom:0.5rem; }
.search-results a { display:block; font-size:0.85rem; padding:0.3rem 0.4rem; color:var(--accent); text-decoration:none; border-bottom:1px solid var(--border); }
.sidebar h3 { font-size:0.75rem; text-transform:uppercase; letter-spacing:0.08em; color:var(--muted); margin:1.1rem 0 0.4rem; }
.sidebar ul { list-style:none; padding:0; margin:0; }
.sidebar li { margin:0.2rem 0; }
.sidebar li a { color:#cbd5e1; text-decoration:none; font-size:0.9rem; display:block; padding:0.25rem 0.45rem; border-radius:6px; }
.sidebar li a:hover { background:var(--surface); color:var(--accent); }
main { flex:1; max-width:940px; padding:2.2rem 3rem; margin:0 auto; }
h1,h2,h3 { color:#f8fafc; line-height:1.3; }
h1 { border-bottom:1px solid var(--border); padding-bottom:0.5rem; }
a { color:var(--accent); }
pre { background:#090f1d; border:1px solid var(--border); border-radius:10px; padding:1rem; overflow-x:auto; font-size:0.88rem; }
code { font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:0.9em; }
p code, li code, td code { background:var(--surface); padding:0.12rem 0.35rem; border-radius:5px; color:#7dd3fc; }
figure.diagram { margin:1.5rem 0; text-align:center; }
figure.diagram img { max-width:100%; height:auto; border-radius:10px; border:1px solid var(--border); }
.table-wrap { overflow-x:auto; margin:1.25rem 0; }
table { width:100%; border-collapse:collapse; font-size:0.92rem; }
th,td { border:1px solid var(--border); padding:0.6rem 0.75rem; text-align:left; }
th { background:var(--surface); color:#f8fafc; }
footer.site-footer { margin-top:3rem; padding-top:1rem; border-top:1px solid var(--border); color:var(--muted); font-size:0.85rem; }
@media (max-width:860px) { body{flex-direction:column;} .sidebar{width:100%;height:auto;position:static;} main{padding:1.4rem;} }
"""

SEARCH_JS = """
(async () => {
  const box = document.getElementById('search-box');
  const out = document.getElementById('search-results');
  if (!box || !out) return;
  const prefix = document.body.dataset.prefix || '';
  const res = await fetch(prefix + 'search-index.json');
  const docs = await res.json();
  box.addEventListener('input', () => {
    const q = box.value.trim().toLowerCase();
    out.innerHTML = '';
    if (q.length < 2) return;
    docs.filter(d => (d.title + ' ' + d.text).toLowerCase().includes(q)).slice(0, 8).forEach(d => {
      const a = document.createElement('a');
      a.href = prefix + d.url;
      a.textContent = d.title;
      out.appendChild(a);
    });
  });
})();
"""


def render_page(title, body_html, out_rel, prefix=""):
    out_path = os.path.join(DOCS_DIR, out_rel)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>{html.escape(title)} — Web Programming and Interface Design</title>
  <link rel="stylesheet" href="{prefix}assets/style.css"/>
</head>
<body data-prefix="{prefix}">
{build_sidebar(prefix)}
  <main>
{body_html}
    <footer class="site-footer">Copyright &copy; 2026 Yau Ka Cheung. All rights reserved.</footer>
  </main>
  <script src="{prefix}assets/search.js"></script>
</body>
</html>
"""
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(page)


def rewrite_root_link(href):
    if href.startswith("http://") or href.startswith("https://") or href.startswith("#"):
        return href
    if href.startswith("chapters/") and href.endswith(".md"):
        return href[len("chapters/"):-3] + ".html"
    if href.startswith("student/labs/") and href.endswith(".md"):
        return "labs/" + os.path.basename(href)[:-3] + ".html"
    mapping = {
        "PREFACE.md": "preface.html",
        "SYLLABUS_MAPPING.md": "syllabus-mapping.html",
        "diagrams/README.md": "diagrams-index.html",
        "appendices/appendix-a-dev-toolchain-and-lemp-cheatsheet.md": "appendix-a.html",
        "GLOSSARY.md": "glossary.html",
        "REFERENCES.md": "references.html",
    }
    return mapping.get(href, href)


def rewrite_chapter_link(href):
    if href.startswith("../diagrams/charts/"):
        return "diagrams/charts/" + os.path.basename(href)
    return rewrite_root_link(href)


def rewrite_lab_link(href):
    if href.startswith("../../chapters/") and href.endswith(".md"):
        return "../" + os.path.basename(href)[:-3] + ".html"
    return href


def build_site():
    os.makedirs(os.path.join(DOCS_DIR, "assets"), exist_ok=True)
    with open(os.path.join(DOCS_DIR, ".nojekyll"), "w", encoding="utf-8") as f:
        f.write("")
    with open(os.path.join(DOCS_DIR, "assets", "style.css"), "w", encoding="utf-8") as f:
        f.write(CSS)
    with open(os.path.join(DOCS_DIR, "assets", "search.js"), "w", encoding="utf-8") as f:
        f.write(SEARCH_JS)

    search_index = []

    def add_page(src_path, out_rel, title, rewriter, prefix=""):
        with open(src_path, "r", encoding="utf-8") as f:
            raw = f.read()
        body_html = md_to_html(raw, rewriter)
        render_page(title, body_html, out_rel, prefix=prefix)
        plain = re.sub(r"[#*`\[\]()|]", " ", raw)
        plain = re.sub(r"\s+", " ", plain).strip()[:1600]
        search_index.append({"title": title, "url": out_rel, "text": plain})

    add_page(os.path.join(ROOT, "README.md"), "index.html", "Overview", rewrite_root_link)
    add_page(os.path.join(ROOT, "PREFACE.md"), "preface.html", "Preface", rewrite_root_link)
    add_page(os.path.join(ROOT, "SYLLABUS_MAPPING.md"), "syllabus-mapping.html", "16-Week Syllabus Mapping", rewrite_root_link)
    add_page(os.path.join(ROOT, "diagrams", "README.md"), "diagrams-index.html", "Diagrams and Figures", rewrite_root_link)
    add_page(os.path.join(ROOT, "appendices", "appendix-a-dev-toolchain-and-lemp-cheatsheet.md"), "appendix-a.html", "Appendix A: Toolchain & LEMP", rewrite_root_link)
    add_page(os.path.join(ROOT, "GLOSSARY.md"), "glossary.html", "Glossary", rewrite_root_link)
    add_page(os.path.join(ROOT, "REFERENCES.md"), "references.html", "References", rewrite_root_link)

    for idx, (fname, label) in enumerate(CHAPTER_FILES):
        src_path = os.path.join(ROOT, "chapters", fname)
        with open(src_path, "r", encoding="utf-8") as f:
            raw = f.read()
        nav_parts = []
        if idx > 0:
            pf, pl = CHAPTER_FILES[idx - 1]
            nav_parts.append(f'<a href="{pf[:-3]}.html">&larr; {html.escape(pl)}</a>')
        else:
            nav_parts.append('<a href="preface.html">&larr; Preface</a>')
        if idx + 1 < len(CHAPTER_FILES):
            nf, nl = CHAPTER_FILES[idx + 1]
            nav_parts.append(f'<a href="{nf[:-3]}.html">{html.escape(nl)} &rarr;</a>')
        else:
            nav_parts.append('<a href="appendix-a.html">Appendix A &rarr;</a>')
        pager = f'<div style="display:flex;justify-content:space-between;margin-top:2.5rem;padding-top:1rem;border-top:1px solid var(--border);">{nav_parts[0]}{nav_parts[1]}</div>'
        body_html = md_to_html(raw, rewrite_chapter_link) + "\n" + pager
        render_page(label, body_html, fname[:-3] + ".html", prefix="")
        plain = re.sub(r"[#*`\[\]()|]", " ", raw)
        plain = re.sub(r"\s+", " ", plain).strip()[:1600]
        search_index.append({"title": label, "url": fname[:-3] + ".html", "text": plain})

    for w in WEEK_NUMS:
        src = os.path.join(ROOT, "student", "labs", f"week-{w:02d}-lab.md")
        add_page(src, f"labs/week-{w:02d}-lab.html", f"Week {w} Lab", rewrite_lab_link, prefix="../")

    demo_src = os.path.join(ROOT, "demo-project", "public", "index.html")
    if os.path.exists(demo_src):
        shutil.copy2(demo_src, os.path.join(DOCS_DIR, "playground.html"))
        search_index.append({"title": "Interactive Demo Playground", "url": "playground.html", "text": "React component props editor CSS Grid Flexbox sandbox Express 5 Hapi 21 REST API MySQL MongoDB query explorer"})

    with open(os.path.join(DOCS_DIR, "search-index.json"), "w", encoding="utf-8") as f:
        json.dump(search_index, f, indent=2)

    print(f"Built GitHub Pages site in docs/ with {len(search_index)} pages and search-index.json.")


if __name__ == "__main__":
    build_site()
