#!/usr/bin/env python3
"""Build a teacher and a student handout (A4 PDFs) from a questions.json file.

Usage:
    python3 build_handout.py questions.json output_folder

Needs Python 3.8+ and Playwright with Chromium:
    pip install playwright
    playwright install chromium

The JSON format is described in the skill's SKILL.md and in docs/question-format.md.
Output: <file_stem>-teacher.pdf and <file_stem>-student.pdf in output_folder.
"""
import json, re, sys, html, pathlib

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.exit("Playwright is not installed. Run: pip install playwright && playwright install chromium")

CSS = """
@page { size: A4; margin: 22mm 20mm 20mm 20mm; }
* { box-sizing: border-box; }
body { font-family: 'Inter', 'Helvetica Neue', Arial, sans-serif; color: #1f1f1f;
       font-size: 10.5pt; line-height: 1.5; margin: 0; }
h1 { font-size: 17pt; font-weight: 800; margin: 0 0 8mm; letter-spacing: .2px; }
h2 { font-size: 13pt; font-weight: 800; margin: 9mm 0 3mm; break-after: avoid; }
h2:first-of-type { margin-top: 0; }
.q { break-inside: avoid; margin: 0 0 5mm; }
.qt { margin: 0 0 2.5mm; }
.sol { background: #f7f7f5; border-radius: 6px; padding: 3.5mm 4mm 3mm; }
.idea { margin: 0 0 2.5mm; }
ol.steps { list-style: none; padding: 0; margin: 0; counter-reset: s; }
ol.steps > li { counter-increment: s; position: relative; padding-left: 8mm; margin: 0 0 1.8mm; }
ol.steps > li::before { content: counter(s); position: absolute; left: 0; top: .1em;
  width: 5mm; height: 5mm; border-radius: 50%; background: #f6d9a8; color: #8a5a12;
  font-size: 7.5pt; font-weight: 600; display: flex; align-items: center; justify-content: center; }
.hl { color: #1e7a34; font-weight: 600; }
.check { color: #555; font-size: 9pt; margin-top: 2mm; }
.ans { background: #cdebcf; color: #17602a; font-weight: 600; border-radius: 4px;
       padding: 1.6mm 3mm; margin-top: 2mm; }
table { border-collapse: collapse; margin: 1.5mm 0 1mm; font-size: 9pt; }
th { text-align: left; font-weight: 600; padding: .8mm 4mm .8mm 0; border-bottom: 1px solid #ddd; }
td { padding: .8mm 4mm .8mm 0; }
ul.b { margin: 1mm 0 0; padding-left: 5mm; }
.frac { display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; font-size: .9em; }
.frac > span:first-child { border-bottom: 1px solid currentColor; padding: 0 .2em; }
.space { width: 100%; }
.mat { display: inline-grid; grid-template-columns: repeat(var(--c), auto); column-gap: .8em; padding: .1em .5em; margin: 0 .15em; border-left: 1.2px solid currentColor; border-right: 1.2px solid currentColor; border-radius: 7px; vertical-align: middle; text-align: center; line-height: 1.3; }
img.fig { max-width: 70%; display: block; margin: 1mm 0 2mm; }
"""

def md(s):
    s = str(s)
    s = re.sub(r"==(.+?)==", r'<span class="hl">\1</span>', s)
    return s.replace("\n", "<br>")

def table(t):
    h = "".join(f"<th>{md(c)}</th>" for c in t.get("header", []))
    rows = "".join("<tr>" + "".join(f"<td>{md(c)}</td>" for c in r) + "</tr>" for r in t["rows"])
    return f"<table>{'<tr>'+h+'</tr>' if h else ''}{rows}</table>"

def step(st):
    if isinstance(st, str):
        return f"<li>{md(st)}</li>"
    out = md(st.get("text", ""))
    if st.get("bullets"):
        out += '<ul class="b">' + "".join(f"<li>{md(b)}</li>" for b in st["bullets"]) + "</ul>"
    if st.get("table"):
        out += table(st["table"])
    return f"<li>{out}</li>"

def question_html(q, teacher):
    fig = f'<img class="fig" src="{html.escape(q["image"])}">' if q.get("image") else ""
    body = f'<div class="qt">{md(q["question"])}</div>{fig}'
    if teacher:
        sol = f'<div class="idea">Idea: {md(q["idea"])}</div>' if q.get("idea") else ""
        sol += '<ol class="steps">' + "".join(step(s) for s in q.get("steps", [])) + "</ol>"
        if q.get("check"):
            sol += f'<div class="check">Check: {md(q["check"])}</div>'
        body += f'<div class="sol">{sol}</div><div class="ans">Answer: {md(q["answer"])}</div>'
    else:
        n = len(q.get("steps", []))
        tables = sum(1 for s in q.get("steps", []) if isinstance(s, dict) and s.get("table"))
        mm = q.get("space_mm") or min(110, 35 + 9 * n + 18 * tables)
        body += f'<div class="space" style="height:{mm}mm"></div>'
    return f'<div class="q">{body}</div>'

def build(data, teacher):
    parts = [f"<h1>{md(data['title'])}</h1>"]
    for i, sec in enumerate(data["sections"], 1):
        parts.append(f"<h2>{i}. {md(sec['subtype'])}</h2>")
        parts += [question_html(q, teacher) for q in sec["questions"]]
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(parts)}</body></html>"

def main():
    if len(sys.argv) != 3:
        sys.exit("Usage: python3 build_handout.py questions.json output_folder")
    src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    data = json.loads(src.read_text(encoding="utf-8"))
    base = data.get("file_stem") or re.sub(r"[^a-z0-9]+", "-", data["title"].lower()).strip("-")
    with sync_playwright() as p:
        b = p.chromium.launch()
        for teacher, suffix in ((True, "teacher"), (False, "student")):
            h = src.parent / f"{base}-{suffix}.html"
            h.write_text(build(data, teacher), encoding="utf-8")
            pg = b.new_page()
            pg.goto(h.resolve().as_uri())
            pg.pdf(path=str(out / f"{base}-{suffix}.pdf"), format="A4", print_background=True,
                   prefer_css_page_size=True)
            pg.close()
            h.unlink()
            print(out / f"{base}-{suffix}.pdf")
        b.close()

if __name__ == "__main__":
    main()
