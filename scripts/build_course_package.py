#!/usr/bin/env python3
"""Build PowerPoint/Keynote-compliant 1.5-hour Lecture (18 slides) & Lab (12 slides) PPTX decks
with native OOXML vector architecture diagrams, monospace sample code panels, and full 16-week alignment."""

import html
import os
import re
import shutil
import xml.etree.ElementTree as ET
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHAPTERS_DIR = os.path.join(ROOT, "chapters")
STUDENT_DIR = os.path.join(ROOT, "student")
INSTRUCTOR_DIR = os.path.join(ROOT, "instructor")
DOCS_DIR = os.path.join(ROOT, "docs")
REF_INST_DIR = os.path.join(ROOT, "ref", "CSCI_380_14Week_Instructor")

WEEK_SPECS = [
    (1, "01-web-architecture-and-semantic-html5.md", "Environment Setup and Semantic HTML5 Portfolio",
     [("Browser Client", "URL Parse + DNS\nTCP/TLS 1.3\nHTTP/2-3 GET", "38BDF8"),
      ("Network & DNS", "A/AAAA Records\nTCP vs UDP/QUIC\nIP Routing", "A78BFA"),
      ("Web Server", "Nginx / Node.js\n200/404 Status\nHeaders + Body", "34D399")],
     "curl -i http://localhost:4000\n# Verify Content-Type, Cache-Control, ETag, and W3C HTML5 validity"),
    (2, "02-modern-css3-responsive-design.md", "Responsive Portfolio Styling (Flexbox, Grid & WCAG 2.2)",
     [("Cascade & Tokens", "@layer priority\n:root --vars\nborder-box", "F59E0B"),
      ("1D & 2D Layouts", "Flexbox (row/col)\nCSS Grid tracks\n@container", "38BDF8"),
      ("Motion & A11y", "Selectors :has()\n@keyframes\nWCAG 2.2 AA", "34D399")],
     "/* Verify responsive layout at 375px, 768px, 1440px */\n.grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1.5rem; }"),
    (3, "03-javascript-es6-dom-client-storage.md", "Interactive DOM Task Tracker with Event Delegation",
     [("ES2025+ Data", "const/let, ===\nmap/filter/reduce\nObject.groupBy", "38BDF8"),
      ("Safe DOM Tree", "Event Delegation\nBubble Phase\ntextContent only", "34D399"),
      ("Web Storage", "localStorage\nJSON serialize\nTry/Catch Guard", "F59E0B")],
     "listEl.addEventListener('click', (e) => {\n  const btn = e.target.closest('button[data-action=\"delete\"]');\n  if (btn) removeTask(Number(btn.closest('li').dataset.id));\n});"),
    (4, "04-asynchronous-js-json-fetch.md", "Live API Explorer with Async/Await and AbortController",
     [("Call Stack", "Synchronous JS\nfetch() invoked\nNon-blocking", "38BDF8"),
      ("Web APIs + Loop", "Network I/O\nMicrotask Queue\nMacrotask Queue", "A78BFA"),
      ("Resilient Fetch", "Check res.ok\nAbortController\nCORS Preflight", "34D399")],
     "const res = await fetch('/api/v1/products', { signal: AbortSignal.timeout(4000) });\nif (!res.ok) throw new Error(`HTTP ${res.status}`);\nconst data = await res.json();"),
    (5, "05-react-fundamentals-vite-components.md", "Modular React 19 Catalog with Vite 8 and Props",
     [("Vite 8 Pipeline", "Native ESM HMR\nJSX Transform\nFast Rollup Dist", "F59E0B"),
      ("Component Tree", "Root App State\nTop-Down Props\nCallback Events", "38BDF8"),
      ("React 19 Fiber", "Stable Entity Keys\nPure Rendering\nref as Prop", "34D399")],
     "npm create vite@latest catalog-app -- --template react\ncd catalog-app && npm install && npm run dev"),
    (6, "06-react-hooks-routing-styling.md", "Multi-Page React App with Hooks, Router & CSS Modules",
     [("State & Actions", "useState Immutable\nuseActionState\nuseOptimistic", "38BDF8"),
      ("Effects & Router", "useEffect Cleanup\nAbortController\nBrowserRouter", "34D399"),
      ("Scoped Styling", "CSS Modules\n<ViewTransition>\nSPA try_files", "A78BFA")],
     "npm install react-router-dom\n# Always return () => controller.abort() from fetch useEffect hooks"),
    (7, "07-advanced-react-ux-accessibility.md", "Custom Hooks, Context + useReducer & Midterm Workshop",
     [("Context Provider", "<CartContext>\nuseReducer()\nZero Prop Drill", "A78BFA"),
      ("Custom Hooks", "useLocalStorage\nuseDebounced\nReusable Logic", "38BDF8"),
      ("WCAG & Vitals", "Keyboard Focus\nARIA Live Region\nLCP / INP / CLS", "34D399")],
     "const [state, dispatch] = useReducer(cartReducer, { items: [] });\n// Test full keyboard navigation (Tab, Enter, Escape) + Lighthouse >= 95"),
    (9, "08-nodejs-runtime-modules-http.md", "Node.js 26 LTS CLI, EventEmitter & Native JSON HTTP Server",
     [("ESM App Layer", "type: module\nnode:http & fs\nTemporal + fetch", "38BDF8"),
      ("V8 + libuv Loop", "JIT TurboFan\nepoll / kqueue\nWorker Threads", "A78BFA"),
      ("Core Modules", "node:url & path\nEventEmitter\nStreams/Pipeline", "34D399")],
     "node --version  # v26.x Active LTS\nnode server.js && curl -i http://localhost:4000/health"),
    (10, "09-restful-apis-expressjs-and-hapijs.md", "Comparative REST APIs in Express.js 5 and Hapi.js 21",
     [("REST Contract", "Plural Noun URIs\nGET/POST/PUT/DEL\n200/201/204/404", "F59E0B"),
      ("Express.js 5", "Middleware Stack\nAuto Async Err\n/*splat Routes", "38BDF8"),
      ("Hapi.js 21", "Config Lifecycle\nh Toolkit + Boom\nPlugin Isolation", "34D399")],
     "npm install express@5 @hapi/hapi\ncurl -i -X POST http://localhost:4000/api/v1/products -H 'Content-Type: application/json' -d '{\"name\":\"Keyboard\"}'"),
    (11, "10-api-validation-security-cors.md", "Hardening APIs with Joi Validation, JWT/bcrypt & CORS",
     [("Edge & CORS", "Origin Allowlist\nHelmet Headers\nRate Limit 429", "38BDF8"),
      ("AuthN & AuthZ", "bcrypt/Argon2id\nJWT HS256/RS256\nRBAC + Owner ID", "A78BFA"),
      ("Joi & Errors", "stripUnknown\n@hapi/boom 400\nMasked 500 JSON", "34D399")],
     "npm install joi @hapi/boom bcrypt jsonwebtoken helmet cors\n# Verify invalid JSON returns HTTP 400 with zero stack-trace leaks"),
    (12, "11-relational-databases-mysql-mariadb.md", "Relational Schema, MySQL 8.4 / MariaDB Pool & ACID Checkout",
     [("ER & 3NF Schema", "users (PK: id)\norders (FK)\norder_items M:N", "38BDF8"),
      ("mysql2 Pool", "pool.execute(?)\nZero SQLi Risk\nComposite Index", "34D399"),
      ("ACID Engine", "BEGIN / FOR UPDATE\nCOMMIT/ROLLBACK\nEXPLAIN Plans", "F59E0B")],
     "npm install mysql2\nmysql -u app_user -p app_db < schema.sql\n# Verify EXPLAIN uses composite index (type=ref, never full table ALL)"),
    (13, "12-nosql-databases-mongodb-mongoose.md", "MongoDB 8/9 & Mongoose 9 Persistence and Full-Stack CRUD",
     [("BSON Documents", "Embedded 1:Few\nObjectId Ref\n16 MB Doc Limit", "34D399"),
      ("Mongoose 9 ODM", "Schemas & Hooks\nsanitizeFilter\n.lean() Reads", "38BDF8"),
      ("Analytics/Scale", "Agg Pipelines\nCursor Paging\nAtlas / Local", "A78BFA")],
     "npm install mongoose\n# Enable mongoose.set('sanitizeFilter', true) and verify .populate() + .lean()"),
    (14, "13-fullstack-integration-testing-typescript.md", "Full-Stack React Integration, server.inject(), Vitest & TypeScript",
     [("React 19 + TS", "Shared DTO Types\nVite /api Proxy\nVitest + RTL", "38BDF8"),
      ("API Test Suite", "Hapi inject()\nSupertest\nnode:test Runner", "34D399"),
      ("CI Quality Gate", "Lint + tsc\nIsolated Test DB\nVite Prod Build", "F59E0B")],
     "node --test && npx vitest run && npx tsc --noEmit && npm run build"),
    (15, "14-production-hosting-lemp-nginx-cloud.md", "Production LEMP Stack, Nginx Reverse Proxy, PHP-FPM & PM2",
     [("AWS EC2 + TLS", "UFW 22/80/443\nCertbot Auto-TLS\nZero Public DB", "38BDF8"),
      ("Nginx Proxy", "/ -> React dist/\n/api -> PM2 :4000\n*.php -> FPM sock", "34D399"),
      ("Data & Ops", "MySQL/MariaDB\nMongoDB 127.0.0.1\nPM2 + Backups", "F59E0B")],
     "sudo nginx -t && sudo systemctl reload nginx\npm2 start src/server.js --name api-server && pm2 save && sudo certbot --nginx"),
]


