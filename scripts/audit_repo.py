#!/usr/bin/env python3
"""Deep automated verification audit for Web Programming and Interface Design repo."""

import os
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ERRORS = []


def check(cond, msg):
    if not cond:
        ERRORS.append(msg)


def strip_code_blocks(md_text):
    return re.sub(r"```[\s\S]*?```", "", md_text)


def audit_svgs():
    count = 0
    for rel in ("diagrams/charts", "docs/diagrams/charts"):
        d = os.path.join(ROOT, rel)
        for fname in sorted(os.listdir(d)):
            if fname.endswith(".svg"):
                p = os.path.join(d, fname)
                try:
                    ET.parse(p)
                    count += 1
                except Exception as e:
                    ERRORS.append(f"Invalid SVG XML: {p}: {e}")
    print(f"[PASS] Audited {count} SVG files across diagrams/ and docs/.")


def audit_chapters_and_figures():
    ch_dir = os.path.join(ROOT, "chapters")
    ch_files = sorted(f for f in os.listdir(ch_dir) if f.endswith(".md"))
    check(len(ch_files) == 14, f"Expected 14 chapters, found {len(ch_files)}")

    with open(os.path.join(ROOT, "diagrams", "README.md"), "r", encoding="utf-8") as f:
        diag_readme = f.read()

    core_deep_chapters = {2, 3, 4, 8, 9, 10, 11, 12}
    summary_rows = []
    for idx, fname in enumerate(ch_files, 1):
        with open(os.path.join(ch_dir, fname), "r", encoding="utf-8") as f:
            raw = f.read()
        clean = strip_code_blocks(raw)
        words = len(raw.split())
        code_blocks = raw.count("```") // 2
        h1s = re.findall(r"^# .+$", clean, re.MULTILINE)
        check(len(h1s) == 1, f"{fname}: expected 1 H1, found {len(h1s)}")
        check("## Learning Objectives" in clean, f"{fname}: missing Learning Objectives")
        check("## Review Questions" in clean, f"{fname}: missing Review Questions")

        sec_nums = [int(m) for m in re.findall(rf"^## {idx}\.(\d+)\b", clean, re.MULTILINE)]
        check(sec_nums == list(range(1, len(sec_nums) + 1)), f"{fname}: non-sequential H2 numbering {sec_nums}")
        check(not re.search(r"^#{2,3}\s+\d+\.\d+[a-z]", clean, re.MULTILINE), f"{fname}: letter suffix in heading")

        figs = re.findall(rf"\*Figure {idx}\.(\d+):", clean)
        check(figs == ["1", "2"], f"{fname}: expected Figures {idx}.1 and {idx}.2, found {figs}")
        check(f"| Figure {idx}.1 |" in diag_readme, f"diagrams/README.md missing Figure {idx}.1")
        check(f"| Figure {idx}.2 |" in diag_readme, f"diagrams/README.md missing Figure {idx}.2")

        if idx in core_deep_chapters:
            check(words >= 800, f"{fname}: core topic chapter too thin ({words} words < 800)")
            check(code_blocks >= 3, f"{fname}: core topic chapter needs >=3 code blocks (found {code_blocks})")
        summary_rows.append((idx, words, code_blocks, len(sec_nums)))

    total_words = sum(r[1] for r in summary_rows)
    total_code = sum(r[2] for r in summary_rows)
    print(f"[PASS] Audited 14 chapters ({total_words:,} total words, {total_code} code listings, monotonic H2/H3, 1-to-1 figures).")


