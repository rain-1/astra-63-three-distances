"""Compile note.txt using ReportLab and standard DejaVu fonts."""

from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph

for name, path in [
    ("R", "Serif"),
    ("B", "Serif-Bold"),
    ("S", "Sans"),
    ("D", "Sans-Bold"),
    ("M", "SansMono"),
]:
    pdfmetrics.registerFont(
        TTFont(name, "/usr/share/fonts/truetype/dejavu/DejaVu" + path + ".ttf")
    )
navy, green, muted, rule, bg = map(
    HexColor, ["#13273A", "#006957", "#506275", "#C6D4DB", "#EAF5F1"]
)
out = Path("output/pdf")
out.mkdir(parents=True, exist_ok=True)
c = canvas.Canvas(str(out / "hidden-symmetry.pdf"), pagesize=(595, 842), invariant=1)
c.setTitle("Hidden symmetry in optimal codes over GF(8)")
c.setAuthor("Research draft")
x, w = 47, 501


def text(s, y, f="R", size=10, co=navy, left=x):
    c.setFillColor(co)
    c.setFont(f, size)
    c.drawString(left, y, s)


def line(y):
    c.setStrokeColor(rule)
    c.line(x, y, x + w, y)


def para(s, y, f="R", size=10.55, lead=15.9, col=navy):
    p = Paragraph(
        escape(s),
        ParagraphStyle("body", fontName=f, fontSize=size, leading=lead, textColor=col),
    )
    h = p.wrap(w, 800)[1]
    p.drawOn(c, x, y - h)
    return y - h - 8


def rect(y, h, co):
    c.setFillColor(co)
    c.rect(x, y - h, w, h, fill=1, stroke=0)


def graphs(y):
    import json
    from math import cos, pi, sin

    data = json.loads(
        next(
            l for l in Path("metric.log").read_text().splitlines() if l.startswith("{")
        )
    )
    left = {
        33: (62, 149),
        14: (177, 149),
        24: (177, 34),
        35: (62, 34),
        26: (91, 120),
        32: (148, 120),
        30: (148, 63),
        16: (91, 63),
        2: (31, 170),
        9: (208, 13),
        13: (128, 101),
        6: (111, 82),
        20: (210, 170),
        39: (31, 13),
    }
    right = {33: (121, 92), 8: (223, 170)}
    for i, v in enumerate([1, 32, 34, 2, 17, 4, 38, 19, 22, 28, 12, 24]):
        angle = pi * (0.38 - i / 6)
        right[v] = (121 + 95 * cos(angle), 92 + 78 * sin(angle))
    accent = HexColor("#B7461F")
    paper = HexColor("#F2F7F8")
    for j, (idx, pos) in enumerate([(1, left), (14, right)]):
        ox = x + 256 * j
        c.saveState()
        c.translate(ox, y - 227)
        c.setFillColor(paper)
        c.roundRect(0, 0, 245, 227, 7, stroke=0, fill=1)
        text("DELETE COLUMN " + str(idx), 208, "D", 9, green, 12)
        adj = {int(k): v for k, v in data[str(idx)].items()}
        assert set(pos) == set(adj)
        highest = max(map(len, adj.values()))
        text("Maximum " + str(highest), 208, "D", 9, accent, 171)
        c.translate(0, 7)
        for focus in [False, True]:
            for u, vs in adj.items():
                for v in vs:
                    if v <= u or (33 in (u, v)) != focus:
                        continue
                    c.setStrokeColor(accent if focus else HexColor("#849FAC"))
                    c.setLineWidth(1.45 if focus else 1.05)
                    c.line(*pos[u], *pos[v])
        for u, (ax, ay) in pos.items():
            tone = accent if u == 33 else navy if adj[u] else muted
            c.setFillColor(tone)
            c.setStrokeColor(paper)
            c.setLineWidth(1)
            c.circle(ax, ay, 9, stroke=1, fill=1)
            c.setFont("D", 8)
            c.setFillColor(HexColor("#ffffff"))
            c.drawCentredString(ax, ay - 2.8, str(u))
        c.restoreState()
    return y - 237


pages = Path("note.txt").read_text().strip().split("\n===\n")
for i, page in enumerate(pages, 1):
    title, *body = page.splitlines()
    text("FINITE GEOMETRY     /     LINEAR CODES", 799, "D", 8.5, green)
    text("RESEARCH DRAFT     •     16 DEC 2026", 799, "S", 8.5, muted, 384)
    line(786)
    y = 755
    for part in title.split("|"):
        if pdfmetrics.stringWidth(part, "B", 21 if i > 1 else 23) > w:
            print("wide title", part)
        text(part, y, "B", 21 if i > 1 else 23)
        y -= 30
    y += 7
    for s in body:
        if not s:
            continue
        if s.startswith("#"):
            y -= 15
            text(s[1:], y, "D", 11.4, green)
            y -= 9
        elif s == "%":
            y = graphs(y)
        elif s.startswith("="):
            if pdfmetrics.stringWidth(s[1:], "D", 10.4) > w - 24:
                print("wide formula", s)
            rect(y, 27, bg)
            text(s[1:], y - 18, "D", 10.4, green, x + 12)
            y -= 36
        elif s.startswith("|"):
            head, cols = s[1], s[2:].split("|")
            widths = [int(t.split("~")[0]) for t in cols]
            assert sum(widths) == 501
            if head == "H":
                rect(y, 22, navy)
            off = x + 9
            for t, width in zip(cols, widths):
                v = t.split("~")[1]
                font = "D" if head == "H" else "S"
                if pdfmetrics.stringWidth(v, font, 9.6) > width - 12:
                    print("long cell", v)
                text(
                    v,
                    y - 15,
                    font,
                    9.6,
                    HexColor("#ffffff") if head == "H" else navy,
                    off,
                )
                off += width
            y -= 22
            if head != "H":
                line(y)
        elif s == "-":
            y -= 9
        elif s.startswith("@"):
            desc, url = s[1:].split("|")
            text(desc, y - 12, "S", 9.6, green)
            c.linkURL(url, (x, y - 16, x + w, y), relative=0)
            y -= 20
        elif s.startswith(">"):
            y = para(s[1:], y, "S", 9.5, 14.3, muted)
        elif s.startswith("!"):
            text(s[1:], y - 11, "M", 9, navy)
            y -= 14
        else:
            y = para(s, y)
    print("page", i, "bottom", y)
    line(51)
    text("Hidden symmetry in optimal codes over GF(8)", 32, "S", 9, muted)
    text(f"{i:02}    /    {len(pages):02}", 32, "D", 9, green, 503)
    c.showPage()
c.save()