def xml_esc(text):
    return html.escape(str(text), quote=True)


def make_rect_shape(sp_id, name, x, y, cx, cy, fill_hex, border_hex, title, body_lines,
                    title_hex="F8FAFC", body_hex="CBD5E1", font="Calibri", title_sz=1600, body_sz=1300):
    paras = []
    if title:
        paras.append(
            f'<a:p><a:r><a:rPr lang="en-US" sz="{title_sz}" b="1" dirty="0">'
            f'<a:solidFill><a:srgbClr val="{title_hex}"/></a:solidFill>'
            f'<a:latin typeface="{font}"/></a:rPr><a:t>{xml_esc(title)}</a:t></a:r></a:p>'
        )
    for line in body_lines:
        paras.append(
            f'<a:p><a:pPr marL="140000"><a:spcBef><a:spcPts val="300"/></a:spcBef></a:pPr>'
            f'<a:r><a:rPr lang="en-US" sz="{body_sz}" dirty="0">'
            f'<a:solidFill><a:srgbClr val="{body_hex}"/></a:solidFill>'
            f'<a:latin typeface="{font}"/></a:rPr><a:t>{xml_esc(line)}</a:t></a:r></a:p>'
        )
    return (
        f'    <p:sp><p:nvSpPr><p:cNvPr id="{sp_id}" name="{xml_esc(name)}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
        f'      <p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
        f'      <a:prstGeom prst="roundRect"><a:avLst><a:gd name="adj" fmla="val 6000"/></a:avLst></a:prstGeom>'
        f'      <a:solidFill><a:srgbClr val="{fill_hex}"/></a:solidFill>'
        f'      <a:ln w="19050"><a:solidFill><a:srgbClr val="{border_hex}"/></a:solidFill></a:ln></p:spPr>'
        f'      <p:txBody><a:bodyPr wrap="square" lIns="140000" rIns="140000" tIns="100000" bIns="100000"/>'
        f'      <a:lstStyle/>' + "".join(paras) + '</p:txBody></p:sp>'
    )


def make_arrow_shape(sp_id, x, y, cx, cy, fill_hex="38BDF8"):
    return (
        f'    <p:sp><p:nvSpPr><p:cNvPr id="{sp_id}" name="Arrow{sp_id}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
        f'      <p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
        f'      <a:prstGeom prst="rightArrow"><a:avLst/></a:prstGeom>'
        f'      <a:solidFill><a:srgbClr val="{fill_hex}"/></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr>'
        f'      <p:txBody><a:bodyPr/><a:lstStyle/><a:p/></p:txBody></p:sp>'
    )


