# -*- coding: utf-8 -*-
"""KT onlayn darslari uchun oddiy PPTX slaydlar yasash vositalari (python-pptx).

Uslub: oq fon, Calibri, bitta asosiy rang, oddiy chiziqli sxemalar.
PDF: PowerPoint orqali (export_pdf), tekshirish uchun PNG: render_png.
"""
import re
import subprocess
from pathlib import Path

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

NAVY = "1F3864"
BLUE = "2E75B6"
LIGHT = "DDEBF7"
PALE = "F2F6FB"
GRAY = "7F7F7F"
LGRAY = "BFBFBF"
DARK = "222222"
CODEBG = "F4F4F4"
GREEN = "2E7D32"
ORANGE = "C55A11"
RED = "C00000"
YELLOW = "FFF2CC"
WHITE = "FFFFFF"
FONT = "Calibri"
MONO = "Consolas"

W, H = 13.333, 7.5


def rgb(h):
    return RGBColor.from_string(h)


class Deck:
    def __init__(self, footer):
        self.prs = Presentation()
        self.prs.slide_width = Inches(W)
        self.prs.slide_height = Inches(H)
        self.footer = footer
        self.n = 0

    # ---------- asosiy ----------
    def slide(self, title=None, notes=None):
        s = self.prs.slides.add_slide(self.prs.slide_layouts[6])
        self.n += 1
        if title:
            text(s, 0.6, 0.35, 12.1, 0.8, [title], size=30, bold=True, color=NAVY, anchor="bottom")
            line(s, 0.6, 1.22, 12.73, 1.22, color=BLUE, width=1.5)
        text(s, 0.6, 6.98, 9, 0.35, [self.footer], size=11, color=GRAY)
        text(s, 11.7, 6.98, 1.03, 0.35, [str(self.n)], size=11, color=GRAY, align="right")
        if notes:
            s.notes_slide.notes_text_frame.text = notes
        return s

    def save(self, path):
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        self.prs.save(str(path))
        return path


# ---------- matn ----------
_TOKEN = re.compile(r"(\*\*.+?\*\*|`.+?`)")


def _runs(p, s, size, color, bold, font):
    for part in _TOKEN.split(s):
        if not part:
            continue
        r = p.add_run()
        if part.startswith("**") and part.endswith("**"):
            r.text = part[2:-2]
            r.font.bold = True
            r.font.name = font
        elif part.startswith("`") and part.endswith("`"):
            r.text = part[1:-1]
            r.font.name = MONO
            r.font.bold = bold
        else:
            r.text = part
            r.font.bold = bold
            r.font.name = font
        r.font.size = Pt(size)
        r.font.color.rgb = rgb(color)


def _bullet(p, kind, level=0, size=20):
    pPr = p._p.get_or_add_pPr()
    ind = int(Inches(0.32 + 0.3 * level))
    pPr.set("marL", str(ind))
    pPr.set("indent", str(-int(Inches(0.32))))
    for tag in ("a:buNone", "a:buChar", "a:buAutoNum", "a:buFont"):
        for el in pPr.findall(qn(tag)):
            pPr.remove(el)
    if kind == "none":
        etree.SubElement(pPr, qn("a:buNone"))
    else:
        el = etree.SubElement(pPr, qn("a:buFont"))
        el.set("typeface", "Arial")
        el = etree.SubElement(pPr, qn("a:buChar"))
        el.set("char", "•" if level == 0 else "–")


def text(s, x, y, w, h, paras, size=20, bold=False, color=DARK, font=FONT,
         align="left", anchor="top", bullets=None, space=6, line_sp=1.05, wrap=True,
         margin=0.05):
    """paras: satrlar ro'yxati. Satr boshida '- ' bo'lsa — belgili, '# ' — raqamli,
    '  - ' — ikkinchi daraja. bullets='bul'|'num' — hamma satrga."""
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = wrap
    m = Inches(margin)
    tf.margin_left = tf.margin_right = m
    tf.margin_top = tf.margin_bottom = Inches(0.03)
    tf.vertical_anchor = {"top": MSO_ANCHOR.TOP, "middle": MSO_ANCHOR.MIDDLE,
                          "bottom": MSO_ANCHOR.BOTTOM}[anchor]
    first = True
    num = 0
    for item in paras:
        if isinstance(item, tuple):
            s_, opt = item
        else:
            s_, opt = item, {}
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        kind, level = bullets, 0
        if s_.startswith("  - "):
            kind, level, s_ = "bul", 1, s_[4:]
        elif s_.startswith("- "):
            kind, s_ = "bul", s_[2:]
        elif s_.startswith("# "):
            kind, s_ = "num", s_[2:]
        p.alignment = {"left": PP_ALIGN.LEFT, "center": PP_ALIGN.CENTER,
                       "right": PP_ALIGN.RIGHT}[opt.get("align", align)]
        p.space_after = Pt(opt.get("space", space))
        p.line_spacing = line_sp
        sz = opt.get("size", size if level == 0 else size - 2)
        if kind == "num":
            num += 1
            _bullet(p, "none", level, size)
            _runs(p, f"{num}.\t", sz, opt.get("color", color), False, font)
        elif kind:
            _bullet(p, kind, level, size)
        _runs(p, s_, sz, opt.get("color", color), opt.get("bold", bold), opt.get("font", font))
    return tb


