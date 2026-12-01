#!/usr/bin/env python3
"""build_bh_pdf.py -- rebuild the black hole research PDF with reportlab.

Same toolchain and visual language as build_ym_pdf.py (the Yang-Mills layman guide):
Helvetica body, status badges, section rules, embedded figures, page footer. Adds
markdown table and fenced-code support, which the black hole note needs.

  python3 build_bh_pdf.py            # build + manifest
  python3 build_bh_pdf.py --check    # verify the PDF still matches the note
"""
from __future__ import annotations
import hashlib, json, os, re, sys, time
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (Image, KeepTogether, Paragraph, SimpleDocTemplate,
                                Spacer, Table, TableStyle)

HERE = os.path.dirname(os.path.abspath(__file__))
NOTE = os.path.join(HERE, "Black_Hole_Research_2026-12-01.md")
PDF = os.path.join(HERE, "Black_Hole_Research_2026-12-01.pdf")
MANIFEST = os.path.join(HERE, "build_manifest.json")
REVISED = "2026-12-01"


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


SAFE = {
    "ℓ": "l", "ℏ": "hbar", "☉": "sun", "⊙": "sun", "→": "-&gt;",
    "ℝ": "R", "ℚ": "Q", "ℤ": "Z", "⊗": " (x) ", "≈": "~",
    "≤": "<=", "≥": ">=",
}
SUPERSCRIPTS = str.maketrans("⁻⁰¹²³⁴⁵⁶⁷⁸⁹", "-0123456789")
SUBSCRIPTS = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")


def safe(s):
    s = re.sub(r"[⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+", lambda m: "^" + m.group(0).translate(SUPERSCRIPTS), s)
    s = re.sub(r"[₀₁₂₃₄₅₆₇₈₉]+", lambda m: "_" + m.group(0).translate(SUBSCRIPTS), s)
    for source, replacement in SAFE.items():
        s = s.replace(source, replacement)
    return s


def inline(s):
    s = safe(s)
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)",
               r'<link href="\2" color="#1f4e8a">\1</link>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"`(.+?)`", r'<font face="Courier">\1</font>', s)
    return s


def parse(md):
    md = re.sub(r"\n---\n.*?\n---\n", "\n", md, count=1, flags=re.S)
    md = re.sub(r"\n```\nTYPE:.*?\n```\n", "\n", md, count=1, flags=re.S)
    title, blocks = None, []
    lines = md.splitlines()
    i, buf = 0, []

    def flush():
        if buf:
            blocks.append(("p", " ".join(buf)))
            buf.clear()

    while i < len(lines):
        raw = lines[i]
        s = raw.strip()
        if s.startswith("```"):
            flush()
            j = i + 1
            code = []
            while j < len(lines) and not lines[j].strip().startswith("```"):
                code.append(lines[j])
                j += 1
            blocks.append(("code", "\n".join(code)))
            i = j + 1
            continue
        if s.startswith("|") and s.endswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                row = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in row):
                    rows.append(row)
                i += 1
            blocks.append(("table", rows))
            continue
        if s.startswith("!["):
            flush()
            m = re.match(r"!\[(.*?)\]\((.*?)\)", s)
            blocks.append(("img", (m.group(1), m.group(2))))
        elif s.startswith("# ") and title is None:
            title = s[2:].strip()
        elif s.startswith("### "):
            flush(); blocks.append(("h3", s[4:].strip()))
        elif s.startswith("## "):
            flush(); blocks.append(("h", s[3:].strip()))
        elif s.startswith("- "):
            flush(); blocks.append(("b", s[2:].strip()))
        elif re.match(r"^\d+\.\s", s):
            flush(); blocks.append(("n", s))
        elif raw[:2] == "  " and blocks and blocks[-1][0] == "b" and not buf:
            blocks[-1] = ("b", blocks[-1][1] + " " + s)
        elif s.startswith("> "):
            flush(); blocks.append(("q", s[2:].strip()))
        elif not s:
            flush()
        else:
            buf.append(s)
        i += 1
    flush()
    return title, blocks