def build_pptx(out_path, deck_title, subtitle, slides_spec):
    """Build a complete, PowerPoint/Keynote-compliant OOXML .pptx archive with diagrams and code boxes."""
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    n = len(slides_spec)

    content_types = [
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">',
        '  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>',
        '  <Default Extension="xml" ContentType="application/xml"/>',
        '  <Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>',
        '  <Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>',
        '  <Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>',
        '  <Override PartName="/ppt/presProps.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presProps+xml"/>',
        '  <Override PartName="/ppt/viewProps.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.viewProps+xml"/>',
        '  <Override PartName="/ppt/tableStyles.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.tableStyles+xml"/>',
        '  <Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>',
        '  <Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>',
        '  <Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>',
    ]
    for i in range(1, n + 1):
        content_types.append(
            f'  <Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>'
        )
    content_types.append('</Types>')

    root_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>'
        '  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
        '  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>'
        '</Relationships>'
    )

    core_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" '
        'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
        f'  <dc:title>{xml_esc(deck_title)}</dc:title>'
        f'  <dc:subject>{xml_esc(subtitle)}</dc:subject>'
        '  <dc:creator>Yau Ka Cheung</dc:creator>'
        '  <dcterms:created xsi:type="dcterms:W3CDTF">2026-12-06T00:00:00Z</dcterms:created>'
        '  <dcterms:modified xsi:type="dcterms:W3CDTF">2026-12-06T00:00:00Z</dcterms:modified>'
        '</cp:coreProperties>'
    )

    app_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">'
        '  <Application>Web Programming and Interface Design Builder</Application>'
        f'  <Slides>{n}</Slides>'
        '  <PresentationFormat>Widescreen</PresentationFormat>'
        '</Properties>'
    )

    pres_props_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<p:presentationPr xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
        'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"/>'
    )

    view_props_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<p:viewPr xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
        'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
        '  <p:normalViewPr><p:restoredLeft sz="15620"/><p:restoredTop sz="94660"/></p:normalViewPr>'
        '</p:viewPr>'
    )

    table_styles_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<a:tblStyleLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" def="{5C22544A-7EE6-4342-B048-85BDC9FD1C3A}"/>'
    )

    pres_rels = [
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">',
        '  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>',
        '  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/presProps" Target="presProps.xml"/>',
        '  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/viewProps" Target="viewProps.xml"/>',
        '  <Relationship Id="rId4" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="theme/theme1.xml"/>',
        '  <Relationship Id="rId5" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/tableStyles" Target="tableStyles.xml"/>',
    ]
    sld_id_lst = []
    for i in range(1, n + 1):
        rid = f"rId{i + 5}"
        pres_rels.append(
            f'  <Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i}.xml"/>'
        )
        sld_id_lst.append(f'    <p:sldId id="{255 + i}" r:id="{rid}"/>')
    pres_rels.append('</Relationships>')

    presentation_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
        'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" saveSubsetFonts="1">'
        '  <p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst>'
        '  <p:sldIdLst>\n' + "\n".join(sld_id_lst) + '\n  </p:sldIdLst>'
        '  <p:sldSz cx="12192000" cy="6858000"/>'
        '  <p:notesSz cx="6858000" cy="9144000"/>'
        '</p:presentation>'
    )

    master_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>'
        '  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/>'
        '</Relationships>'
    )

    slide_master_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
        'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
        '  <p:cSld><p:bg><p:bgPr><a:solidFill><a:srgbClr val="0F172A"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>'
        '  <p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
        '  <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld>'
        '  <p:clrMap bg1="dk1" tx1="lt1" bg2="dk2" tx2="lt2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>'
        '  <p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst>'
        '</p:sldMaster>'
    )

    layout_rels = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/>'
        '</Relationships>'
    )

    slide_layout_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
        'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" type="blank" preserve="1">'
        '  <p:cSld name="Blank"><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
        '  <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree></p:cSld>'
        '</p:sldLayout>'
    )

    theme_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="WPIDTheme">'
        '  <a:themeElements>'
        '    <a:clrScheme name="WPID">'
        '      <a:dk1><a:srgbClr val="0F172A"/></a:dk1><a:lt1><a:srgbClr val="F8FAFC"/></a:lt1>'
        '      <a:dk2><a:srgbClr val="1E293B"/></a:dk2><a:lt2><a:srgbClr val="CBD5E1"/></a:lt2>'
        '      <a:accent1><a:srgbClr val="38BDF8"/></a:accent1><a:accent2><a:srgbClr val="34D399"/></a:accent2>'
        '      <a:accent3><a:srgbClr val="F59E0B"/></a:accent3><a:accent4><a:srgbClr val="A78BFA"/></a:accent4>'
        '      <a:accent5><a:srgbClr val="FB7185"/></a:accent5><a:accent6><a:srgbClr val="2DD4BF"/></a:accent6>'
        '      <a:hlink><a:srgbClr val="38BDF8"/></a:hlink><a:folHlink><a:srgbClr val="A78BFA"/></a:folHlink>'
        '    </a:clrScheme>'
        '    <a:fontScheme name="WPIDFonts">'
        '      <a:majorFont><a:latin typeface="Calibri"/></a:majorFont>'
        '      <a:minorFont><a:latin typeface="Calibri"/></a:minorFont>'
        '    </a:fontScheme>'
        '    <a:fmtScheme name="WPIDFmt"><a:fillStyleLst><a:solidFill><a:srgbClr val="1E293B"/></a:solidFill></a:fillStyleLst>'
        '    <a:lnStyleLst><a:ln w="9525"><a:solidFill><a:srgbClr val="38BDF8"/></a:solidFill></a:ln></a:lnStyleLst>'
        '    <a:effectStyleLst><a:effectStyle><a:effectLst/></a:effectStyle></a:effectStyleLst>'
        '    <a:bgFillStyleLst><a:solidFill><a:srgbClr val="0F172A"/></a:solidFill></a:bgFillStyleLst></a:fmtScheme>'
        '  </a:themeElements>'
        '</a:theme>'
    )

    slide_rels_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        '  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>'
        '</Relationships>'
    )

    def render_slide(idx, spec):
        kind = spec["kind"]
        heading = spec["title"]
        footer = f"CSCI 380: Web Programming & Interface Design  |  {deck_title}  |  Slide {idx} of {n}"
        shapes = []

        # Top accent stripe + slide header
        shapes.append(
            '    <p:sp><p:nvSpPr><p:cNvPr id="2" name="AccentBar"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
            '      <p:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="12192000" cy="91440"/></a:xfrm>'
            '      <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
            '      <a:solidFill><a:srgbClr val="38BDF8"/></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr>'
            '      <p:txBody><a:bodyPr/><a:lstStyle/><a:p/></p:txBody></p:sp>'
        )
        shapes.append(
            '    <p:sp><p:nvSpPr><p:cNvPr id="3" name="SlideTitle"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
            '      <p:spPr><a:xfrm><a:off x="548640" y="274320"/><a:ext cx="11094720" cy="731520"/></a:xfrm>'
            '      <a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr>'
            f'      <p:txBody><a:bodyPr wrap="square"/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="2800" b="1" dirty="0">'
            f'<a:solidFill><a:srgbClr val="38BDF8"/></a:solidFill><a:latin typeface="Calibri"/></a:rPr>'
            f'<a:t>{xml_esc(heading)}</a:t></a:r></a:p></p:txBody></p:sp>'
        )

        if kind == "title":
            shapes.append(make_rect_shape(
                10, "HeroCard", 548640, 1280160, 11094720, 4480560, "111C33", "38BDF8",
                spec["subtitle"], spec["bullets"], title_hex="F8FAFC", body_hex="CBD5E1", title_sz=2400, body_sz=1700
            ))
        elif kind == "diagram":
            nodes = spec["nodes"]
            xs = [548640, 4480560, 8412480]
            for j, (ntitle, nbody, ncolor) in enumerate(nodes[:3]):
                shapes.append(make_rect_shape(
                    10 + j, f"DiagramNode{j + 1}", xs[j], 1280160, 3230880, 2651760, "1E293B", ncolor,
                    ntitle, nbody.splitlines(), title_hex=ncolor, body_hex="E2E8F0", title_sz=1800, body_sz=1400
                ))
            shapes.append(make_arrow_shape(20, 3870960, 2377440, 518160, 457200, "38BDF8"))
            shapes.append(make_arrow_shape(21, 7802880, 2377440, 518160, 457200, "34D399"))
            shapes.append(make_rect_shape(
                22, "DiagramSummary", 548640, 4206240, 11094720, 1737360, "172033", "F59E0B",
                spec.get("caption_title", "Architectural Key Takeaways"), spec["notes"],
                title_hex="FCD34D", body_hex="E2E8F0", title_sz=1600, body_sz=1400
            ))
        elif kind == "code":
            code_lines = spec["code"].splitlines()[:15]
            shapes.append(make_rect_shape(
                10, "CodePanel", 548640, 1188720, 7406640, 4846320, "070D19", "34D399",
                f"Sample Code ({spec.get('lang', 'code')})", code_lines,
                title_hex="34D399", body_hex="E2E8F0", font="Menlo", title_sz=1500, body_sz=1150
            ))
            shapes.append(make_rect_shape(
                11, "WalkthroughPanel", 8138160, 1188720, 3505200, 4846320, "1E293B", "38BDF8",
                "Code Walkthrough", spec["notes"],
                title_hex="38BDF8", body_hex="CBD5E1", font="Calibri", title_sz=1600, body_sz=1350
            ))
        elif kind == "two_col":
            shapes.append(make_rect_shape(
                10, "LeftCol", 548640, 1188720, 5394960, 4846320, "1E293B", "38BDF8",
                spec["left_title"], spec["left_bullets"], title_hex="38BDF8", body_hex="E2E8F0", title_sz=1800, body_sz=1450
            ))
            shapes.append(make_rect_shape(
                11, "RightCol", 6248400, 1188720, 5394960, 4846320, "172033", "34D399",
                spec["right_title"], spec["right_bullets"], title_hex="34D399", body_hex="E2E8F0", title_sz=1800, body_sz=1450
            ))
        else:
            shapes.append(make_rect_shape(
                10, "BodyCard", 548640, 1188720, 11094720, 4846320, "1E293B", "334155",
                spec.get("subhead", ""), spec["bullets"], title_hex="F59E0B", body_hex="E2E8F0", title_sz=1700, body_sz=1550
            ))

        # Footer
        shapes.append(
            '    <p:sp><p:nvSpPr><p:cNvPr id="99" name="Footer"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
            '      <p:spPr><a:xfrm><a:off x="548640" y="6248400"/><a:ext cx="11094720" cy="365760"/></a:xfrm>'
            '      <a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr>'
            f'      <p:txBody><a:bodyPr wrap="square"/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US" sz="1100" dirty="0">'
            f'<a:solidFill><a:srgbClr val="94A3B8"/></a:solidFill><a:latin typeface="Calibri"/></a:rPr>'
            f'<a:t>{xml_esc(footer)}</a:t></a:r></a:p></p:txBody></p:sp>'
        )

        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
            'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
            '  <p:cSld><p:bg><p:bgPr><a:solidFill><a:srgbClr val="0F172A"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>'
            '  <p:spTree>'
            '    <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
            '    <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>\n'
            + "\n".join(shapes)
            + '\n  </p:spTree></p:cSld></p:sld>'
        )

    files = {
        "[Content_Types].xml": "\n".join(content_types),
        "_rels/.rels": root_rels,
        "docProps/core.xml": core_xml,
        "docProps/app.xml": app_xml,
        "ppt/presentation.xml": presentation_xml,
        "ppt/_rels/presentation.xml.rels": "\n".join(pres_rels),
        "ppt/presProps.xml": pres_props_xml,
        "ppt/viewProps.xml": view_props_xml,
        "ppt/tableStyles.xml": table_styles_xml,
        "ppt/slideMasters/slideMaster1.xml": slide_master_xml,
        "ppt/slideMasters/_rels/slideMaster1.xml.rels": master_rels,
        "ppt/slideLayouts/slideLayout1.xml": slide_layout_xml,
        "ppt/slideLayouts/_rels/slideLayout1.xml.rels": layout_rels,
        "ppt/theme/theme1.xml": theme_xml,
    }
    for idx, spec in enumerate(slides_spec, 1):
        files[f"ppt/slides/slide{idx}.xml"] = render_slide(idx, spec)
        files[f"ppt/slides/_rels/slide{idx}.xml.rels"] = slide_rels_xml

    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for name, content in files.items():
            ET.fromstring(content.encode("utf-8"))
            zf.writestr(name, content.encode("utf-8"))