def box(s, x, y, w, h, paras=None, fill=PALE, border=LGRAY, size=16, bold=False,
        color=DARK, align="center", anchor="middle", shape="rect", bw=1.0, font=FONT,
        dash=False, margin=0.08, space=2):
    shp = {"rect": MSO_SHAPE.RECTANGLE, "round": MSO_SHAPE.ROUNDED_RECTANGLE,
           "oval": MSO_SHAPE.OVAL}[shape]
    b = s.shapes.add_shape(shp, Inches(x), Inches(y), Inches(w), Inches(h))
    if shape == "round":
        b.adjustments[0] = 0.12
    if fill:
        b.fill.solid()
        b.fill.fore_color.rgb = rgb(fill)
    else:
        b.fill.background()
    if border:
        b.line.color.rgb = rgb(border)
        b.line.width = Pt(bw)
        if dash:
            b.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    else:
        b.line.fill.background()
    b.shadow.inherit = False
    tf = b.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(margin)
    tf.margin_top = tf.margin_bottom = Inches(0.03)
    tf.vertical_anchor = {"top": MSO_ANCHOR.TOP, "middle": MSO_ANCHOR.MIDDLE,
                          "bottom": MSO_ANCHOR.BOTTOM}[anchor]
    if paras:
        first = True
        for item in paras:
            s_, opt = (item if isinstance(item, tuple) else (item, {}))
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.alignment = {"left": PP_ALIGN.LEFT, "center": PP_ALIGN.CENTER,
                           "right": PP_ALIGN.RIGHT}[opt.get("align", align)]
            p.space_after = Pt(opt.get("space", space))
            kind = None
            if s_.startswith("- "):
                kind, s_ = "bul", s_[2:]
            if kind:
                _bullet(p, kind, 0, size)
            _runs(p, s_, opt.get("size", size), opt.get("color", color),
                  opt.get("bold", bold), opt.get("font", font))
    return b


def line(s, x1, y1, x2, y2, color=DARK, width=1.75, dash=False, end_arrow=False,
         start_arrow=False):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1),
                               Inches(x2), Inches(y2))
    c.line.color.rgb = rgb(color)
    c.line.width = Pt(width)
    if dash:
        c.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    ln = c.line._get_or_add_ln()
    if start_arrow:
        e = etree.SubElement(ln, qn("a:headEnd"))
        e.set("type", "triangle"); e.set("w", "med"); e.set("len", "med")
    if end_arrow:
        e = etree.SubElement(ln, qn("a:tailEnd"))
        e.set("type", "triangle"); e.set("w", "med"); e.set("len", "med")
    return c


def code(s, x, y, w, h, lines, size=14, fill=CODEBG):
    b = box(s, x, y, w, h, None, fill=fill, border=LGRAY, shape="rect")
    tf = b.text_frame
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = tf.margin_right = Inches(0.15)
    tf.margin_top = Inches(0.1)
    first = True
    for ln_ in lines:
        if isinstance(ln_, tuple):
            t, col = ln_
        else:
            t, col = ln_, DARK
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = PP_ALIGN.LEFT
        p.space_after = Pt(0)
        p.line_spacing = 1.0
        r = p.add_run()
        r.text = t if t else " "
        r.font.name = MONO
        r.font.size = Pt(size)
        r.font.color.rgb = rgb(col)
    return b


# ---------- jadval ----------
NO_STYLE_GRID = "{5940675A-B579-460E-94D1-54222C63F5DA}"


def _cell(cell, fill, border=LGRAY):
    tcPr = cell._tc.get_or_add_tcPr()
    for ch in list(tcPr):
        tcPr.remove(ch)
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        ln = etree.SubElement(tcPr, qn(tag))
        ln.set("w", str(int(Pt(0.75)))); ln.set("cap", "flat"); ln.set("cmpd", "sng"); ln.set("algn", "ctr")
        sf = etree.SubElement(ln, qn("a:solidFill"))
        etree.SubElement(sf, qn("a:srgbClr")).set("val", border)
        etree.SubElement(ln, qn("a:prstDash")).set("val", "solid")
    sf = etree.SubElement(tcPr, qn("a:solidFill"))
    etree.SubElement(sf, qn("a:srgbClr")).set("val", fill)
    tcPr.set("anchor", "ctr")
    tcPr.set("marL", str(int(Inches(0.1)))); tcPr.set("marR", str(int(Inches(0.1))))
    tcPr.set("marT", str(int(Inches(0.04)))); tcPr.set("marB", str(int(Inches(0.04))))