def build():
    with open(NOTE, encoding="utf-8") as f:
        title, blocks = parse(f.read())

    ss = getSampleStyleSheet()
    body = ParagraphStyle("body", parent=ss["BodyText"], fontName="Helvetica",
                          fontSize=9.6, leading=13.2, spaceAfter=5, alignment=4)
    h2 = ParagraphStyle("h2", parent=body, fontName="Helvetica-Bold", fontSize=12.2,
                        leading=15, spaceBefore=12, spaceAfter=5, alignment=0)
    h3 = ParagraphStyle("h3", parent=body, fontName="Helvetica-Bold", fontSize=10.3,
                        leading=13, spaceBefore=8, spaceAfter=3, alignment=0)
    bullet = ParagraphStyle("b", parent=body, leftIndent=10, bulletIndent=0, spaceAfter=3)
    quote = ParagraphStyle("q", parent=body, leftIndent=12, fontSize=9.2,
                           textColor=colors.HexColor("#333333"), spaceAfter=5)
    code = ParagraphStyle("code", parent=body, fontName="Courier", fontSize=8.0,
                          leading=10.5, leftIndent=6, spaceAfter=6,
                          textColor=colors.HexColor("#1a1a1a"))
    cap = ParagraphStyle("cap", parent=body, fontSize=8.2, leading=10.5, alignment=1,
                         textColor=colors.HexColor("#444444"), spaceBefore=2, spaceAfter=10)
    hdr = ParagraphStyle("hdr", parent=body, fontSize=8.4, leading=11,
                         textColor=colors.HexColor("#666666"), alignment=0)
    ttl = ParagraphStyle("ttl", parent=body, fontName="Helvetica-Bold", fontSize=16,
                         leading=19, spaceAfter=2, alignment=0)
    cell = ParagraphStyle("cell", parent=body, fontSize=8.1, leading=10.4,
                          alignment=0, spaceAfter=0)
    cellh = ParagraphStyle("cellh", parent=cell, fontName="Helvetica-Bold")

    story = [Paragraph(inline(title or "Black Hole Research"), ttl),
             Paragraph(f"Research survey &bull; general relativity &bull; thermodynamics &bull; "
                       f"information paradox &bull; revised {REVISED}", hdr),
             Spacer(1, 7)]

    badges = Table([["Established", "Penrose singularity theorem; four laws; Kerr uniqueness"],
                    ["Formula", "Bekenstein-Hawking S = A/4; Hawking T = 1/(8πM)"],
                    ["Open", "cosmic censorship; information paradox in 4D; singularity resolution"]],
                   colWidths=[26 * mm, 132 * mm])
    badges.setStyle(TableStyle([
        ("FONT", (0, 0), (-1, -1), "Helvetica", 8.4),
        ("FONT", (0, 0), (0, -1), "Helvetica-Bold", 8.4),
        ("TEXTCOLOR", (0, 0), (0, -1), colors.HexColor("#8a2b1f")),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#d8cbb3")),
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#fdf8ef")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
    ]))
    story += [badges, Spacer(1, 9)]

    for kind, val in blocks:
        if kind == "h":
            story.append(Paragraph(inline(val), h2))
        elif kind == "h3":
            story.append(Paragraph(inline(val), h3))
        elif kind == "b":
            story.append(Paragraph(inline(val), bullet, bulletText="\u2022"))
        elif kind == "n":
            num, _, rest = val.partition(". ")
            story.append(Paragraph(inline(rest), bullet, bulletText=num + "."))
        elif kind == "q":
            story.append(Paragraph(inline(val), quote))
        elif kind == "code":
            story.append(Paragraph(safe(val).replace("&", "&amp;").replace("<", "&lt;")
                         .replace(">", "&gt;").replace("\n", "<br/>")
                         .replace(" ", "&nbsp;"), code))
        elif kind == "img":
            alt, path = val
            p = path if os.path.isabs(path) else os.path.join(HERE, path)
            if os.path.exists(p):
                from PIL import Image as PILImage
                with PILImage.open(p) as im:
                    w, h = im.size
                width = 170 * mm
                height = width * h / w
                story.append(KeepTogether([Image(p, width=width, height=height),
                                           Paragraph(alt, cap)]))
        elif kind == "table":
            rows = val
            data = [[Paragraph(inline(c), cellh if i == 0 else cell) for c in r]
                    for i, r in enumerate(rows)]
            ncol = max(len(r) for r in rows)
            colw = (170 * mm) / ncol
            t = Table(data, colWidths=[colw] * ncol, repeatRows=1)
            t.setStyle(TableStyle([
                ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#cfc3ad")),
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#f2e9d8")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
                ("TOPPADDING", (0, 0), (-1, -1), 2.2),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
            ]))
            story.append(t)
            story.append(Spacer(1, 6))
        else:
            story.append(Paragraph(inline(val), body))

    def footer(canv, doc):
        canv.saveState()
        canv.setFont("Helvetica", 7.5)
        canv.setFillColor(colors.HexColor("#888888"))
        canv.drawString(20 * mm, 12 * mm,
                        "Black hole research - established results, open problems, boundaries, "
                        + REVISED)
        canv.drawRightString(190 * mm, 12 * mm, f"page {doc.page}")
        canv.restoreState()

    doc = SimpleDocTemplate(PDF, pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm,
                            topMargin=18 * mm, bottomMargin=18 * mm,
                            title="Black Hole Research", author="Brotherhood Labs")
    doc.build(story, onFirstPage=footer, onLaterPages=footer)

    man = {"source": os.path.basename(NOTE), "source_sha256": sha(NOTE), "pdf": os.path.basename(PDF),
           "pdf_sha256": sha(PDF), "figures": ["fig1_thermo.png", "fig2_page.png", "fig3_page_formula.png", "fig4_evaporation.png"],
           "built": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "builder": "build_bh_pdf.py (reportlab platypus)"}
    json.dump(man, open(MANIFEST, "w"), indent=1)
    print(f"wrote {PDF}: {os.path.getsize(PDF)} bytes")


def check():
    man = json.load(open(MANIFEST))
    if sha(NOTE) != man["source_sha256"]:
        print("STALE  note changed since build"); return 1
    if sha(PDF) != man["pdf_sha256"]:
        print("STALE  PDF bytes differ from the manifest"); return 1
    print(f"FRESH  note and PDF match the manifest (built {man['built']})")
    return 0


if __name__ == "__main__":
    sys.exit(check() if "--check" in sys.argv else (build() or 0))