def parse_chapter_rich(md_path):
    with open(md_path, "r", encoding="utf-8") as f:
        text = f.read()
    lines = text.splitlines()
    title = "Chapter"
    objectives = []
    sections = []
    code_blocks = []
    questions = []
    mode = None
    cur_sec = None
    in_code = False
    code_lang = ""
    code_buf = []
    last_heading = "Sample Implementation"

    for line in lines:
        if line.strip().startswith("```"):
            if not in_code:
                in_code = True
                code_lang = line.strip()[3:].strip() or "code"
                code_buf = []
            else:
                code_blocks.append((last_heading, code_lang, "\n".join(code_buf)))
                in_code = False
            continue
        if in_code:
            code_buf.append(line)
            continue
        if line.startswith("# "):
            title = line[2:].strip()
        elif line.startswith("## Learning Objectives"):
            mode = "obj"
        elif line.startswith("## Review Questions"):
            mode = "rev"
        elif line.startswith("## ") or line.startswith("### "):
            mode = "sec"
            sec_title = line.lstrip("#").strip()
            last_heading = sec_title
            cur_sec = [sec_title, []]
            sections.append(cur_sec)
        elif mode == "obj" and line.strip().startswith("- "):
            objectives.append(line.strip()[2:])
        elif mode == "rev" and re.match(r"^\d+\.\s+", line.strip()):
            questions.append(re.sub(r"^\d+\.\s+", "", line.strip()))
        elif mode == "sec" and cur_sec is not None:
            s = line.strip()
            if s and not s.startswith("![") and not s.startswith("*Figure") and not s.startswith("|"):
                cleaned = re.sub(r"`([^`]+)`", r"\1", s)
                cleaned = re.sub(r"\*\*([^*]+)\*\*", r"\1", cleaned)
                if len(cleaned) > 12:
                    cur_sec[1].append(cleaned[:165])
    return title, objectives, sections, code_blocks, questions