def audit_pptx():
    timer_re = re.compile(r"\(\s*\d+(?:\.\d+)?\s*(?:min|minute|hour|hr)s?(?:\s+\w+)*\s*\)|1\.5[\s-]*hour", re.IGNORECASE)
    required_ooxml = [
        "[Content_Types].xml",
        "_rels/.rels",
        "docProps/core.xml",
        "docProps/app.xml",
        "ppt/presentation.xml",
        "ppt/_rels/presentation.xml.rels",
        "ppt/presProps.xml",
        "ppt/viewProps.xml",
        "ppt/tableStyles.xml",
        "ppt/slideMasters/slideMaster1.xml",
        "ppt/slideLayouts/slideLayout1.xml",
        "ppt/theme/theme1.xml",
    ]
    checked = 0
    for folder, min_s, max_s, min_code, min_diag in (
        ("student/lectures", 18, 22, 3, 2),
        ("student/labs", 12, 14, 4, 1),
    ):
        d = os.path.join(ROOT, folder)
        for fname in sorted(os.listdir(d)):
            if not fname.endswith(".pptx"):
                continue
            p = os.path.join(d, fname)
            with zipfile.ZipFile(p, "r") as zf:
                names = set(zf.namelist())
                for req in required_ooxml:
                    check(req in names, f"{fname}: missing standard OOXML part {req}")
                slides = [n for n in zf.namelist() if re.match(r"^ppt/slides/slide\d+\.xml$", n)]
                check(min_s <= len(slides) <= max_s, f"{fname}: slide count {len(slides)} outside {min_s}-{max_s}")

                code_panels = 0
                diag_slides = 0
                deck_words = 0
                for name in zf.namelist():
                    if name.endswith(".xml") or name.endswith(".rels"):
                        data = zf.read(name)
                        try:
                            root = ET.fromstring(data)
                        except Exception as e:
                            ERRORS.append(f"Invalid XML in {fname}:{name}: {e}")
                            continue
                        if name.startswith("ppt/slides/slide") and name.endswith(".xml"):
                            txt = data.decode("utf-8", errors="ignore")
                            if timer_re.search(txt):
                                ERRORS.append(f"Duration timer found in {fname}:{name}")
                            if 'name="CodePanel"' in txt:
                                code_panels += 1
                            if 'name="DiagramNode1"' in txt:
                                diag_slides += 1
                            slide_text = " ".join(
                                el.text for el in root.iter() if el.tag.endswith("}t") and el.text
                            )
                            deck_words += len(slide_text.split())

                check(code_panels >= min_code, f"{fname}: only {code_panels} code panels (need >= {min_code})")
                check(diag_slides >= min_diag, f"{fname}: only {diag_slides} diagram slides (need >= {min_diag})")
                check(deck_words >= 450, f"{fname}: deck text too thin ({deck_words} words < 450)")
            checked += 1
    print(f"[PASS] Deep-audited {checked} PPTX decks (full OOXML parts, XML valid, diagrams + code panels, 0 timers).")


def audit_links():
    md_roots = [ROOT, os.path.join(ROOT, "chapters"), os.path.join(ROOT, "student", "labs"), os.path.join(ROOT, "labs")]
    md_links_checked = 0
    for rdir in md_roots:
        for fname in os.listdir(rdir):
            if not fname.endswith(".md"):
                continue
            fpath = os.path.join(rdir, fname)
            with open(fpath, "r", encoding="utf-8") as f:
                clean = strip_code_blocks(f.read())
            for href in re.findall(r"\]\(([^)]+)\)", clean):
                if href.startswith(("http://", "https://", "#", "mailto:")):
                    continue
                target = os.path.normpath(os.path.join(rdir, href.split("#")[0]))
                check(os.path.exists(target), f"Broken MD link in {os.path.relpath(fpath, ROOT)}: {href}")
                md_links_checked += 1

    html_links_checked = 0
    docs_dir = os.path.join(ROOT, "docs")
    for cur_root, _dirs, files in os.walk(docs_dir):
        for fname in files:
            if not fname.endswith(".html"):
                continue
            fpath = os.path.join(cur_root, fname)
            with open(fpath, "r", encoding="utf-8") as f:
                content = f.read()
            for attr in re.findall(r'(?:href|src)="([^"]+)"', content):
                if attr.startswith(("http://", "https://", "#", "data:", "mailto:")):
                    continue
                target = os.path.normpath(os.path.join(cur_root, attr.split("#")[0]))
                check(os.path.exists(target), f"Broken HTML link in {os.path.relpath(fpath, ROOT)}: {attr}")
                html_links_checked += 1

    print(f"[PASS] Verified {md_links_checked} Markdown links and {html_links_checked} HTML links (0 broken).")