def table(s, x, y, w, rows, widths, size=16, header=True, row_h=0.45, head_fill=LIGHT,
          bold_first_col=False, zebra=True, aligns=None):
    nr, nc = len(rows), len(rows[0])
    gf = s.shapes.add_table(nr, nc, Inches(x), Inches(y), Inches(w), Inches(row_h * nr))
    tbl = gf.table
    tblPr = tbl._tbl.tblPr
    sid = tblPr.find(qn("a:tableStyleId"))
    if sid is None:
        sid = etree.SubElement(tblPr, qn("a:tableStyleId"))
    sid.text = NO_STYLE_GRID
    tbl.first_row = header
    tbl.horz_banding = False
    tot = sum(widths)
    for i, cw in enumerate(widths):
        tbl.columns[i].width = Inches(w * cw / tot)
    for r in range(nr):
        tbl.rows[r].height = Inches(row_h)
        for c in range(nc):
            cell = tbl.cell(r, c)
            val = rows[r][c]
            is_head = header and r == 0
            fill = head_fill if is_head else (PALE if (zebra and r % 2 == 0) else WHITE)
            _cell(cell, fill)
            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            if aligns:
                p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[aligns[c]]
            parts = val.split("\n")
            for k, part in enumerate(parts):
                pp = p if k == 0 else tf.add_paragraph()
                if aligns:
                    pp.alignment = p.alignment
                _runs(pp, part, size if k == 0 else size - 2, NAVY if is_head else DARK,
                      is_head or (bold_first_col and c == 0), FONT)
    return gf


# ---------- tarmoq sxemasi elementlari ----------
def pc(s, cx, cy, label, sub=None, w=1.3, h=0.62, size=14, fill=LIGHT, border=BLUE,
       sub_size=13, sub_color=DARK):
    b = box(s, cx - w / 2, cy - h / 2, w, h, [label], fill=fill, border=border, size=size,
            bold=True, color=NAVY, shape="round", bw=1.25)
    if sub:
        text(s, cx - 1.0, cy + h / 2 + 0.02, 2.0, 0.5, sub if isinstance(sub, list) else [sub],
             size=sub_size, color=sub_color, align="center", space=0)
    return b


def dev(s, cx, cy, label, w=2.3, h=0.62, size=15, fill=NAVY, color=WHITE, sub=None):
    b = box(s, cx - w / 2, cy - h / 2, w, h, [label], fill=fill, border=fill, size=size,
            bold=True, color=color, shape="rect")
    if sub:
        text(s, cx - 1.3, cy + h / 2 + 0.02, 2.6, 0.4, [sub], size=12, color=GRAY, align="center")
    return b


# ---------- tayyor slayd turlari ----------
def poll(deck, label, question, options, hint=None, notes=None):
    s = deck.slide(label, notes=notes)
    text(s, 0.8, 1.55, 11.8, 1.3, [question], size=28, bold=True, color=DARK, anchor="top")
    y = 2.95
    for o in options:
        letter, rest = o.split(")", 1)
        text(s, 1.2, y, 11.0, 0.6, [f"**{letter})**{rest}"], size=26, anchor="middle")
        y += 0.8
    if hint:
        text(s, 0.8, 6.45, 11.8, 0.4, [hint], size=14, color=GRAY)
    return s


def export_pdf(pptx_path, pdf_path):
    """PowerPoint orqali PDF. PowerShell COM."""
    ps = (
        "$ErrorActionPreference='Stop';"
        "$app = New-Object -ComObject PowerPoint.Application;"
        f"$p = $app.Presentations.Open('{Path(pptx_path).resolve()}', -1, 0, 0);"
        f"$p.SaveAs('{Path(pdf_path).resolve()}', 32);"
        "$p.Close();"
        "if ($app.Presentations.Count -eq 0) { $app.Quit() }"
    )
    r = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr)
    return pdf_path


def render_png(pdf_path, out_dir, dpi=50, sheet=True, cols=3):
    """PDF sahifalarini PNG'ga; sheet=True bo'lsa 3 ustunli kontakt varaqlar."""
    import fitz
    from PIL import Image
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    d = fitz.open(str(pdf_path))
    imgs = []
    for i, pg in enumerate(d, 1):
        pix = pg.get_pixmap(dpi=dpi)
        f = out_dir / f"p{i:02d}.png"
        pix.save(str(f))
        imgs.append(f)
    sheets = []
    if sheet:
        ims = [Image.open(f) for f in imgs]
        tw, th = ims[0].size
        per = cols * 3
        for k in range(0, len(ims), per):
            chunk = ims[k:k + per]
            rows = (len(chunk) + cols - 1) // cols
            sh = Image.new("RGB", (cols * tw + (cols + 1) * 8, rows * th + (rows + 1) * 8), "#888888")
            for j, im in enumerate(chunk):
                sh.paste(im, (8 + (j % cols) * (tw + 8), 8 + (j // cols) * (th + 8)))
            f = out_dir / f"sheet{k // per + 1}.png"
            sh.save(str(f))
            sheets.append(f)
    return imgs, sheets