def generate_weekly_materials():
    for wk, ch_file, lab_title, diag_nodes, lab_cmd in WEEK_SPECS:
        ch_path = os.path.join(CHAPTERS_DIR, ch_file)
        ch_title, objectives, sections, code_blocks, questions = parse_chapter_rich(ch_path)
        wk_str = f"{wk:02d}"

        # === 1. BUILD 18-SLIDE 1.5-HOUR LECTURE DECK (WITH DIAGRAMS + SAMPLE CODE) ===
        lec = [
            {
                "kind": "title",
                "title": f"Week {wk} Lecture: {ch_title}",
                "subtitle": "CSCI 380: Web Programming and Interface Design",
                "bullets": [
                    "Instructor: Yau Ka Cheung  |  East Texas A&M University",
                    f"Canonical Reference: chapters/{ch_file}",
                    f"Companion Hands-On Lab: {lab_title}",
                    "Includes: System Architecture Diagrams, Production Code Listings & Debugging Checklists",
                ],
            },
            {
                "kind": "bullets",
                "title": "Learning Objectives & Session Roadmap",
                "subhead": "By the end of this lecture, you will be able to:",
                "bullets": [f"- {o}" for o in objectives[:6]],
            },
            {
                "kind": "diagram",
                "title": f"Architecture Diagram: {ch_title}",
                "nodes": diag_nodes,
                "caption_title": "End-to-End Architectural Data Flow",
                "notes": [
                    f"- Layer 1 ({diag_nodes[0][0]}): Initiates structured requests, markup, or typed state.",
                    f"- Layer 2 ({diag_nodes[1][0]}): Enforces layout, routing, validation, or async concurrency.",
                    f"- Layer 3 ({diag_nodes[2][0]}): Guarantees persistence, accessibility, or hardened delivery.",
                ],
            },
        ]

        # Add real chapter concept slides (up to 6 rich concept slides)
        for sec_title, sec_lines in sections[:6]:
            bullets = [f"- {ln}" for ln in sec_lines[:6]] or [f"- Core engineering patterns and implementation details for {sec_title}."]
            lec.append({
                "kind": "bullets",
                "title": sec_title,
                "subhead": f"Deep Dive — {ch_title}",
                "bullets": bullets,
            })

        # Add real monospace Sample Code slides from the chapter (4–5 code slides!)
        code_slides_added = 0
        for sec_name, lang, code_txt in code_blocks[:5]:
            lec.append({
                "kind": "code",
                "title": f"Worked Code: {sec_name}",
                "lang": lang.upper(),
                "code": code_txt,
                "notes": [
                    f"- Language / Runtime: {lang.upper()} (2026 LTS toolchain).",
                    "- Trace inputs, edge cases, and error boundaries line by line.",
                    "- Notice explicit validation, safe defaults, and zero hardcoded secrets.",
                    "- Reuse this pattern directly inside this week's hands-on lab.",
                ],
            })
            code_slides_added += 1

        # Guarantee at least 3 code slides even for chapters with fewer fenced blocks
        while code_slides_added < 3:
            lec.append({
                "kind": "code",
                "title": f"Applied CLI & Verification Pattern (Week {wk})",
                "lang": "BASH / JS",
                "code": lab_cmd,
                "notes": [
                    "- Run verification commands after every incremental code change.",
                    "- Confirm HTTP status codes, JSON shapes, and DevTools console output.",
                ],
            })
            code_slides_added += 1

        # Add a second native Diagram slide (Request/Error Lifecycle & Trade-Offs)
        lec.append({
            "kind": "diagram",
            "title": "Security, Validation & Debugging Pipeline",
            "nodes": [
                ("1. Input Boundary", "Validate types\nSanitize strings\nCheck auth/CORS", "38BDF8"),
                ("2. Core Execution", "Pure transforms\nParameterized DB\nGraceful errors", "34D399"),
                ("3. Verification", "DevTools Audit\ncurl / node:test\nZero leak logs", "A78BFA"),
            ],
            "caption_title": "Production Engineering Guardrails",
            "notes": [
                "- Never trust client-supplied input; enforce validation at the server/API boundary.",
                "- Handle non-2xx responses, timeouts, and empty states explicitly in both UI and API.",
                "- Verify WCAG 2.2 accessibility and automated test suites before every merge.",
            ],
        })

        # Add Two-Column Comparison & Pitfalls slide
        lec.append({
            "kind": "two_col",
            "title": "Engineering Trade-Offs & Common Pitfalls",
            "left_title": "Recommended 2026 Patterns",
            "left_bullets": [
                "- Use semantic HTML5, WCAG 2.2 AA contrast, and native controls.",
                "- Prefer immutable state, AbortController cleanup, and strict equality.",
                "- Parameterize SQL (mysql2) and sanitize MongoDB filters (Mongoose 9).",
                "- Keep Express 5 / Hapi 21 routes modular with Joi validation.",
                "- Serve React builds and proxy /api behind Nginx TLS + PM2.",
            ],
            "right_title": "Anti-Patterns to Avoid",
            "right_bullets": [
                "- Assigning untrusted user strings to innerHTML (DOM XSS risk).",
                "- Ignoring fetch() response.ok or omitting useEffect cleanup.",
                "- Using array index keys on dynamic, filterable React lists.",
                "- Exposing database ports (3306 / 27017) publicly on cloud hosts.",
                "- Leaking stack traces, .env files, or secrets in API responses.",
            ],
        })

        # Add Bridge to Lab, Review Questions, and Summary
        lec.append({
            "kind": "bullets",
            "title": f"Bridge to Week {wk} Hands-On Lab",
            "subhead": lab_title,
            "bullets": [
                f"- Lab Guide: student/labs/week-{wk_str}-lab.md",
                f"- Lab Slides: student/labs/Week_{wk_str}_Lab.pptx",
                "- Prepare your local toolchain (Node.js 26 LTS, Git, VS Code, browser DevTools).",
                "- Apply the worked code patterns from this lecture to complete all verification checks.",
            ],
        })
        lec.append({
            "kind": "bullets",
            "title": "Chapter Review & Discussion Questions",
            "subhead": "Prepare concise technical answers for class discussion and exam prep:",
            "bullets": [f"{i}. {q}" for i, q in enumerate(questions[:6], 1)],
        })

        # Pad or trim cleanly to exactly 18 slides (ideal for a 1.5-hour lecture)
        extra_idx = 6
        while len(lec) < 18 and extra_idx < len(sections):
            st, sl = sections[extra_idx]
            lec.insert(-2, {
                "kind": "bullets",
                "title": st,
                "subhead": f"Extended Topic — {ch_title}",
                "bullets": [f"- {ln}" for ln in sl[:6]] or [f"- Applied production design for {st}."],
            })
            extra_idx += 1
        while len(lec) < 18:
            lec.insert(-1, {
                "kind": "two_col",
                "title": f"Applied Architecture Case Study (Week {wk})",
                "left_title": "Design Specification",
                "left_bullets": [
                    f"- Apply {ch_title} to a multi-user production web application.",
                    "- Define clear request/response schemas and state ownership.",
                    "- Isolate configuration in environment variables.",
                ],
                "right_title": "Verification Criteria",
                "right_bullets": [
                    "- Inspect live requests in DevTools Network tab and curl.",
                    "- Validate zero console warnings, zero 500 leaks, and WCAG AA contrast.",
                    "- Document setup and test commands in README.md.",
                ],
            })
        lec = lec[:18]

        lec_pptx = os.path.join(STUDENT_DIR, "lectures", f"Week_{wk_str}_Lecture.pptx")
        build_pptx(lec_pptx, f"Week {wk} Lecture", ch_title, lec)
        shutil.copy2(lec_pptx, os.path.join(DOCS_DIR, "lectures", f"Week_{wk_str}_Lecture.pptx"))

        # === 2. BUILD 12-SLIDE 1.5-HOUR LAB DECK (WITH DIAGRAM + STARTER/TARGET CODE) ===
        sample1 = code_blocks[0][2] if len(code_blocks) > 0 else lab_cmd
        sample1_lang = code_blocks[0][1].upper() if len(code_blocks) > 0 else "CODE"
        sample2 = code_blocks[1][2] if len(code_blocks) > 1 else lab_cmd
        sample2_lang = code_blocks[1][1].upper() if len(code_blocks) > 1 else "CODE"
        sample3 = code_blocks[2][2] if len(code_blocks) > 2 else lab_cmd
        sample3_lang = code_blocks[2][1].upper() if len(code_blocks) > 2 else "CODE"

        lab = [
            {
                "kind": "title",
                "title": f"Week {wk} Hands-On Lab: {lab_title}",
                "subtitle": f"Aligned with {ch_title}",
                "bullets": [
                    "CSCI 380: Web Programming and Interface Design",
                    f"Lab Guide: student/labs/week-{wk_str}-lab.md",
                    "Goal: Build, test, and verify a complete working module from scratch.",
                ],
            },
            {
                "kind": "bullets",
                "title": "Lab Objectives & Deliverables",
                "subhead": "What you will build and verify in this session:",
                "bullets": [f"- {o}" for o in objectives[:5]] + ["- Push clean source files (excluding node_modules and .env) with a README."],
            },
            {
                "kind": "diagram",
                "title": "Lab Architecture & Execution Workflow",
                "nodes": diag_nodes,
                "caption_title": "Step-by-Step Build Flow",
                "notes": [
                    "- Step 1: Scaffold folder structure and verify local toolchain versions.",
                    "- Step 2: Implement core modules using the sample code listings on the next slides.",
                    "- Step 3: Run DevTools, curl, or automated tests to confirm every acceptance criterion.",
                ],
            },
            {
                "kind": "two_col",
                "title": "Prerequisites & Workspace Folder Layout",
                "left_title": "Required Local Tools",
                "left_bullets": [
                    "- Node.js 26 LTS (node -v) and npm",
                    "- VS Code + Git (clean feature branch)",
                    "- Chromium / Firefox DevTools + curl",
                    "- MySQL/MariaDB & MongoDB (for Weeks 12-15)",
                ],
                "right_title": "Target Directory Structure",
                "right_bullets": [
                    f"- week-{wk_str}/package.json (type: module)",
                    f"- week-{wk_str}/src/ (modular source files)",
                    f"- week-{wk_str}/tests/ (automated checks)",
                    f"- week-{wk_str}/README.md (run & test steps)",
                ],
            },
            {
                "kind": "code",
                "title": "Task 1: Project Scaffolding & CLI Verification",
                "lang": "BASH",
                "code": f"mkdir -p week-{wk_str}/src && cd week-{wk_str}\n{lab_cmd}",
                "notes": [
                    "- Initialize your workspace cleanly before editing files.",
                    "- Confirm runtime versions and zero dependency warnings.",
                    "- Keep .gitignore excluding node_modules/ and .env.",
                ],
            },
            {
                "kind": "code",
                "title": "Task 2: Core Implementation (Part A)",
                "lang": sample1_lang,
                "code": sample1,
                "notes": [
                    "- Implement the primary structure from the chapter reference.",
                    "- Keep functions small, semantic, and strictly typed/validated.",
                    "- Save and test immediately after implementing this module.",
                ],
            },
            {
                "kind": "code",
                "title": "Task 3: Core Implementation (Part B)",
                "lang": sample2_lang,
                "code": sample2,
                "notes": [
                    "- Connect state, routing, validation, or database queries cleanly.",
                    "- Verify edge cases: empty inputs, missing IDs, and malformed JSON.",
                ],
            },
            {
                "kind": "code",
                "title": "Task 4: Hardening, Integration & Edge Cases",
                "lang": sample3_lang,
                "code": sample3,
                "notes": [
                    "- Confirm safe error handling and zero leaked internal details.",
                    "- Test both valid happy-path and invalid 400/404 failure paths.",
                ],
            },
            {
                "kind": "two_col",
                "title": "Task 5: Interactive Testing & DevTools Audit",
                "left_title": "Functional Verification",
                "left_bullets": [
                    "- Exercise every UI control or REST endpoint (GET/POST/PUT/DELETE).",
                    "- Verify HTTP status codes (200, 201, 204, 400, 404) match spec.",
                    "- Confirm data persists across reloads or database queries.",
                ],
                "right_title": "Quality & Accessibility Check",
                "right_bullets": [
                    "- Zero uncaught errors in browser DevTools Console or terminal.",
                    "- Full keyboard navigation (Tab/Enter/Escape) & WCAG AA contrast.",
                    "- Interactive Demo Playground cross-check (docs/playground.html).",
                ],
            },
            {
                "kind": "bullets",
                "title": "Troubleshooting Common Lab Issues",
                "subhead": "Check these items first if your code fails to start or respond:",
                "bullets": [
                    "- Port already in use (EADDRINUSE): inspect with lsof -i :4000 or set PORT=4001.",
                    "- CORS errors in browser: confirm server CORS allowlist or Vite /api proxy.",
                    "- Module import errors: verify \"type\": \"module\" in package.json and file extensions.",
                    "- Database connection refused: confirm mysql/mariadb or mongod service is running.",
                ],
            },
            {
                "kind": "bullets",
                "title": "Extension Challenge (Optional Deepening)",
                "subhead": "If you finish early, implement one of these production enhancements:",
                "bullets": [
                    "- Add automated assertions using node:test, server.inject(), or Vitest.",
                    "- Add keyboard shortcuts, loading skeletons, or structured JSON logging.",
                    "- Benchmark response latency or Lighthouse score before and after tuning.",
                ],
            },
            {
                "kind": "bullets",
                "title": "Lab Completion & Submission Checklist",
                "subhead": "Verify every item before committing your lab work:",
                "bullets": [
                    "- All core tasks run cleanly with zero runtime or console errors.",
                    "- Source code is modular, formatted, and excludes node_modules/ and .env.",
                    "- README.md documents install, run, and verification commands clearly.",
                    f"- Review Chapter {ch_file[:2]} Review Questions to reinforce exam readiness.",
                ],
            },
        ]

        lab_pptx = os.path.join(STUDENT_DIR, "labs", f"Week_{wk_str}_Lab.pptx")
        build_pptx(lab_pptx, f"Week {wk} Lab", lab_title, lab)
        shutil.copy2(lab_pptx, os.path.join(DOCS_DIR, "labs", f"Week_{wk_str}_Lab.pptx"))

        # === 3. WRITE DETAILED 1.5-HOUR WEEKLY LAB GUIDE ===
        lab_md = f"""# Week {wk} Lab: {lab_title}

**Aligned Chapter:** [{ch_title}](../../chapters/{ch_file})  
**Companion Lecture Slides:** [Week {wk} Lecture Slides (PPTX)](../lectures/Week_{wk_str}_Lecture.pptx)  
**Companion Lab Slides:** [Week {wk} Lab Slides (PPTX)](Week_{wk_str}_Lab.pptx)

## Learning Objectives

""" + "\n".join(f"- {o}" for o in objectives) + f"""

## Architecture Overview

1. **{diag_nodes[0][0]}:** {diag_nodes[0][1].replace(chr(10), ' | ')}
2. **{diag_nodes[1][0]}:** {diag_nodes[1][1].replace(chr(10), ' | ')}
3. **{diag_nodes[2][0]}:** {diag_nodes[2][1].replace(chr(10), ' | ')}

## Hands-On Tasks

### Task 1: Workspace Setup & Toolchain Check
Create a clean `week-{wk_str}` project folder and run the verification baseline:

```bash
mkdir -p week-{wk_str}/src && cd week-{wk_str}
{lab_cmd}
```

### Task 2: Core Implementation
Implement the primary exercise for **{lab_title}** using the worked patterns in {ch_title} (reference starter code in Slide 6–8 of `Week_{wk_str}_Lab.pptx`).

### Task 3: Validation, Security & Edge-Case Testing
- Test invalid inputs, missing records (`404`), and empty UI states.
- Confirm zero uncaught exceptions in browser DevTools Console or server terminal logs.
- Verify keyboard accessibility (`Tab`, `Enter`, `Escape`) and WCAG 2.2 AA contrast for UI tasks.

### Task 4: Documentation & Repository Hygiene
- Add a concise `README.md` listing setup, run, and verification commands.
- Confirm `.gitignore` excludes `node_modules/` and `.env` before committing.
"""
        with open(os.path.join(STUDENT_DIR, "labs", f"week-{wk_str}-lab.md"), "w", encoding="utf-8") as f:
            f.write(lab_md)

    print("Generated 14 detailed weekly lab guides, 14 Lecture PPTX (18 rich slides each), and 14 Lab PPTX (12 rich slides each).")