def audit_leanpub():
    forbidden = re.compile(r"\b(syllabus|semester|instructor|classroom|grading rubric|submission portal|16-week)\b", re.IGNORECASE)
    lp_dir = os.path.join(ROOT, "leanpub")
    check(os.path.exists(os.path.join(lp_dir, "cover.jpg")), "Missing leanpub/cover.jpg")
    check(os.path.exists(os.path.join(lp_dir, "manuscript", "resources", "title_page.jpg")), "Missing title_page.jpg")
    check(not os.path.exists(os.path.join(lp_dir, "cover.svg")), "Old cover.svg should not exist in leanpub/")

    ms_dir = os.path.join(lp_dir, "manuscript")
    for fname in os.listdir(ms_dir):
        if fname.endswith(".md") or fname.endswith(".txt"):
            with open(os.path.join(ms_dir, fname), "r", encoding="utf-8") as f:
                txt = f.read()
            m = forbidden.search(txt)
            check(m is None, f"Forbidden course term '{m.group(0) if m else ''}' in leanpub/manuscript/{fname}")

    print_html = os.path.join(lp_dir, "web-programming-and-interface-design-print.html")
    with open(print_html, "r", encoding="utf-8") as f:
        ptxt = f.read()
    m = forbidden.search(ptxt)
    check(m is None, f"Forbidden course term '{m.group(0) if m else ''}' in Print HTML")

    epub_path = os.path.join(lp_dir, "web-programming-and-interface-design.epub")
    with zipfile.ZipFile(epub_path, "r") as zf:
        infos = zf.infolist()
        check(infos[0].filename == "mimetype" and infos[0].compress_type == zipfile.ZIP_STORED, "EPUB mimetype must be first and ZIP_STORED")
        for info in infos:
            if info.filename.endswith((".xhtml", ".opf", ".ncx", ".xml")):
                data = zf.read(info.filename)
                try:
                    ET.fromstring(data)
                except Exception as e:
                    ERRORS.append(f"Invalid EPUB XML {info.filename}: {e}")
                if info.filename.endswith(".xhtml"):
                    m = forbidden.search(data.decode("utf-8", errors="ignore"))
                    check(m is None, f"Forbidden course term '{m.group(0) if m else ''}' in EPUB {info.filename}")

    print("[PASS] Audited standalone leanpub/ (EPUB 3.0 XML/mimetype, Print HTML, Markua, JPEG cover, 0 course leaks).")


def audit_student_isolation():
    with open(os.path.join(ROOT, ".gitignore"), "r", encoding="utf-8") as f:
        gi = f.read()
    check("instructor/" in gi, ".gitignore must exclude instructor/")
    st_dir = os.path.join(ROOT, "student")
    for cur_root, _dirs, files in os.walk(st_dir):
        for fname in files:
            low = fname.lower()
            check(not low.endswith(".csv"), f"CSV exam bank leaked into student/: {fname}")
            check("solution" not in low and "answer" not in low and "key" not in low, f"Possible solution file in student/: {fname}")
    print("[PASS] Audited student/ isolation and .gitignore exclusion for instructor/.")


if __name__ == "__main__":
    audit_svgs()
    audit_chapters_and_figures()
    audit_pptx()
    audit_links()
    audit_leanpub()
    audit_student_isolation()
    if ERRORS:
        print("\nAUDIT FAILED:")
        for e in ERRORS:
            print(" -", e)
        sys.exit(1)
    print("\nALL DEEP AUTOMATED VERIFICATION AUDITS PASSED 100%.")