def generate_student_assessments_and_instructor():
    assignments = [
        ("assignment-01-html5-css3-portfolio.md", "Assignment 1: Semantic HTML5 & Responsive CSS3 Interface", "Chapters 1–2", "Build a W3C-valid, WCAG 2.2 AA accessible multi-section portfolio using Flexbox, CSS Grid, CSS selectors/animations, and responsive breakpoints."),
        ("assignment-02-react-19-vite-router.md", "Assignment 2: React 19 Multi-Page SPA with Vite 8 & Hooks", "Chapters 5–7", "Build a multi-page React 19 application with React Router, CSS Modules, useActionState, Context + useReducer, and custom hooks."),
        ("assignment-03-express-hapi-joi-api.md", "Assignment 3: Validated REST API in Express.js 5 & Hapi.js 21", "Chapters 8–10", "Implement a modular CRUD REST API with Joi validation, structured error handling (@hapi/boom / Express error middleware), JWT/bcrypt auth, and explicit CORS allowlists."),
        ("assignment-04-fullstack-sql-nosql-lemp.md", "Assignment 4: Full-Stack Persistence (MySQL/MongoDB) & LEMP Deployment", "Chapters 11–14", "Connect a React 19 frontend to a Node.js API backed by MySQL 8.4/MariaDB or MongoDB 8/9, add automated tests, and write a production Nginx + PHP-FPM + PM2 deployment configuration."),
    ]
    for fname, title, scope, desc in assignments:
        content = f"# {title}\n\n**Scope:** {scope}\n\n## Specification\n\n{desc}\n\n## Deliverables\n\n- Clean Git repository with `README.md` setup instructions\n- Passing automated or DevTools verification evidence\n- Zero committed secrets, credentials, or `node_modules/` folders\n"
        with open(os.path.join(STUDENT_DIR, "assignments", fname), "w", encoding="utf-8") as f:
            f.write(content)

    midterm_guide = """# Midterm Exam Study Guide (Week 8)

**Format:** 60 Multiple-Choice Questions (No lecture or lab during Week 8)  
**Coverage:** Chapters 1–7 (Weeks 1–7)

## Core Topics to Review

1. **Web Architecture & HTML5 (Ch. 1):** DNS, TCP vs. UDP/QUIC, HTTP methods, status classes, caching (`Cache-Control`, `ETag`), semantic HTML5 landmarks, accessible forms.
2. **Modern CSS3 (Ch. 2):** Cascade layers (`@layer`), specificity, `border-box`, Flexbox vs. CSS Grid, `@media` & `@container` queries, selectors (`:has()`, combinators), animations, WCAG 2.2 AA contrast.
3. **JavaScript & DOM (Ch. 3):** `const`/`let`, `===`, `map`/`filter`/`reduce`, `Map`/`Set`/`Object.groupBy()`, closures, event delegation, `textContent` vs. `innerHTML`, Web Storage & BOM APIs.
4. **Async JS & Fetch (Ch. 4):** Event loop (microtasks vs. macrotasks), Promises, `async`/`await`, `response.ok`, `AbortController`, `AbortSignal.timeout()`, CORS preflight, SSE vs. WebSockets.
5. **React 19 Fundamentals & Hooks (Ch. 5–7):** Vite 8 HMR, JSX, props, stable `key` props, immutable `useState`, `useEffect` cleanup, `useActionState`, `useOptimistic`, `<ViewTransition>`, React Router, CSS Modules, Context + `useReducer`, custom hooks, WCAG 2.2 & Core Web Vitals.
"""
    final_guide = """# Final Exam Study Guide (Week 16)

**Format:** 60 Multiple-Choice Questions (Cumulative, emphasis on Chapters 8–14; no lecture or lab during Week 16)  
**Coverage:** Chapters 1–14 (Weeks 1–15)

## Core Topics to Review

1. **Node.js 26 LTS (Ch. 8):** V8, libuv event loop & worker threads, non-blocking I/O, ES Modules (`node:`), `fs/promises`, `node:http`, `node:url`, `node:path`, `node:events`, `node:crypto`, streams/backpressure, `node:sqlite`, Permission Model.
2. **Express.js 5 & Hapi.js 21 (Ch. 9):** REST constraints, URI versioning, idempotency, Express 5 native async error forwarding & named `/*splat` routes, Hapi 21 lifecycle, plugins, `h` toolkit.
3. **Validation & API Security (Ch. 10):** Joi schemas (`stripUnknown`), `@hapi/boom`, Argon2id/bcrypt password hashing, JWT authentication, RBAC/BOLA prevention, CORS allowlists, Helmet, rate limiting (`429`).
4. **MySQL 8.4 / MariaDB 11.8 (Ch. 11):** ER modeling (1:N, M:N junction tables), 3NF normalization, SQL CRUD/JOINs, composite indexing, `EXPLAIN`, N+1 elimination, `mysql2/promise` parameterized queries, ACID transactions.
5. **MongoDB 8/9 & Mongoose 9 (Ch. 12):** BSON documents, embedding vs. referencing (`.populate()`), 16 MB limit, `.lean()`, Aggregation Pipeline, `sanitizeFilter`, cursor pagination, multi-document transactions.
6. **Full-Stack Testing & TypeScript (Ch. 13):** Vite `/api` proxy, shared TypeScript DTOs, Hapi `server.inject()`, Supertest, `node:test`, Vitest + React Testing Library, CI quality gates.
7. **LEMP & Cloud Hosting (Ch. 14):** AWS EC2 Security Groups, UFW, Ubuntu 24.04/26.04 LTS, Nginx static SPA `try_files`, `/api/` reverse proxy, PHP-FPM Unix sockets, PM2 + `systemd`, Certbot TLS, troubleshooting (`502`/`404`/`403`).
"""
    with open(os.path.join(STUDENT_DIR, "exams", "midterm-study-guide.md"), "w", encoding="utf-8") as f:
        f.write(midterm_guide)
    with open(os.path.join(STUDENT_DIR, "exams", "final-exam-study-guide.md"), "w", encoding="utf-8") as f:
        f.write(final_guide)

    project_spec = """# Final Group Project Specification

**Weight:** 20% of Course Grade (3 Milestones across Weeks 9, 13, and 15)  
**Target Stack:** React 19 + Vite 8, Express.js 5 or Hapi.js 21 + Joi, MySQL 8.4/MariaDB or MongoDB 8/9 + Mongoose 9, Ubuntu LTS + Nginx + PM2

## Part 1: Architecture Proposal & Contracts (Due Week 9)

- Problem statement, target personas, and responsive UI wireframes (mobile + desktop).
- Normalized ER diagram (for MySQL/MariaDB) or embedded/referenced BSON schema diagram (for MongoDB).
- Complete REST API contract table (`GET`, `POST`, `PUT`/`PATCH`, `DELETE`, status codes, Joi payload schemas).
- Team Git repository initialized with branch protection and `.gitignore` (excluding `node_modules/` and `.env`).

## Part 2: Working Full-Stack Prototype (Due Week 13)

- Multi-page React 19 SPA with React Router, CSS Modules, loading/error states, and WCAG 2.2 AA contrast.
- Live Express.js 5 or Hapi.js 21 backend connected to MySQL/MariaDB (`mysql2/promise`) or MongoDB (`mongoose@9`).
- Server-side Joi validation (`stripUnknown: true`), structured `@hapi/boom` or centralized Express errors, and authentication (`bcrypt`/JWT).

## Part 3: Production Deployment, Testing & Live Demo (Due Week 15)

- Automated API tests (`server.inject()` or Supertest with `node:test`) and React UI tests (Vitest + RTL).
- Production deployment guide and Nginx server block serving React `dist/` (`try_files $uri $uri/ /index.html;`) and reverse-proxying `/api/` to PM2-managed Node.js (plus HTTPS/Certbot verification).
- Final technical report and live end-to-end team demonstration.
"""
    with open(os.path.join(STUDENT_DIR, "final-project", "project-specification.md"), "w", encoding="utf-8") as f:
        f.write(project_spec)

    if os.path.isdir(REF_INST_DIR):
        for sub in ("Exams", "Quizzes"):
            src_dir = os.path.join(REF_INST_DIR, sub)
            if os.path.isdir(src_dir):
                for fname in os.listdir(src_dir):
                    if not fname.startswith("."):
                        shutil.copy2(os.path.join(src_dir, fname), os.path.join(INSTRUCTOR_DIR, "exams", fname))

    with open(os.path.join(INSTRUCTOR_DIR, "rubrics", "grading-rubrics.md"), "w", encoding="utf-8") as f:
        f.write("# Instructor Grading Rubrics (Private)\n\n- **Functionality & Spec Compliance (40%)**\n- **Architecture, Code Quality & Validation (25%)**\n- **Security, Accessibility & Error Handling (20%)**\n- **Testing & Documentation (15%)**\n")

    with open(os.path.join(INSTRUCTOR_DIR, "solutions", "instructor-solutions-index.md"), "w", encoding="utf-8") as f:
        f.write("# Instructor Solutions Index (Private)\n\nReference implementations for Weeks 1–15 labs, Assignments 1–4, and Final Group Project are stored strictly inside `instructor/` and excluded from public Git commits via `.gitignore`.\n")

    print("Generated solution-free student/ portal and private instructor/ package.")


if __name__ == "__main__":
    generate_weekly_materials()
    generate_student_assessments_and_instructor()
