# -*- coding: utf-8 -*-
"""MB 1- va 2-dars o'quv qo'llanmalari (talabalar uchun).

Ishga tushirish:  python make_qollanma.py
Natija:           1-dars_qollanma.html/.pdf, 2-dars_qollanma.html/.pdf (shu papkada)
PDF Microsoft Edge (headless) bilan chiqariladi, sahifa raqamlari PyMuPDF bilan qo'yiladi.
"""
import pathlib
import re
import subprocess

import pymupdf

HERE = pathlib.Path(__file__).resolve().parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
ACC, INK, MUTED, SOFT = "#0f766e", "#1d2433", "#5b6478", "#e6f4f1"


# ====================================================================
# SVG yordamchilari
# ====================================================================
def T(x, y, s, size=16, anchor="start", weight="normal", fill=INK, italic=False, deco=None):
    extra = (' font-style="italic"' if italic else "") + (f' text-decoration="{deco}"' if deco else "")
    return (f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{weight}" fill="{fill}"{extra}>{s}</text>')


def R(x, y, w, h, fill=SOFT, stroke=ACC, rx=10, sw=2, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}"{d}/>')


def L(x1, y1, x2, y2, arrow=None, sw=2.2, color=INK, dash=None):
    m = ""
    if arrow in ("end", "both"):
        m += ' marker-end="url(#ar)"'
    if arrow in ("start", "both"):
        m += ' marker-start="url(#ar)"'
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}"{d}{m}/>'


def B(x, y, w, h, lines, fill=SOFT, stroke=ACC, size=17, rx=10):
    """To'rtburchak + markazlangan matn; 1-qator qalin, qolganlari kulrang."""
    n, lh = len(lines), size * 1.28
    y0 = y + h / 2 - (n - 1) * lh / 2 + size * 0.36
    out = [R(x, y, w, h, fill, stroke, rx)]
    for i, s in enumerate(lines):
        out.append(T(x + w / 2, y0 + i * lh, s, size if i == 0 else size - 2, "middle",
                     "700" if i == 0 else "normal", INK if i == 0 else MUTED))
    return "".join(out)


def CYL(x, y, w, h, lines, size=17):
    """Silindr (ma'lumotlar bazasi belgisi)."""
    ry = 12
    out = [f'<path d="M{x} {y+ry} V{y+h-ry} A{w/2} {ry} 0 0 0 {x+w} {y+h-ry} V{y+ry}" '
           f'fill="#eef1f6" stroke="#475569" stroke-width="2"/>',
           f'<ellipse cx="{x+w/2}" cy="{y+ry}" rx="{w/2}" ry="{ry}" fill="#f8fafc" stroke="#475569" stroke-width="2"/>']
    n, lh = len(lines), size * 1.28
    y0 = y + ry + (h - ry) / 2 - (n - 1) * lh / 2 + size * 0.36
    for i, s in enumerate(lines):
        out.append(T(x + w / 2, y0 + i * lh, s, size if i == 0 else size - 2, "middle",
                     "700" if i == 0 else "normal", INK if i == 0 else MUTED))
    return "".join(out)


def ER(x, y, w, title, rows, fs=16, rh=27, hh=34):
    """ER jadvali (crow's foot). rows: (kalit, nomi, turi). Qaytaradi: svg, balandlik, {nom: qator markazi y}."""
    h = hh + rh * len(rows)
    s = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="#fff" stroke="{ACC}" stroke-width="2.2"/>',
         f'<path d="M{x} {y+7} a7 7 0 0 1 7 -7 h{w-14} a7 7 0 0 1 7 7 v{hh-7} h{-w} z" fill="{ACC}"/>',
         T(x + w / 2, y + hh / 2 + 6, title, fs + 1, "middle", "700", "#fff")]
    ys = {}
    for i, (k, n, t) in enumerate(rows):
        ry = y + hh + i * rh
        if i % 2:
            s.append(f'<rect x="{x+1.2}" y="{ry}" width="{w-2.4}" height="{rh}" fill="#eef7f5"/>')
        cy = ry + rh / 2 + fs * 0.35
        if k:
            s.append(T(x + 8, cy, k, fs - 5, weight="700", fill="#b45309" if "PK" in k else "#2563eb"))
        s.append(T(x + 52, cy, n, fs, deco="underline" if "PK" in k else None))
        if t:
            s.append(T(x + w - 8, cy, t, fs - 3, "end", fill=MUTED))
        ys[n] = ry + rh / 2
    return "".join(s), h, ys


def END(x, y, d, kind, vertical=False):
    """Crow's foot uchi: (x, y) — jadval cheti, d — chiziq jadvaldan qaysi tomonga ketadi."""
    if vertical:
        P = lambda u, v: (x + v, y + d * u)  # noqa: E731
    else:
        P = lambda u, v: (x + d * u, y + v)  # noqa: E731

    def ln(u1, v1, u2, v2):
        a, b = P(u1, v1)
        c, e = P(u2, v2)
        return f'<line x1="{a}" y1="{b}" x2="{c}" y2="{e}" stroke="{INK}" stroke-width="2.2"/>'

    def bar(u):
        return ln(u, -10, u, 10)

    def circ(u):
        a, b = P(u, 0)
        return f'<circle cx="{a}" cy="{b}" r="6" fill="#fff" stroke="{INK}" stroke-width="2.2"/>'

    def foot():
        return ln(18, 0, 0, -11) + ln(18, 0, 0, 0) + ln(18, 0, 0, 11)

    return {"one": bar(10) + bar(17), "zone": bar(10) + circ(23),
            "many1": foot() + bar(26), "many0": foot() + circ(31)}[kind]


def HLINK(x1, y1, k1, x2, y2, k2, mid=None):
    d1 = 1 if x2 > x1 else -1
    mx = (x1 + x2) / 2 if mid is None else mid
    p = f'<path d="M{x1} {y1} H{mx} V{y2} H{x2}" fill="none" stroke="{INK}" stroke-width="2.2"/>'
    return p + END(x1, y1, d1, k1) + END(x2, y2, -d1, k2)


def VLINK(x, y1, k1, y2, k2):
    return L(x, y1, x, y2) + END(x, y1, 1, k1, True) + END(x, y2, -1, k2, True)


def MT(x, y, w, title, header, rows, cols, rh=26):
    """Kichik jadval-rasm: sarlavha, ustun nomlari, qatorlar."""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{rh}" fill="{ACC}"/>',
           T(x + w / 2, y + 18, title, 14, "middle", "700", "#fff"),
           f'<rect x="{x}" y="{y+rh}" width="{w}" height="{rh-4}" fill="#e2e8f0"/>']
    for c, s in zip(cols, header):
        out.append(T(x + c, y + rh + 16, s, 12, fill=MUTED, italic=True))
    for i, r in enumerate(rows):
        yy = y + 2 * rh - 4 + i * rh
        out.append(f'<rect x="{x}" y="{yy}" width="{w}" height="{rh}" fill="#fff" stroke="#cbd5e1" stroke-width="1"/>')
        for c, s in zip(cols, r):
            out.append(T(x + c, yy + 18, s, 13.5))
    return "".join(out)


def FIG(w, h, body, cap, maxw=None):
    st = f' style="max-width:{maxw}px"' if maxw else ""
    return (f'<figure><svg viewBox="0 0 {w} {h}"{st} font-family="Segoe UI, Arial, sans-serif">{body}</svg>'
            f'<figcaption>{cap}</figcaption></figure>')


DEFS = (f'<svg width="0" height="0" style="position:absolute"><defs>'
        f'<marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
        f'orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{INK}"/></marker></defs></svg>')


# ====================================================================
# Rasmlar
# ====================================================================
def fig_at():
    b = [R(8, 8, 984, 304, "#fbfdfd", "#94a3b8", 14, 1.6, "7 6"),
         T(30, 42, "Axborot tizimi", 21, weight="700", fill=ACC),
         L(340, 112, 410, 150), L(660, 112, 590, 150), L(340, 242, 410, 205), L(660, 242, 590, 205),
         B(40, 66, 300, 92, ["Texnik vositalar", "serverlar, kompyuterlar, tarmoq"]),
         B(660, 66, 300, 92, ["Dasturiy ta'minot", "MBBT, ilovalar, sayt"]),
         B(40, 196, 300, 92, ["Odamlar", "foydalanuvchilar, administratorlar"]),
         B(660, 196, 300, 92, ["Usullar va qoidalar", "yo'riqnomalar, huquqlar"]),
         CYL(405, 88, 190, 165, ["Ma'lumotlar", "bazasi (MB)"], 19)]
    return FIG(1000, 320, "".join(b), "1-rasm. Axborot tizimining tarkibi: markazda — ma'lumotlar bazasi")


def fig_jadval():
    x0, y0, hh, rh = 185, 62, 38, 36
    cols = [("talaba_id", 100), ("familiya", 150), ("ism", 130), ("tugilgan_sana", 160), ("ortacha_ball", 120)]
    data = [("1", "Karimov", "Aziz", "2005-03-14", "4.25"),
            ("2", "Aliyeva", "Nilufar", "2006-11-02", "4.80"),
            ("3", "Toshev", "Bobur", "2005-07-21", "3.90")]
    xs = [x0]
    for _, w in cols:
        xs.append(xs[-1] + w)
    W, H = xs[-1] - x0, hh + rh * len(data)
    ry2, ry3 = y0 + hh + rh, y0 + hh + 2 * rh
    b = [f'<rect x="{xs[1]}" y="{y0}" width="{cols[1][1]}" height="{H}" fill="#d9f2ec"/>',
         f'<rect x="{x0}" y="{ry2}" width="{W}" height="{rh}" fill="#ffedc7"/>',
         f'<rect x="{x0}" y="{y0}" width="{W}" height="{hh}" fill="{ACC}"/>']
    for i, (n, w) in enumerate(cols):
        b.append(T(xs[i] + w / 2, y0 + 25, n, 16, "middle", "600", "#fff"))
    for r, row in enumerate(data):
        yy = y0 + hh + r * rh
        for i, v in enumerate(row):
            b.append(T(xs[i] + cols[i][1] / 2, yy + 24, v, 16, "middle"))
        b.append(L(x0, yy + rh, x0 + W, yy + rh, sw=1, color="#cbd5e1"))
    b += [f'<rect x="{x0}" y="{y0}" width="{W}" height="{H}" fill="none" stroke="{ACC}" stroke-width="2"/>',
          f'<rect x="{xs[1]}" y="{y0}" width="{cols[1][1]}" height="{H}" fill="none" stroke="{ACC}" '
          f'stroke-width="3" stroke-dasharray="7 5"/>',
          f'<rect x="{x0}" y="{ry2}" width="{W}" height="{rh}" fill="none" stroke="#d97706" stroke-width="3"/>',
          f'<rect x="{xs[4]+5}" y="{ry3+4}" width="{cols[4][1]-10}" height="{rh-8}" rx="6" fill="none" '
          f'stroke="#2563eb" stroke-width="2.5"/>']
    cx = xs[1] + cols[1][1] / 2
    b += [T(cx, 30, "Maydon (ustun)", 18, "middle", "700", ACC), L(cx, 36, cx, y0 - 3, "end", color=ACC),
          T(8, ry2 + rh / 2 + 6, "Yozuv (qator)", 18, weight="700", fill="#b45309"),
          L(140, ry2 + rh / 2, x0 - 4, ry2 + rh / 2, "end", color="#b45309"),
          T(930, ry3 + rh / 2 - 2, "Qiymat", 18, "middle", "700", "#2563eb"),
          T(930, ry3 + rh / 2 + 18, "(katak)", 15, "middle", fill="#2563eb"),
          L(896, ry3 + rh / 2 - 6, xs[5] + 4, ry3 + rh / 2 - 6, "end", color="#2563eb"),
          f'<path d="M{x0} {y0+H+10} v10 H{x0+W} v-10" fill="none" stroke="{ACC}" stroke-width="2"/>',
          T(x0 + W / 2, y0 + H + 48, "Jadval «talaba» — bir xil tuzilmali yozuvlar to'plami", 18, "middle", "700", ACC)]
    return FIG(1000, 270, "".join(b), "2-rasm. Jadval, yozuv (qator), maydon (ustun) va qiymat")


def fig_mbbt():
    ys = [18, 96, 174]
    labels = [["pgAdmin", "administrator, o'qituvchi"], ["LMS sayti", "talabalar brauzerda"], ["Mobil ilova", "telefonda"]]
    b = [L(250, y + 29, 372, 125, "end") for y in ys]
    b.append(T(311, 116, "SQL", 15, "middle", "700", ACC))
    b += [B(10, y, 240, 58, lab) for y, lab in zip(ys, labels)]
    b += [R(380, 30, 310, 190, "#fdf3e7", "#b45309", 12),
          T(535, 64, "MBBT (PostgreSQL)", 20, "middle", "700")]
    for i, s in enumerate(["so'rovni tekshiradi va bajaradi", "ruxsatlarni tekshiradi",
                           "tranzaksiya va jurnal yuritadi", "xotira va diskni boshqaradi"]):
        b.append(T(400, 102 + i * 30, "• " + s, 16))
    b += [L(692, 125, 798, 125, "both"),
          T(745, 112, "o'qish", 15, "middle", fill=MUTED), T(745, 150, "yozish", 15, "middle", fill=MUTED),
          CYL(805, 52, 185, 150, ["MB", "diskdagi fayllar"], 20)]
    return FIG(1000, 240, "".join(b), "3-rasm. Foydalanuvchilar va dasturlar ma'lumotga faqat MBBT orqali murojaat qiladi")


def fig_models():
    b = []
    for x, title in [(0, "Ierarxik"), (340, "Tarmoq"), (680, "Relyatsion")]:
        b += [R(x + 4, 4, 312, 272, "#fbfdfd", "#cbd5e1", 10, 1.4), T(x + 160, 32, title, 19, "middle", "700", ACC)]
    tree = {"Universitet": (160, 70), "Fakultet A": (96, 134), "Fakultet B": (232, 134),
            "Guruh 1": (52, 198), "Guruh 2": (140, 198), "Guruh 3": (232, 198)}
    for a, c in [("Universitet", "Fakultet A"), ("Universitet", "Fakultet B"), ("Fakultet A", "Guruh 1"),
                 ("Fakultet A", "Guruh 2"), ("Fakultet B", "Guruh 3")]:
        (x1, y1), (x2, y2) = tree[a], tree[c]
        b.append(L(x1, y1 + 16, x2, y2 - 16, sw=1.8))
    for k, (cx, cy) in tree.items():
        w = 104 if k == "Universitet" else 84
        b.append(B(cx - w / 2, cy - 16, w, 32, [k], size=14, rx=6))
    b.append(T(160, 254, "har tugunning bitta «otasi» bor", 14, "middle", fill=MUTED))
    nodes = {"Talaba 1": (420, 96), "Talaba 2": (420, 196), "Fan 1": (580, 96), "Fan 2": (580, 196)}
    for a in ("Talaba 1", "Talaba 2"):
        for c in ("Fan 1", "Fan 2"):
            (x1, y1), (x2, y2) = nodes[a], nodes[c]
            b.append(L(x1 + 50, y1, x2 - 50, y2, sw=1.8))
    for k, (cx, cy) in nodes.items():
        b.append(B(cx - 50, cy - 16, 100, 32, [k], size=14, rx=6))
    b.append(T(500, 254, "tugun bir necha «ota»ga bog'lanadi", 14, "middle", fill=MUTED))
    b.append(MT(690, 56, 118, "guruh", ["id", "nomi"], [("7", "D7-24"), ("9", "K3-24")], [10, 42]))
    b.append(MT(832, 56, 160, "talaba", ["id", "familiya", "guruh_id"],
                [("1", "Karimov", "7"), ("2", "Aliyeva", "7"), ("3", "Toshev", "9")], [8, 30, 112]))
    b.append(L(832, 122, 810, 122, "end", color=ACC))
    b.append(T(840, 220, "talaba.guruh_id = guruh.id", 13, "middle", fill=ACC, italic=True))
    b.append(T(840, 254, "bog'lanish — kalit qiymatlari orqali", 14, "middle", fill=MUTED))
    return FIG(1000, 280, "".join(b), "4-rasm. Ma'lumotlarning ierarxik, tarmoq va relyatsion modellari")


def fig_ansi():
    b = [T(10, 56, "Tashqi sath", 19, weight="700", fill=ACC), T(10, 77, "ko'rinishlar", 15, fill=MUTED),
         T(10, 128, "↕ mantiqiy mustaqillik", 15, fill="#b45309", italic=True),
         T(10, 182, "Konseptual sath", 19, weight="700", fill=ACC), T(10, 203, "bitta umumiy sxema", 15, fill=MUTED),
         T(10, 236, "↕ fizik mustaqillik", 15, fill="#b45309", italic=True),
         T(10, 272, "Ichki sath", 19, weight="700", fill=ACC), T(10, 293, "saqlash usuli", 15, fill=MUTED),
         L(315, 96, 400, 148, "both"), L(580, 96, 580, 148, "both"), L(845, 96, 760, 148, "both"),
         L(580, 216, 580, 244, "both"), L(580, 302, 580, 314, "end"),
         B(205, 22, 220, 74, ["Talaba", "o'z baholari"]),
         B(470, 22, 220, 74, ["Dekanat", "guruh ro'yxatlari"]),
         B(735, 22, 220, 74, ["Buxgalteriya", "kontraktlar"]),
         B(260, 150, 640, 66, ["Konseptual sxema", "barcha jadvallar, aloqalar va cheklovlar"], "#fdf3e7", "#b45309"),
         B(260, 246, 640, 56, ["Ichki sxema", "fayllar, sahifalar, indekslar"], "#eef1f6", "#475569"),
         CYL(500, 316, 160, 56, ["MB (disk)"], 16)]
    return FIG(1000, 378, "".join(b), "5-rasm. Uch sathli arxitektura (ANSI/SPARC): har kim bazani o'zicha ko'radi, baza esa bitta")


def fig_tiers():
    b = []
    for cy, a, c in [(60, "1-pog'onali", "lokal"), (147, "2-pog'onali", "mijoz-server"), (231, "3-pog'onali", "veb-tizim")]:
        b += [T(10, cy - 4, a, 19, weight="700", fill=ACC), T(10, cy + 18, c, 15, fill=MUTED)]
    b += [R(190, 10, 400, 84, "#fbfdfd", "#94a3b8", 12, 1.6, "6 5"),
          T(202, 27, "bitta qurilma", 13, fill=MUTED, italic=True),
          L(370, 60, 410, 60, "both"),
          B(205, 34, 165, 52, ["Ilova"]), B(410, 34, 165, 52, ["MB fayli", "SQLite"], "#fdf3e7", "#b45309"),
          T(612, 66, "telefon ilovasi + SQLite, Access fayli", 15, fill=MUTED)]
    b += [L(440, 147, 640, 147, "both"), T(540, 136, "SQL so'rov → natija", 15, "middle", fill=MUTED),
          B(190, 120, 250, 54, ["Mijoz", "pgAdmin, buxgalteriya dasturi"]),
          B(640, 120, 250, 54, ["MB serveri", "PostgreSQL"], "#fdf3e7", "#b45309")]
    b += [L(390, 231, 470, 231, "both"), T(430, 220, "HTTP", 14, "middle", fill=MUTED),
          L(700, 231, 780, 231, "both"), T(740, 220, "SQL", 14, "middle", fill=MUTED),
          B(190, 204, 200, 54, ["Mijoz", "brauzer, telefon"]),
          B(470, 204, 230, 54, ["Ilova serveri", "Moodle (LMS)"], "#eef2ff", "#4f46e5"),
          B(780, 204, 210, 54, ["MB serveri", "PostgreSQL"], "#fdf3e7", "#b45309")]
    return FIG(1000, 266, "".join(b), "6-rasm. Bir, ikki va uch pog'onali arxitekturalar")


def fig_stages():
    xs = [4, 207, 410, 613, 816]
    labels = [["Predmet soha", "real dunyo"], ["Konseptual model", "ER-diagramma"], ["Mantiqiy model", "jadvallar, PK, FK"],
              ["Fizik model", "turlar, indekslar"], ["Ma'lumotlar bazasi", "CREATE TABLE …"]]
    fills = [("#f1f5f9", "#64748b"), (SOFT, ACC), (SOFT, ACC), (SOFT, ACC), ("#fdf3e7", "#b45309")]
    b = []
    for i, x in enumerate(xs):
        b.append(B(x, 14, 172, 84, labels[i], fills[i][0], fills[i][1], size=16))
        if i < 4:
            b.append(L(x + 172, 56, x + 203, 56, "end"))
    for x, a, c in [(207, "infologik", "MBBT'dan mustaqil"), (410, "datalogik", "relyatsion modelda"),
                    (613, "", "aniq MBBT uchun")]:
        if a:
            b.append(T(x + 86, 124, a, 14, "middle", fill=MUTED, italic=True))
        b.append(T(x + 86, 146, c, 14, "middle", fill=ACC))
    return FIG(1000, 160, "".join(b), "7-rasm. Ma'lumotlar bazasini modellashtirish bosqichlari")


def fig_notation():
    def OV(cx, cy, s, key=False):
        return (f'<ellipse cx="{cx}" cy="{cy}" rx="62" ry="21" fill="#fff" stroke="{ACC}" stroke-width="2"/>'
                + T(cx, cy + 6, s, 15, "middle", deco="underline" if key else None))
    b = [T(250, 26, "Chen usuli", 19, "middle", "700", ACC),
         T(760, 26, "Crow's foot («qarg'a oyog'i»)", 19, "middle", "700", ACC),
         L(505, 12, 505, 252, sw=1.4, color="#cbd5e1", dash="6 5"),
         L(78, 85, 82, 120), L(98, 207, 92, 172), L(362, 85, 385, 120), L(438, 207, 438, 172), L(332, 207, 372, 172),
         L(150, 146, 188, 146), L(312, 146, 350, 146),
         T(168, 138, "1", 16, "middle", "700"), T(331, 138, "N", 16, "middle", "700"),
         B(20, 120, 130, 52, ["Guruh"]), B(350, 120, 130, 52, ["Talaba"]),
         f'<polygon points="188,146 250,110 312,146 250,182" fill="#fff7e0" stroke="#d97706" stroke-width="2"/>',
         T(250, 152, "o'qiydi", 16, "middle", "700"),
         OV(72, 64, "guruh_id", True), OV(100, 228, "nomi"), OV(358, 64, "talaba_id", True),
         OV(438, 228, "familiya"), OV(312, 228, "ism")]
    g, gh, gy = ER(540, 56, 180, "Guruh", [("PK", "guruh_id", ""), ("", "nomi", "")])
    t, th, ty = ER(800, 56, 190, "Talaba", [("PK", "talaba_id", ""), ("", "familiya", ""), ("", "ism", ""),
                                             ("FK", "guruh_id", "")])
    b += [g, t, HLINK(720, gy["guruh_id"], "one", 800, ty["guruh_id"], "many1")]
    b.append(T(20, 276, "Chiziq uchidagi belgilar (crow's foot):", 15, weight="700", fill=MUTED))
    for i, (kind, lab) in enumerate([("one", "aynan bitta"), ("zone", "nol yoki bitta"),
                                     ("many1", "bir yoki ko'p"), ("many0", "nol yoki ko'p")]):
        x = 20 + i * 245
        b += [L(x, 306, x + 80, 306),
              f'<rect x="{x+80}" y="290" width="14" height="32" fill="{SOFT}" stroke="{ACC}" stroke-width="2"/>',
              END(x + 80, 306, -1, kind), T(x + 104, 312, lab, 16)]
    return FIG(1000, 334, "".join(b), "8-rasm. Bitta aloqa ikki usulda: Chen va crow's foot")


def fig_imtihon():
    A, ah, ay = ER(10, 20, 310, "Abituriyent", [
        ("PK", "abituriyent_id", "SERIAL"), ("", "familiya", "VARCHAR(50)"), ("", "ism", "VARCHAR(50)"),
        ("", "otasining_ismi", "VARCHAR(50)"), ("", "attestat_raqami", "VARCHAR(20)"), ("", "attestat_sanasi", "DATE")])
    N, nh, ny = ER(390, 20, 250, "Natija", [
        ("PK,FK", "abituriyent_id", "INT"), ("PK,FK", "imtihon_id", "INT"), ("", "ball", "NUMERIC(5,2)")])
    I, ih, iy = ER(720, 20, 270, "Imtihon", [
        ("PK", "imtihon_id", "SERIAL"), ("", "fan", "VARCHAR(50)"), ("", "sana", "DATE"),
        ("", "turi", "VARCHAR(20)"), ("FK", "fakultet_id", "INT")])
    F, fh, fy = ER(720, 20 + ih + 64, 270, "Fakultet", [("PK", "fakultet_id", "SERIAL"), ("", "nomi", "VARCHAR(100)")])
    b = [A, N, I, F,
         HLINK(320, ay["abituriyent_id"], "one", 390, ny["abituriyent_id"], "many0"),
         HLINK(720, iy["imtihon_id"], "one", 640, ny["imtihon_id"], "many0", mid=690),
         VLINK(855, 20 + ih, "many0", 20 + ih + 64, "one")]
    for i, s in enumerate(["Abituriyent 1 — N Natija · Imtihon 1 — N Natija",
                           "→ Abituriyent M : N Imtihon (oraliq jadval — Natija)",
                           "Fakultet 1 — N Imtihon"]):
        b.append(T(20, 262 + i * 26, s, 16, weight="700" if i == 1 else "normal"))
    b.append(T(20, 344, "PK — birlamchi kalit · FK — tashqi kalit · ○ — «bo'lmasligi ham mumkin»", 14, fill=MUTED))
    return FIG(1000, 356, "".join(b), "9-rasm. «Qabul imtihonlari» predmet sohasining ER-diagrammasi (crow's foot)")


# ====================================================================
# Uslub
# ====================================================================
CSS = r"""
@page { size: A4; margin: 14mm 15mm 17mm 15mm; }
* { box-sizing: border-box; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { margin: 0; font-family: "Segoe UI", Arial, sans-serif; font-size: 10.5pt; line-height: 1.42; color: #1d2433; }
.cover { background: linear-gradient(135deg, #0f766e, #134e4a); color: #fff; border-radius: 8px; padding: 13px 18px 14px; margin-bottom: 9px; }
.cover .k { font-size: 8.8pt; opacity: .85; letter-spacing: .5px; }
.cover h1 { font-size: 19pt; margin: 4px 0 3px; line-height: 1.2; }
.cover .s { font-size: 10pt; opacity: .92; }
.goals { display: grid; grid-template-columns: 1.2fr 1fr; gap: 9px; margin: 6px 0 8px; break-inside: avoid; }
.panel { border: 1px solid #d5dbe6; border-radius: 6px; padding: 7px 10px; }
.panel h4 { margin: 0 0 3px; font-size: 9pt; color: #0f766e; text-transform: uppercase; letter-spacing: .5px; }
.panel ul, .panel ol { margin: 0; padding-left: 16px; }
.panel li { margin: 1px 0; font-size: 9.6pt; }
.panel p { font-size: 9.8pt; }
.toc a { color: #0f766e; font-weight: 600; text-decoration: none; }
h2 { font-size: 14.5pt; color: #fff; background: #0f766e; padding: 5px 11px; border-radius: 5px; margin: 14px 0 8px; break-after: avoid; }
h2.newpage { break-before: page; margin-top: 0; }
h3 { font-size: 12.5pt; color: #0f766e; margin: 14px 0 5px; border-bottom: 1.5px solid #cfe7e3; padding-bottom: 2px; break-after: avoid; }
h4 { font-size: 10.8pt; margin: 10px 0 3px; break-after: avoid; }
p { margin: 4px 0 6px; }
ul, ol { margin: 3px 0 6px; padding-left: 20px; }
li { margin: 2px 0; }
.box { border-radius: 6px; padding: 7px 11px; margin: 7px 0; break-inside: avoid; }
.box .t { font-weight: 700; font-size: 8.6pt; text-transform: uppercase; letter-spacing: .5px; display: block; margin-bottom: 2px; }
.box ul, .box ol { margin: 2px 0; }
.box pre { margin: 6px 0 2px; }
.def { background: #e8f5f3; border-left: 5px solid #0f766e; } .def .t { color: #0f766e; }
.ex { background: #f3f6fb; border-left: 5px solid #64748b; } .ex .t { color: #475569; }
.key { background: #fff7e0; border-left: 5px solid #d97706; } .key .t { color: #b45309; }
.warn { background: #fdecec; border-left: 5px solid #dc2626; } .warn .t { color: #b91c1c; }
table.t { width: 100%; border-collapse: collapse; margin: 6px 0 8px; font-size: 9.4pt; line-height: 1.36; }
table.t th { background: #0f766e; color: #fff; text-align: left; padding: 3.5px 7px; font-weight: 600; }
table.t td { border-bottom: 1px solid #d5dbe6; padding: 3px 7px; vertical-align: top; }
table.t tr:nth-child(even) td { background: #f7f9fc; }
table.t tr { break-inside: avoid; }
table.t thead { display: table-header-group; break-after: avoid; }
table.t tbody tr:first-child { break-before: avoid; }
table.t td.g { color: #5b6478; font-style: italic; }
table.lug { font-size: 9pt; }
table.lug td { padding: 2.5px 7px; }
code { font-family: Consolas, monospace; font-size: 9.1pt; background: #eef1f6; padding: 0 3px; border-radius: 3px; }
pre { font-family: Consolas, monospace; font-size: 9.1pt; background: #1f2937; color: #e5e7eb; padding: 8px 11px; border-radius: 6px; margin: 6px 0 8px; line-height: 1.4; white-space: pre-wrap; break-inside: avoid; }
figure { margin: 8px 0 10px; break-inside: avoid; text-align: center; }
figure svg { width: 100%; height: auto; }
figcaption { font-size: 8.8pt; color: #5b6478; margin-top: 2px; }
ol.steps { counter-reset: s; list-style: none; padding-left: 0; margin: 4px 0 8px; }
ol.steps > li { counter-increment: s; position: relative; padding-left: 29px; margin: 4px 0; break-inside: avoid; }
ol.steps > li::before { content: counter(s); position: absolute; left: 0; top: 1px; width: 20px; height: 20px; border-radius: 50%; background: #0f766e; color: #fff; font-weight: 700; font-size: 9pt; text-align: center; line-height: 20px; }
ol.cols3 { columns: 3; column-gap: 14px; font-size: 9pt; line-height: 1.34; margin: 4px 0 8px; }
ol.cols3 li { break-inside: avoid; }
ol.q2 { columns: 2; column-gap: 24px; font-size: 10pt; }
ol.q2 li { break-inside: avoid; }
.test > ol > li { margin: 4px 0; break-inside: avoid; }
.opts { display: flex; flex-wrap: wrap; gap: 1px 20px; font-size: 9.6pt; color: #334155; }
.ans { font-size: 9pt; color: #5b6478; border-top: 1px dashed #cbd5e1; padding-top: 4px; margin-top: 6px; }
.small { font-size: 9pt; color: #5b6478; }
"""


def opts(*items):
    return '<div class="opts">' + "".join(f"<span>{s}</span>" for s in items) + "</div>"


# ====================================================================
# 1-dars
# ====================================================================
DOC1 = r"""
<div class="cover">
  <div class="k">MA'LUMOTLAR BAZASI · 1-DARS (1-HAFTA) · O'QUV QO'LLANMA</div>
  <h1>Ma'lumotlar bazasiga kirish. MBBT'ni o'rnatish</h1>
  <div class="s">Ma'ruza (M1) va amaliy mashg'ulot (A1) uchun qisqa va tartibli material</div>
</div>
<div class="goals">
  <div class="panel"><h4>Bu darsdan keyin siz</h4><ul>
    <li>ma'lumot, axborot, ma'lumotlar bazasi (MB) va MBBT tushunchalarini farqlaysiz;</li>
    <li>MB fayllar va Excel jadvallaridan nimasi bilan ustun ekanini tushuntira olasiz;</li>
    <li>maydon, yozuv va jadval nima ekanini, maydon turlarini bilasiz;</li>
    <li>MBBT vazifalari va zamonaviy MBBT'larni ayta olasiz;</li>
    <li>kompyuteringizga PostgreSQL o'rnatib, birinchi bazangizni yaratasiz.</li></ul></div>
  <div class="panel toc"><h4>Mundarija</h4><ol>
    <li><a href="#m">1-qism. Ma'ruza</a>: ma'lumot va axborot · MB · axborot tizimi · fayllar va MB · maydon, yozuv, jadval · MBBT · tarix · qo'llanish sohalari</li>
    <li><a href="#a">2-qism. Amaliy mashg'ulot</a>: server va mijoz · PostgreSQL o'rnatish · birinchi baza · muammolar · MySQL · topshiriq</li>
    <li><a href="#i">Ilovalar</a>: test, lug'at, qo'shimcha o'qish</li></ol></div>
</div>

<h2 id="m">1-qism. Ma'ruza: ma'lumotlar bazasiga kirish</h2>

<h3>1. Ma'lumot va axborot</h3>
<div class="box def"><span class="t">Ta'rif</span><b>Ma'lumot</b> — biror hodisa yoki voqelikni ifodalovchi belgilar: son, so'z, sana, rasm. <b>Axborot</b> — ma'lumotning inson tushungan ma'nosi; u qaror qabul qilishga yordam beradi.</div>
<div class="box ex"><span class="t">Misol</span>Ma'lumot: <code>86</code>, <code>Karimov</code>, <code>MB</code>. Axborot: «Karimov Ma'lumotlar bazasi fanidan 86 ball oldi — fanni o'zlashtirgan». Kontekstsiz «86» hech narsa demaydi: bu ball ham, xona raqami ham bo'lishi mumkin.</div>
<p>Ma'lumotlar tuzilishiga ko'ra uch xil bo'ladi:</p>
<table class="t"><tr><th style="width:27%">Turi</th><th>Ma'nosi</th><th style="width:28%">Misol</th></tr>
<tr><td><b>Tizimlashtirilgan</b> (strukturali)</td><td>aniq qolipga tushadi: har bir qiymatning o'z ustuni va turi bor</td><td>talaba, fan, ball jadvali</td></tr>
<tr><td><b>Yarim tizimlashtirilgan</b></td><td>tuzilma bor, lekin qat'iy emas</td><td>JSON, XML fayllar</td></tr>
<tr><td><b>Tizimlashtirilmagan</b></td><td>aniq qolipi yo'q</td><td>matn, rasm, audio, video</td></tr></table>
<p class="small">Fanning asosiy qismi tizimlashtirilgan ma'lumotlarga bag'ishlangan; yarim tizimlashtirilganlarni (JSON, NoSQL) oxirgi darslarda ko'ramiz.</p>

<h3>2. Ma'lumotlar bazasi</h3>
<div class="box def"><span class="t">Ta'rif</span><b>Ma'lumotlar bazasi (MB)</b> — muayyan predmet sohaga oid, tizimlashtirilgan va o'zaro bog'langan ma'lumotlarning kompyuter xotirasida saqlanadigan nomlangan to'plami.<br><b>Predmet soha</b> — MB tavsiflaydigan real dunyo qismi: universitet, kutubxona, do'kon, klinika.</div>
<p>Yaxshi loyihalangan MB quyidagi xususiyatlarga ega:</p>
<ul>
<li><b>tuzilmali</b> — har bir ma'lumot o'z joyida (jadval va ustunda) turadi;</li>
<li><b>bog'langan</b> — talaba guruhga, guruh fakultetga bog'langan;</li>
<li><b>ortiqchaliksiz</b> — har bir fakt bir marta saqlanadi;</li>
<li><b>yaxlit</b> — noto'g'ri ma'lumot (masalan, 150 ball) kiritilmaydi;</li>
<li><b>umumiy</b> — ko'p foydalanuvchi va ko'p dastur uni bir vaqtda ishlatadi;</li>
<li><b>dasturlardan mustaqil</b> — baza tuzilmasi o'zgarsa ham dasturlar ishlashda davom etadi (2-darsda).</li>
</ul>

<h3>3. Axborot tizimi va unda MB'ning o'rni</h3>
<div class="box def"><span class="t">Ta'rif</span><b>Axborot tizimi (AT)</b> — belgilangan maqsadga erishish uchun axborotni yig'ish, saqlash, qayta ishlash va uzatishda qo'llaniladigan usullar, vositalar va odamlarning o'zaro bog'langan majmuasi.</div>
[[FIG_AT]]
<div class="box ex"><span class="t">Misol: LMS (lms.fstu.uz)</span>Texnik vositalar — universitet serverlari va tarmoq; dasturiy ta'minot — Moodle va MBBT; ma'lumotlar — kurslar, topshiriqlar, baholar; odamlar — talabalar, o'qituvchilar, administratorlar; qoidalar — kim nimani ko'ra olishi va o'zgartira olishi.</div>
<p>MB — axborot tizimining yuragi: sayt ko'rinishi yoki dastur almashsa ham, ma'lumotlar bazada saqlanib qoladi.</p>

<h3>4. Nega fayllar va Excel yetmaydi</h3>
<p>MB paydo bo'lishidan oldin har bir dastur ma'lumotni o'z fayllarida saqlagan (<b>faylli tizim</b>). Bugun ham ko'p joyda har bo'limning o'z Excel fayli bor. Ma'lumot va foydalanuvchilar ko'paygan sari quyidagi muammolar chiqadi:</p>
<table class="t"><tr><th style="width:19%">Muammo</th><th style="width:41%">Fayllar / Excel</th><th>Ma'lumotlar bazasi</th></tr>
<tr><td>Takrorlanish</td><td>bir talaba dekanat, buxgalteriya va kutubxona fayllarida — har birida biroz boshqacha</td><td>har bir fakt bir joyda, boshqalar unga havola qiladi</td></tr>
<tr><td>Ziddiyat</td><td>bir faylda telefon yangilandi, boshqasida eskisi qoldi</td><td>bitta nusxa — ziddiyat bo'lmaydi</td></tr>
<tr><td>Noto'g'ri ma'lumot</td><td>ball ustuniga «yuz» yoki 150 yozish mumkin</td><td>turlar va cheklovlar (masalan, 0–100)</td></tr>
<tr><td>Bir vaqtda ishlash</td><td>fayl «band»; oxirgi saqlagan boshqalarning o'zgarishini o'chirib yuboradi</td><td>yuzlab foydalanuvchi bir vaqtda; tranzaksiyalar</td></tr>
<tr><td>Xavfsizlik</td><td>faylni ochgan odam hammasini ko'radi</td><td>har kimga faqat ruxsat etilgan qismi</td></tr>
<tr><td>Qidiruv va hajm</td><td>million qatorda sekin, ko'p ishi qo'lda</td><td>SQL so'rov va indeks bilan soniyaning ulushida</td></tr>
<tr><td>Nosozlik</td><td>kompyuter buzilsa, fayl yo'qolishi mumkin</td><td>o'zgarishlar jurnali, zaxira nusxa va tiklash</td></tr></table>
<div class="box key"><span class="t">Esda tuting</span>Excel hisob-kitob va kichik ro'yxatlar uchun qulay. Ko'p foydalanuvchili, katta va o'zaro bog'langan ma'lumot uchun ma'lumotlar bazasi kerak.</div>

<h3>5. MB elementlari: maydon, yozuv, jadval</h3>
[[FIG_JADVAL]]
<ul>
<li><b>Maydon</b> (ustun, atribut) — ma'lumotning eng kichik nomlangan birligi: familiya, tug'ilgan sana.</li>
<li><b>Yozuv</b> (qator) — bitta obyekt haqidagi mantiqan bog'langan maydonlar to'plami: bitta talabaning barcha ma'lumoti.</li>
<li><b>Jadval</b> (eski manbalarda «fayl») — bir xil tuzilmali yozuvlar to'plami: barcha talabalar.</li>
<li><b>Ma'lumotlar bazasi</b> — o'zaro bog'langan jadvallar to'plami.</li>
</ul>
<h4>Maydon xossalari va turlari</h4>
<p>Har bir maydon uchun <b>nomi</b>, <b>turi</b>, <b>uzunligi</b> (matn uchun eng ko'p belgilar soni), <b>aniqligi</b> (kasr sonda verguldan keyingi raqamlar soni) va <b>majburiyligi</b> (bo'sh qolishi mumkinmi) belgilanadi.</p>
<table class="t"><tr><th style="width:15%">Turi</th><th style="width:24%">Nima saqlanadi</th><th style="width:27%">PostgreSQL'da</th><th>Misol</th></tr>
<tr><td>Butun son</td><td>sanoq, raqam</td><td><code>INTEGER</code>, <code>BIGINT</code></td><td>86, 2026</td></tr>
<tr><td>Kasr son</td><td>pul, ball, o'lcham</td><td><code>NUMERIC(p, s)</code></td><td><code>NUMERIC(5,2)</code> — jami 5 raqam, 2 tasi verguldan keyin: 999.99 gacha</td></tr>
<tr><td>Matn</td><td>ism, manzil, telefon</td><td><code>VARCHAR(n)</code>, <code>TEXT</code></td><td>'Karimov'</td></tr>
<tr><td>Sana va vaqt</td><td>tug'ilgan kun, dars vaqti</td><td><code>DATE</code>, <code>TIMESTAMP</code></td><td>'2026-12-10', '2026-12-10 15:20'</td></tr>
<tr><td>Mantiqiy</td><td>ha / yo'q</td><td><code>BOOLEAN</code></td><td>TRUE, FALSE</td></tr></table>
<div class="box warn"><span class="t">Tipik xato</span>Sanani matn turida saqlamang: saralash va hisob noto'g'ri bo'ladi (matn sifatida «10.12.2026» «09.01.2027» dan katta). Telefon raqamini esa son emas, matn (<code>VARCHAR</code>) turida saqlang: unda <code>+</code> belgisi bor va u bilan hisob-kitob qilinmaydi.</div>

<h3>6. Ma'lumotlar bazasini boshqarish tizimi (MBBT)</h3>
<div class="box def"><span class="t">Ta'rif</span><b>MBBT</b> — ma'lumotlar bazasini yaratish, uni yangilab turish, ma'lumotlarni qidirish va himoya qilish uchun dasturiy va til vositalari majmuasi. Foydalanuvchilar va dasturlar ma'lumotga to'g'ridan-to'g'ri emas, faqat MBBT orqali murojaat qiladi.</div>
[[FIG_MBBT]]
<h4>MBBT'ning asosiy vazifalari</h4>
<table class="t"><tr><th style="width:26%">Vazifa</th><th>Ma'nosi</th><th style="width:27%">Misol</th></tr>
<tr><td>Ma'lumotlarni diskda boshqarish</td><td>fayllarni o'zi tashkil qiladi; foydalanuvchi fayllarni emas, jadvallarni ko'radi</td><td>jadval — MBBT ichidagi fayllar</td></tr>
<tr><td>Operativ xotirani boshqarish</td><td>ko'p ishlatiladigan ma'lumotni RAM'da (buferda) ushlab, tez javob beradi</td><td>kesh</td></tr>
<tr><td>Tranzaksiyalar</td><td>bir nechta amal yoki to'liq bajariladi, yoki umuman bajarilmaydi</td><td>pul o'tkazmasi: yechish + qo'shish</td></tr>
<tr><td>Jurnal, zaxira va tiklash</td><td>har bir o'zgarish jurnalga yoziladi; nosozlikdan keyin baza tiklanadi</td><td>elektr o'chsa ham ma'lumot butun</td></tr>
<tr><td>MB tillari</td><td>tuzilmani yaratish (DDL), ma'lumot bilan ishlash (DML), ruxsatlar (DCL)</td><td><code>CREATE</code>, <code>SELECT</code>, <code>GRANT</code></td></tr>
<tr><td>Xavfsizlik va yaxlitlik</td><td>foydalanuvchilar, huquqlar, cheklovlar</td><td>talaba faqat o'z bahosini ko'radi</td></tr></table>
<pre>-- DDL: tuzilmani yaratish
CREATE TABLE talaba (talaba_id INTEGER PRIMARY KEY, familiya VARCHAR(50));
-- DML: ma'lumot bilan ishlash
INSERT INTO talaba VALUES (1, 'Karimov');
SELECT familiya FROM talaba WHERE talaba_id = 1;
-- DCL: ruxsat berish
GRANT SELECT ON talaba TO dekanat;</pre>
<p class="small">Bu buyruqlarni keyingi amaliyotlarda o'zingiz yozasiz; hozir faqat qaysi til nima uchun ekanini biling.</p>
<h4>Zamonaviy MBBT'lar</h4>
<table class="t"><tr><th style="width:21%">MBBT</th><th style="width:25%">Turi</th><th style="width:19%">Litsenziya</th><th>Qayerda ishlatiladi</th></tr>
<tr><td><b>PostgreSQL</b></td><td>relyatsion (obyekt-relyatsion)</td><td>bepul, ochiq kodli</td><td>veb-xizmatlar, davlat va bank tizimlari — <b>bizning darslarda</b></td></tr>
<tr><td><b>MySQL</b> / MariaDB</td><td>relyatsion</td><td>bepul (Community)</td><td>veb-saytlar (WordPress, Moodle)</td></tr>
<tr><td><b>Microsoft SQL Server</b></td><td>relyatsion</td><td>pullik (bepul Express)</td><td>korxona tizimlari</td></tr>
<tr><td><b>Oracle Database</b></td><td>relyatsion</td><td>pullik</td><td>yirik banklar va korxonalar</td></tr>
<tr><td><b>SQLite</b></td><td>relyatsion, dasturga o'rnatilgan</td><td>bepul</td><td>telefon ilovalari, brauzerlar</td></tr>
<tr><td><b>MongoDB</b></td><td>NoSQL (hujjatli)</td><td>bepul (Community)</td><td>katta va tez o'zgaradigan ma'lumot</td></tr></table>
<p class="small">Access, FoxPro, Paradox, Clipper — 1990-yillarda ommabop bo'lgan stol usti MBBT'lari. FoxPro va Paradox bugun ishlatilmaydi, Access esa kichik ofis bazalarida uchraydi.</p>

<h3>7. MB rivojlanishining qisqa tarixi</h3>
<table class="t"><tr><th style="width:17%">Davr</th><th>Nima bo'ldi</th></tr>
<tr><td>1960-yillar</td><td>faylli tizimlar; birinchi MBBT'lar: ierarxik IBM IMS (Apollo kosmik dasturi uchun) va tarmoq modeli (CODASYL)</td></tr>
<tr><td>1970</td><td>E. F. Codd relyatsion modelni taklif qildi: ma'lumot jadvallarda, bog'lanish — qiymatlar orqali</td></tr>
<tr><td>1974–1979</td><td>IBM'da SQL tili yaratildi; 1979-yilda Oracle — birinchi tijoriy SQL MBBT</td></tr>
<tr><td>1986</td><td>SQL — ANSI standarti (1987-yildan ISO standarti ham)</td></tr>
<tr><td>1990-yillar</td><td>shaxsiy kompyuterlarda MBBT (Access, FoxPro); ochiq kodli MySQL (1995) va PostgreSQL (1996)</td></tr>
<tr><td>2000–2010-yillar</td><td>Internet va katta ma'lumotlar (Big Data) → NoSQL (MongoDB, 2009) va taqsimlangan bazalar</td></tr>
<tr><td>Bugun</td><td>bulutli MB xizmatlari; sun'iy intellekt: oddiy tildagi savoldan SQL so'rov yaratish (Text-to-SQL)</td></tr></table>

<h3>8. MB qo'llaniladigan sohalar</h3>
<table class="t"><tr><th style="width:22%">Soha</th><th>Nima saqlanadi</th></tr>
<tr><td>Ta'lim</td><td>talabalar, guruhlar, dars jadvali, baholar (LMS, Hemis)</td></tr>
<tr><td>Bank va to'lovlar</td><td>hisob raqamlar, kartalar, o'tkazmalar — har bir to'lov tranzaksiya</td></tr>
<tr><td>Tibbiyot</td><td>bemor kartalari, tahlillar, retseptlar</td></tr>
<tr><td>Davlat xizmatlari</td><td>fuqarolar, hujjatlar, arizalar (my.gov.uz)</td></tr>
<tr><td>Savdo va logistika</td><td>tovarlar, ombor qoldig'i, buyurtmalar, yetkazib berish</td></tr>
<tr><td>Transport</td><td>chiptalar, reyslar, joylarni band qilish</td></tr></table>

<div class="box key"><span class="t">Xulosa</span><ul>
<li>Ma'lumot — belgilar, axborot — ularning ma'nosi.</li>
<li>MB — predmet sohaga oid, tizimlashtirilgan va bog'langan ma'lumotlar; MBBT — uni boshqaradigan dastur.</li>
<li>MB fayllarga nisbatan takrorlanish va ziddiyatni yo'qotadi; yaxlitlik, xavfsizlik va bir vaqtda ishlashni ta'minlaydi.</li>
<li>Jadval yozuvlardan, yozuv maydonlardan iborat; har bir maydonning nomi, turi va uzunligi bor.</li>
<li>Bugungi asosiy model — relyatsion; darslarimizda PostgreSQL ishlatiladi.</li></ul></div>
<h4>Nazorat savollari</h4>
<ol class="q2">
<li>Ma'lumot va axborotning farqi nimada? O'z misolingizni keltiring.</li>
<li>Ma'lumotlar bazasiga ta'rif bering. Predmet soha nima?</li>
<li>Axborot tizimi qanday qismlardan iborat? MB uning qayerida turadi?</li>
<li>Fayllar (Excel) bilan ishlashning kamida to'rtta kamchiligini ayting.</li>
<li>Maydon, yozuv va jadvalni bitta misolda ko'rsating.</li>
<li>Telefon raqami va tug'ilgan sana qaysi turda saqlanadi? Nega?</li>
<li>MBBT'ning asosiy vazifalarini sanang. DDL va DML farqi nima?</li>
<li>To'rtta zamonaviy MBBT'ni ayting va qayerda ishlatilishini tushuntiring.</li></ol>

<h2 id="a" class="newpage">2-qism. Amaliy mashg'ulot: MBBT'ni o'rnatish va sozlash</h2>
<div class="goals">
  <div class="panel"><h4>Maqsad</h4><p style="margin:0">Kompyuterga PostgreSQL MBBT'ni o'rnatish, pgAdmin orqali ulanish va o'z familiyangiz bilan birinchi bazani yaratish.</p></div>
  <div class="panel"><h4>Nima kerak</h4><ul><li>Windows 10/11 (64-bit), ~1 GB bo'sh joy</li><li>Internet va administrator huquqi</li><li>Kompyuter bo'lmasa — 2.7-bo'lim</li></ul></div>
</div>

<h3>2.1. O'rnatishdan oldin: asosiy tushunchalar</h3>
<table class="t"><tr><th style="width:19%">Tushuncha</th><th>Ma'nosi</th><th style="width:32%">PostgreSQL'da</th></tr>
<tr><td>Server</td><td>fonda ishlaydigan va ma'lumotni saqlaydigan dastur</td><td>PostgreSQL xizmati</td></tr>
<tr><td>Mijoz</td><td>server bilan «gaplashadigan» oyna: SQL yuboradi, natijani ko'rsatadi</td><td>pgAdmin 4, psql, DBeaver</td></tr>
<tr><td>Port</td><td>serverning tarmoqdagi «eshik raqami»</td><td><b>5432</b> (MySQL — 3306)</td></tr>
<tr><td>Superfoydalanuvchi</td><td>barcha huquqlarga ega asosiy foydalanuvchi</td><td><code>postgres</code> (MySQL — <code>root</code>)</td></tr>
<tr><td>Xizmat (service)</td><td>Windows yonganda avtomatik ishga tushadigan fon dasturi</td><td><code>postgresql-x64-NN</code> (NN — versiya)</td></tr></table>
<p>O'rnatuvchilar odatda bir necha variant taklif qiladi: <b>faqat server</b>, <b>faqat mijoz</b> (boshqa kompyuterdagi serverga ulanish uchun), <b>to'liq</b> va <b>tanlab o'rnatish</b> (custom). O'qish uchun bizga bitta kompyuterda ham server, ham mijoz kerak.</p>

<h3>2.2. PostgreSQL'ni o'rnatish (Windows)</h3>
<ol class="steps">
<li><b>Yuklab olish.</b> <code>postgresql.org/download</code> → Windows → <i>Download the installer</i> (EDB sayti) → eng so'nggi versiya, Windows x86-64.</li>
<li><b>Ishga tushirish.</b> Yuklangan faylni oching (kerak bo'lsa — <i>Run as administrator</i>) → <i>Next</i>.</li>
<li><b>Installation Directory</b> — o'zgartirmang.</li>
<li><b>Select Components</b> — ✔ PostgreSQL Server, ✔ pgAdmin 4, ✔ Command Line Tools; <i>Stack Builder</i> belgisini olib tashlang.</li>
<li><b>Data Directory</b> — o'zgartirmang: bazalar shu papkada saqlanadi.</li>
<li><b>Password</b> — <code>postgres</code> superfoydalanuvchisi uchun parol o'ylab toping va <b>daftarga yozib qo'ying</b>: u har ulanishda so'raladi.</li>
<li><b>Port</b> — 5432, o'zgartirmang.</li>
<li><b>Advanced Options → Locale</b> — <i>[Default locale]</i>.</li>
<li><b>Pre Installation Summary → Ready to Install</b> — <i>Next</i>; o'rnatish 2–5 daqiqa davom etadi.</li>
<li><b>Completing</b> — <i>Launch Stack Builder at exit?</i> belgisini olib tashlang → <i>Finish</i>.</li>
</ol>
<div class="box warn"><span class="t">Eng ko'p uchraydigan xato</span>6-qadamdagi parolni unutish. Uni tiklash qiyin, ko'pincha qayta o'rnatishga to'g'ri keladi. Parolni darhol yozib qo'ying.</div>

<h3>2.3. Tekshirish va ulanish</h3>
<ol class="steps">
<li>Pusk → <b>Services</b> (Xizmatlar): <code>postgresql-x64-NN</code> xizmatining holati — <i>Running</i> (ishlamoqda).</li>
<li>Pusk → <b>pgAdmin 4</b>. Birinchi ochilishda pgAdmin o'zining «master password»ini so'rashi mumkin — bu faqat pgAdmin uchun parol; o'ylab toping va eslab qoling.</li>
<li>Chap panelda <b>Servers → PostgreSQL NN</b> → o'rnatishdagi parolni kiriting. Ulanish bo'lsa, ichida <i>Databases</i> va <i>Login/Group Roles</i> ko'rinadi.</li></ol>

<h3>2.4. Birinchi baza va birinchi so'rov</h3>
<ol class="steps">
<li><b>Databases</b> → o'ng tugma → <b>Create → Database…</b> → nomi: <code>familiya_db</code> (masalan, <code>karimov_db</code>: kichik harf, lotin, bo'sh joysiz) → <i>Save</i>.</li>
<li><code>karimov_db</code> ni tanlang → o'ng tugma → <b>Query Tool</b>.</li>
<li>Quyidagini yozing va ▶ (yoki F5) bosing:</li></ol>
<pre>SELECT version();                                -- PostgreSQL versiyasi
SELECT current_database(), current_user, now();  -- qaysi baza, kim, qachon</pre>
<p>Kutilgan natija (sana va vaqt sizda boshqacha bo'ladi):</p>
<pre> current_database | current_user |              now
------------------+--------------+-------------------------------
 karimov_db       | postgres     | 2026-12-10 15:35:12.481927+05</pre>
<p>Grafik oyna orqada SQL buyruqlarni bajaradi. Tekshirib ko'ring: Query Tool'da <code>CREATE DATABASE karimov_test;</code> ni bajaring, so'ng <i>Databases</i> ustida o'ng tugma → <i>Refresh</i> — yangi baza paydo bo'ladi.</p>
<div class="box ex"><span class="t">Qo'shimcha: psql — buyruqlar qatori</span>Pusk → <b>SQL Shell (psql)</b> → to'rt marta Enter (server, baza, port, foydalanuvchi — standart qiymatlar) → parol.
<pre>postgres=# \l                 -- bazalar ro'yxati
postgres=# \c karimov_db      -- bazaga o'tish
karimov_db=# SELECT now();
karimov_db=# \q               -- chiqish</pre></div>

<h3>2.5. Muammolar va yechimlar</h3>
<table class="t"><tr><th style="width:33%">Belgi</th><th>Yechim</th></tr>
<tr><td>Parol o'tmaydi</td><td>klaviatura tili va Caps Lock'ni tekshiring; parol unutilgan bo'lsa — qayta o'rnatish: <i>Uninstall</i> + <code>C:\Program Files\PostgreSQL</code> papkasini o'chirish</td></tr>
<tr><td>Port bosqichida 5432 emas, 5433 taklif qilindi</td><td>kompyuterda boshqa PostgreSQL bor (5432 band); 5433 ni qoldiring va ulanishda ham 5433 ni yozing</td></tr>
<tr><td>O'rnatish oxirida «database cluster initialisation failed» yoki «Failed to load SQL modules»</td><td>o'rnatuvchini administrator sifatida qayta ishga tushiring, antivirusni vaqtincha o'chiring, Locale'da <i>C</i> ni tanlang. Windows foydalanuvchi nomida kirill harf yoki bo'sh joy bo'lsa ham shu xato chiqishi mumkin</td></tr>
<tr><td>pgAdmin uzoq ochiladi, oq ekran</td><td>1–2 daqiqa kuting yoki qayta oching</td></tr>
<tr><td><code>database "karimov_db" does not exist</code></td><td>nomda xato bor yoki baza pgAdmin'da katta harf bilan yaratilgan (<code>Karimov_db</code>): bunday nom SQL'da faqat qo'shtirnoq ichida topiladi — <code>"Karimov_db"</code>. Nomlarni doim kichik harf bilan yozing</td></tr><tr><td>Mac yoki Linux</td><td>Mac: <code>postgresapp.com</code>; Linux: <code>sudo apt install postgresql</code></td></tr></table>

<h3>2.6. Muqobil: MySQL</h3>
<p>MySQL'ni tanlasangiz: <code>dev.mysql.com/downloads</code> → <i>MySQL Community Server</i> (Windows uchun MSI o'rnatuvchi). O'rnatish oxiridagi sozlash bosqichida quyidagilar so'raladi:</p>
<table class="t"><tr><th style="width:31%">Sozlama</th><th>Ma'nosi</th><th style="width:27%">Tavsiya</th></tr>
<tr><td>Server turi (config type)</td><td>kompyuterning vazifasi</td><td>Development Computer</td></tr>
<tr><td>TCP/IP va port</td><td>tarmoq orqali ulanish</td><td>✔, 3306</td></tr>
<tr><td><code>root</code> paroli</td><td>superfoydalanuvchi paroli</td><td>yozib qo'ying</td></tr>
<tr><td>Windows xizmati nomi</td><td>fon dasturining nomi</td><td>standart nomni qoldiring</td></tr>
<tr><td>Windows bilan birga ishga tushirish</td><td>kompyuter yonganda server ham yonadi</td><td>✔</td></tr></table>
<p>Mijoz sifatida <b>MySQL Workbench</b> yoki <b>DBeaver</b> ishlatiladi. Keyingi amaliyotlardagi SQL buyruqlari ikkala MBBT'da deyarli bir xil; farqlarini darslarda aytamiz.</p>

<h3>2.7. Kompyuter bo'lmasa — brauzerda mashq qilish</h3>
<ul><li><code>onecompiler.com/postgresql</code> — PostgreSQL brauzerda, ro'yxatdan o'tmasdan; telefonda ham ishlaydi.</li>
<li><code>db-fiddle.com</code> — PostgreSQL yoki MySQL tanlash mumkin.</li></ul>
<p class="small">Bu faqat mashq uchun vaqtinchalik yechim: bunday saytlarda bazangiz saqlanib qolmaydi. O'rnatishni imkon qadar tezroq kompyuterda bajaring.</p>

<h3>2.8. Topshiriq</h3>
<div class="box key"><span class="t">1-amaliy mashg'ulot</span><ol>
<li>PostgreSQL'ni (yoki MySQL'ni) o'z kompyuteringizga o'rnating.</li>
<li><code>familiya_db</code> bazasini yarating va unda <code>SELECT version(), current_database(), now();</code> so'rovini bajaring.</li>
<li><b>Skrinshot</b> oling: chap panelda baza nomi, o'ngda so'rov natijasi ko'rinsin; butun ekran, soat ko'rinib tursin.</li></ol>
<p style="margin:5px 0 0">ER-diagramma bo'yicha topshiriq — 2-dars qo'llanmasida. Topshirish tartibi, muddati va baholash — LMS'dagi topshiriqda.</p></div>
<h4>Nazorat savollari</h4>
<ol class="q2"><li>Server va mijozning farqi nima? pgAdmin ulardan qaysi biri?</li>
<li>PostgreSQL va MySQL'ning standart portlari qaysi?</li>
<li><code>postgres</code> foydalanuvchisi kim va uning paroli qachon beriladi?</li>
<li>Bitta PostgreSQL serverida nechta baza bo'lishi mumkin?</li>
<li><code>CREATE DATABASE</code> buyrug'i qaysi tilga (DDL yoki DML) kiradi?</li></ol>

<h2 id="i">Ilovalar</h2>
<h3>A. Test: o'zingizni tekshiring</h3>
<div class="test"><ol>
<li>Ma'lumotning inson tushungan ma'nosi — bu: [[O1]]</li>
<li>Bitta obyekt haqidagi bog'langan maydonlar to'plami: [[O2]]</li>
<li>Quyidagilardan qaysi biri MBBT vazifasi emas? [[O3]]</li>
<li>Jadval tuzilmasini yaratadigan til: [[O4]]</li>
<li>Tug'ilgan sana uchun to'g'ri tur: [[O5]]</li>
<li>Relyatsion modelni kim va qachon taklif qilgan? [[O6]]</li>
<li>PostgreSQL'ning standart porti: [[O7]]</li>
<li>Qaysi biri MB'ning fayllarga nisbatan afzalligi emas? [[O8]]</li>
</ol><p class="small">Javoblar qo'llanmaning eng oxirida.</p></div>

<h3>B. Lug'at</h3>
<table class="t lug"><tr><th style="width:31%">O'zbekcha</th><th style="width:37%">Ruscha</th><th>Inglizcha</th></tr>
<tr><td>ma'lumot</td><td>данные</td><td>data</td></tr>
<tr><td>axborot</td><td>информация</td><td>information</td></tr>
<tr><td>ma'lumotlar bazasi (MB)</td><td>база данных (БД)</td><td>database (DB)</td></tr>
<tr><td>MB boshqarish tizimi (MBBT)</td><td>СУБД</td><td>DBMS</td></tr>
<tr><td>predmet soha</td><td>предметная область</td><td>domain</td></tr>
<tr><td>axborot tizimi</td><td>информационная система</td><td>information system</td></tr>
<tr><td>maydon (ustun)</td><td>поле (столбец)</td><td>field (column)</td></tr>
<tr><td>yozuv (qator)</td><td>запись (строка)</td><td>record (row)</td></tr>
<tr><td>jadval</td><td>таблица</td><td>table</td></tr>
<tr><td>tranzaksiya</td><td>транзакция</td><td>transaction</td></tr>
<tr><td>zaxira nusxa</td><td>резервная копия</td><td>backup</td></tr>
<tr><td>mijoz / server</td><td>клиент / сервер</td><td>client / server</td></tr></table>

<h3>C. Qo'shimcha o'qish</h3>
<ul><li>S. I. Zokirov, M. M. Sobirov. <i>Ma'lumotlar bazasi.</i> Darslik. Farg'ona: Fer-Teach, 2026.</li>
<li>A. D. Dilshodov. <i>Ma'lumotlar bazasi.</i> Darslik. Farg'ona: Fer-Teach, 2025.</li>
<li>PostgreSQL rasmiy hujjatlari: <code>postgresql.org/docs</code> (inglizcha).</li>
<li>SQL bo'yicha boshlang'ich darslar: <code>w3schools.com/sql</code>.</li></ul>
<div class="ans">Test javoblari: 1 — B, 2 — C, 3 — C, 4 — B, 5 — C, 6 — A, 7 — D, 8 — C.</div>
"""

OPTS1 = {
    "O1": opts("A) ma'lumot", "B) axborot", "C) maydon", "D) yozuv"),
    "O2": opts("A) jadval", "B) ma'lumotlar bazasi", "C) yozuv", "D) domen"),
    "O3": opts("A) tranzaksiyalarni boshqarish", "B) zaxira va tiklash", "C) matn hujjatini bezash",
               "D) foydalanuvchi huquqlari"),
    "O4": opts("A) DML", "B) DDL", "C) DCL", "D) HTML"),
    "O5": opts("A) VARCHAR(10)", "B) INTEGER", "C) DATE", "D) BOOLEAN"),
    "O6": opts("A) E. F. Codd, 1970", "B) T. Berners-Lee, 1991", "C) E. F. Codd, 1986", "D) P. Chen, 1976"),
    "O7": opts("A) 80", "B) 3306", "C) 1433", "D) 5432"),
    "O8": opts("A) takrorlanish kamayadi", "B) ko'p foydalanuvchi bir vaqtda ishlaydi",
               "C) ma'lumot faqat bitta dasturga bog'liq", "D) yaxlitlik cheklovlari"),
}


# ====================================================================
# 2-dars
# ====================================================================
VARIANTS = ["Sug'urta kompaniyasi", "Mehmonxona", "Lombard", "Tayyor mahsulotlarni sotish", "Buyurtmalarni boshqarish",
            "Bandlik byurosi", "Notarial idora", "Ehtiyot qismlar sotadigan kompaniya", "Malaka oshirish kurslari",
            "Talabalarni fakultetlarga taqsimlash", "Dars yuklamalarini taqsimlash",
            "Qo'shimcha majburiyatlarni taqsimlash", "Avtomobillarga texnik xizmat", "Sayohat agentligi",
            "Yuk tashish", "Telefon suhbatlarini hisobga olish", "Ofis xarajatlarini hisobga olish", "Kutubxona",
            "Avtomobil ijarasi", "Bank kreditlari", "Mablag'larni investitsiyalash", "Teatr aktyorlarining bandligi",
            "Pullik klinika", "Korxonalar moliyaviy hisobotlari dinamikasi", "Telekompaniya reklama xarajatlari",
            "Onlayn do'kon", "Zargarlik ustaxonasi", "Sartaroshxona", "Kimyoviy tozalash (ximchistka)",
            "Savdo maydonlarini ijaraga berish"]
assert len(VARIANTS) == 30

DOC2 = r"""
<div class="cover">
  <div class="k">MA'LUMOTLAR BAZASI · 2-DARS (2-HAFTA) · O'QUV QO'LLANMA</div>
  <h1>MB arxitekturasi va modellashtirish. ER-diagramma</h1>
  <div class="s">Ma'ruza (M2) va amaliy mashg'ulot (A2) uchun qisqa va tartibli material</div>
</div>
<div class="goals">
  <div class="panel"><h4>Bu darsdan keyin siz</h4><ul>
    <li>MB'larni turli belgilar bo'yicha tasniflay olasiz;</li>
    <li>ierarxik, tarmoq va relyatsion modellarni farqlaysiz;</li>
    <li>uch sathli arxitektura va ma'lumotlar mustaqilligini tushuntira olasiz;</li>
    <li>bir, ikki va uch pog'onali (mijoz-server) arxitekturalarni bilasiz;</li>
    <li>konseptual, mantiqiy va fizik modellar farqini bilasiz;</li>
    <li>o'z predmet sohangiz bo'yicha draw.io'da ER-diagramma chizasiz.</li></ul></div>
  <div class="panel toc"><h4>Mundarija</h4><ol>
    <li><a href="#m">1-qism. Ma'ruza</a>: tasnif · modellar · MBBT tarkibi · uch sathli arxitektura · pog'onali arxitektura · modellashtirish bosqichlari</li>
    <li><a href="#a">2-qism. Amaliy mashg'ulot</a>: loyihalash qadamlari · ER elementlari · belgilash usullari · to'liq misol · draw.io · tipik xatolar · topshiriq</li>
    <li><a href="#i">Ilovalar</a>: test, lug'at, qo'shimcha o'qish</li></ol></div>
</div>

<h2 id="m">1-qism. Ma'ruza: MB arxitekturasi va modellashtirish</h2>

<h3>1. Ma'lumotlar bazalarini tasniflash</h3>
<table class="t"><tr><th style="width:21%">Belgi</th><th style="width:44%">Turlari</th><th>Misol</th></tr>
<tr><td>Ma'lumotlar modeli</td><td>ierarxik, tarmoq, relyatsion, obyektga yo'naltirilgan, NoSQL</td><td>PostgreSQL — relyatsion; MongoDB — hujjatli (NoSQL)</td></tr>
<tr><td>Saqlanadigan ma'lumot turi</td><td><b>faktografik</b> — aniq faktlar, qat'iy tuzilma; <b>hujjatli</b> — matn, rasm, audio, video</td><td>kadrlar bazasi, kutubxona katalogi; elektron arxiv, kitoblarning to'liq matni</td></tr>
<tr><td>Saqlash joyi</td><td><b>markazlashgan</b> — bitta serverda; <b>taqsimlangan</b> — tarmoqdagi bir necha kompyuterda</td><td>universitet serveri; bank filiallari bazalari</td></tr>
<tr><td>Murojaat usuli</td><td><b>lokal</b> — shu kompyuterdan; <b>tarmoq orqali</b> — ko'p foydalanuvchi masofadan</td><td>telefondagi SQLite; LMS</td></tr></table>
<p class="small">Ba'zi o'zbekcha manbalarda faktografik MB «haqiqiy» deb atalgan — bu bitta tushuncha.</p>

<h3>2. Ma'lumotlar modellari</h3>
<p>Har bir MBBT ma'lumotni qandaydir <b>model</b> asosida tashkil qiladi: ma'lumotlar qanday tuzilmada saqlanadi va qanday bog'lanadi.</p>
[[FIG_MODELS]]
<table class="t"><tr><th style="width:17%">Model</th><th style="width:29%">Tuzilma</th><th>Afzallik va kamchilik</th><th style="width:21%">Misol</th></tr>
<tr><td><b>Ierarxik</b></td><td>daraxt: har bir yozuvning bitta «otasi» bor</td><td>sodda va tez; lekin ko'pga-ko'p bog'lanishni ifodalash qiyin</td><td>IBM IMS; fayl papkalari</td></tr>
<tr><td><b>Tarmoq</b></td><td>graf: yozuv bir necha «ota»ga bog'lanadi</td><td>murakkab bog'lanishlar mumkin; lekin tuzilmani o'zgartirish qiyin</td><td>CODASYL tizimlari</td></tr>
<tr><td><b>Relyatsion</b></td><td>ikki o'lchovli jadvallar; bog'lanish — kalit qiymatlari orqali</td><td>sodda, SQL, mustahkam nazariya; juda katta va o'zgaruvchan ma'lumotda masshtablash qiyinroq</td><td>PostgreSQL, MySQL, Oracle</td></tr>
<tr><td><b>Obyektga yo'naltirilgan</b></td><td>obyektlar, sinflar, meros</td><td>dasturlash tiliga yaqin; kam tarqalgan, g'oyalari obyekt-relyatsion MBBT'larga o'tgan</td><td>ObjectDB; obyekt-relyatsion: PostgreSQL, Oracle</td></tr>
<tr><td><b>NoSQL</b></td><td>hujjat, kalit–qiymat, ustunli, graf</td><td>katta hajm va moslashuvchanlik; yaxlitlik nazorati kuchsizroq</td><td>MongoDB, Redis</td></tr></table>
<div class="box key"><span class="t">Esda tuting</span>Bugungi tizimlarning aksariyati relyatsion; fanimizning asosiy qismi shu modelga bag'ishlangan.</div>

<h3>3. MBBT tarkibi va MB administratori</h3>
<table class="t"><tr><th style="width:25%">Tarkibiy qism</th><th>Nimalar kiradi</th></tr>
<tr><td>Dasturiy vositalar</td><td>MBBT yadrosi (saqlash va boshqarish), SQL so'rovlarini bajaruvchi qism, utilitalar (zaxira, import/eksport), mijoz dasturlari</td></tr>
<tr><td>Texnik vositalar</td><td>serverlar, disklar, tarmoq</td></tr>
<tr><td>Tashkiliy-uslubiy vositalar</td><td>yo'riqnomalar va qoidalar: kim nimaga ruxsatli, qachon zaxira olinadi</td></tr>
<tr><td>Odamlar</td><td>MB administratori, dasturchilar, oxirgi foydalanuvchilar</td></tr></table>
<table class="t"><tr><th style="width:25%">Foydalanuvchi</th><th>Nima qiladi</th><th style="width:30%">Misol</th></tr>
<tr><td>Oxirgi foydalanuvchi</td><td>tayyor dastur orqali ishlaydi, SQL bilmasligi mumkin</td><td>talaba LMS'da</td></tr>
<tr><td>Dasturchi</td><td>MB bilan ishlaydigan ilova yozadi</td><td>LMS ilovasini ishlab chiquvchi</td></tr>
<tr><td>MB administratori</td><td>MBBT va bazaning ishonchli ishlashi uchun javobgar</td><td>universitetning IT bo'limi</td></tr></table>
<p><b>MB administratorining vazifalari:</b> MBBT'ni o'rnatish va yangilash; foydalanuvchilar va ularning huquqlarini boshqarish; muntazam zaxira nusxa olish va nosozlikdan keyin tiklash; unumdorlikni kuzatish (sekin so'rovlar, indekslar); xavfsizlik va yaxlitlikni ta'minlash.</p>

<h3>4. Uch sathli arxitektura (ANSI/SPARC)</h3>
<p>Har kim bazani o'zicha ko'radi: talaba — o'z baholarini, dekanat — guruh ro'yxatlarini, buxgalteriya — kontraktlarni. Lekin baza bitta. Buni tartibga solish uchun 1975-yilda ANSI/SPARC qo'mitasi uch sathli arxitekturani taklif qilgan.</p>
<table class="t"><tr><th style="width:15%">Sath</th><th style="width:37%">Nimani tavsiflaydi</th><th style="width:21%">Kim uchun</th><th>Misol (LMS)</th></tr>
<tr><td><b>Tashqi</b></td><td>har bir foydalanuvchi guruhining «ko'rinishi» — bazaning faqat kerakli qismi</td><td>oxirgi foydalanuvchilar, dasturlar</td><td>talaba: o'z baholari; o'qituvchi: kurs jurnali</td></tr>
<tr><td><b>Konseptual</b></td><td>butun bazaning mantiqiy tuzilmasi: barcha jadvallar, aloqalar, cheklovlar</td><td>MB administratori, loyihachi</td><td>talaba, kurs, topshiriq, baho jadvallari</td></tr>
<tr><td><b>Ichki</b> (fizik)</td><td>ma'lumot diskda qanday saqlanishi: fayllar, sahifalar, indekslar</td><td>MBBT, administrator</td><td>baholar fayli; talaba bo'yicha indeks</td></tr></table>
[[FIG_ANSI]]
<div class="box def"><span class="t">Ma'lumotlar mustaqilligi</span><b>Mantiqiy mustaqillik</b> — konseptual sath o'zgarsa (yangi ustun yoki jadval qo'shilsa), tashqi ko'rinishlar va dasturlar o'zgarmaydi.<br><b>Fizik mustaqillik</b> — ichki sath o'zgarsa (baza boshqa diskka ko'chsa, yangi indeks qo'shilsa), konseptual sxema va SQL so'rovlar o'zgarmaydi.</div>
<div class="box ex"><span class="t">Misol: «Talaba reyting daftarchasi»</span><b>Tashqi:</b> daftarcha sahifasi — OTM, fakultet, yo'nalish, daftarcha raqami, talabaning F.I.Sh. va rasmi, o'quv yili, semestr, fan nomi va krediti, ball, o'qituvchi.<br><b>Konseptual:</b> Talaba, Yo'nalish, Fan, O'qituvchi, Baho jadvallari va ular orasidagi aloqalar.<br><b>Ichki:</b> tanlangan MBBT'dagi (masalan, PostgreSQL) fayllar va indekslar.</div>
<p><b>Mantiqiy va fizik tavsif.</b> Mantiqiy tavsif — ma'lumot foydalanuvchiga qanday ko'rinadi: jadvallar, ustun nomlari, tartib. Fizik tavsif — ma'lumot diskda qanday joylashgan: fayllar, bloklar, manzillar. Masalan, talabalar ro'yxati familiya bo'yicha alifbo tartibida ko'rinadi, diskda esa yozuvlar kiritilgan tartibda yotadi; ularni kerakli tartibda ko'rsatish — MBBT'ning ishi.</p>

<h3>5. Arxitektura pog'onalari: bir, ikki va uch pog'onali tizimlar</h3>
[[FIG_TIERS]]
<table class="t"><tr><th style="width:19%">Arxitektura</th><th style="width:33%">Tuzilishi</th><th style="width:28%">Misol</th><th>Qachon</th></tr>
<tr><td><b>1-pog'onali</b> (lokal)</td><td>dastur va MB bitta kompyuterda</td><td>telefon ilovasi + SQLite</td><td>bitta foydalanuvchi</td></tr>
<tr><td><b>2-pog'onali</b> (mijoz-server)</td><td>mijoz dastur ⇄ MB serveri, tarmoq orqali</td><td>pgAdmin ⇄ PostgreSQL; buxgalteriya dasturi</td><td>o'nlab foydalanuvchi, lokal tarmoq</td></tr>
<tr><td><b>3-pog'onali</b></td><td>mijoz (brauzer) ⇄ ilova serveri ⇄ MB serveri</td><td>LMS: brauzer ⇄ Moodle ⇄ MB</td><td>Internet, minglab foydalanuvchi</td></tr></table>
<p><b>Fayl-server va mijoz-server.</b> Eski fayl-server usulida MB fayllari umumiy serverda turadi, lekin ularni har bir kompyuterdagi dastur o'zi o'qiydi: kerakli fayllar (ko'pincha butunlay) tarmoq orqali uzatiladi va qayta ishlash o'sha kompyuterda bajariladi — tarmoq yuklanadi, bir vaqtda yozishda ziddiyatlar chiqadi. Mijoz-server usulida tarmoq orqali faqat so'rov va uning natijasi yuboriladi, qayta ishlashni MB serveri bajaradi.</p>
<div class="box warn"><span class="t">Chalkashtirmang</span><b>Uch sathli</b> arxitektura (tashqi — konseptual — ichki) — ma'lumotni qanday <i>ko'rish va tavsiflash</i> haqida. <b>Uch pog'onali</b> arxitektura (mijoz — ilova serveri — MB serveri) — tizim qismlari <i>qaysi kompyuterlarda</i> ishlashi haqida. Bular boshqa-boshqa tushunchalar.</div>

<h3>6. Modellashtirish bosqichlari: konseptual → mantiqiy → fizik</h3>
[[FIG_STAGES]]
<table class="t"><tr><th style="width:14%">Model</th><th style="width:15%">Boshqa nomi</th><th>Nimani tavsiflaydi</th><th style="width:20%">MBBT'ga bog'liqmi</th><th style="width:18%">Natija</th></tr>
<tr><td><b>Konseptual</b></td><td>infologik</td><td>predmet sohaning mohiyatlari va aloqalari — odam tushunadigan tilda</td><td>yo'q</td><td>ER-diagramma</td></tr>
<tr><td><b>Mantiqiy</b></td><td>datalogik</td><td>jadvallar, ustunlar, kalitlar (PK, FK)</td><td>ma'lumot modeliga (relyatsion) bog'liq</td><td>jadvallar ro'yxati</td></tr>
<tr><td><b>Fizik</b></td><td>—</td><td>aniq MBBT'dagi turlar, cheklovlar, indekslar, fayllar</td><td>ha</td><td><code>CREATE TABLE</code> skripti</td></tr></table>
<div class="box ex"><span class="t">Misol: bitta fakt uch bosqichda</span><b>Konseptual:</b> «Talaba guruhda o'qiydi» (Talaba N : 1 Guruh).<br><b>Mantiqiy:</b> Talaba(<u>talaba_id</u>, familiya, <i>guruh_id</i> → Guruh).<br><b>Fizik:</b> <code>talaba_id SERIAL PRIMARY KEY, familiya VARCHAR(50) NOT NULL, guruh_id INTEGER REFERENCES guruh</code>.</div>

<div class="box key"><span class="t">Xulosa</span><ul>
<li>MB'lar model, ma'lumot turi, saqlash joyi va murojaat usuli bo'yicha tasniflanadi.</li>
<li>Asosiy modellar: ierarxik (daraxt), tarmoq (graf), relyatsion (jadvallar); bugun asosiysi — relyatsion.</li>
<li>Uch sathli arxitektura (tashqi, konseptual, ichki) ma'lumotlar mustaqilligini ta'minlaydi.</li>
<li>Pog'onali arxitektura tizim qismlarining joylashuvi haqida: lokal, mijoz-server, uch pog'onali.</li>
<li>Loyihalash tartibi: konseptual (ER) → mantiqiy (jadvallar) → fizik (aniq MBBT).</li></ul></div>
<h4>Nazorat savollari</h4>
<ol class="q2">
<li>MB'lar qaysi belgilar bo'yicha tasniflanadi? Har biriga misol keltiring.</li>
<li>Ierarxik, tarmoq va relyatsion modellarning farqi nimada?</li>
<li>Faktografik va hujjatli MB'ni farqlang.</li>
<li>MBBT tarkibiga nimalar kiradi? MB administratori qanday ishlarni bajaradi?</li>
<li>Uch sathli arxitekturaning har bir sathini LMS misolida tushuntiring.</li>
<li>Mantiqiy va fizik mustaqillik nima?</li>
<li>Ikki va uch pog'onali arxitekturaning farqi nima? Fayl-server va mijoz-server-chi?</li>
<li>Konseptual, mantiqiy va fizik modellar nimasi bilan farq qiladi?</li></ol>

<h2 id="a" class="newpage">2-qism. Amaliy mashg'ulot: ER-diagramma loyihalash (draw.io)</h2>
<div class="goals">
  <div class="panel"><h4>Maqsad</h4><p style="margin:0">Predmet soha bo'yicha ER-diagramma (konseptual model) qurish va uni relyatsion (mantiqiy) hamda fizik modelga aylantirish.</p></div>
  <div class="panel"><h4>Nima kerak</h4><ul><li>brauzer: <code>app.diagrams.net</code> (draw.io), o'rnatish shart emas</li><li>variantingiz: jurnaldagi raqamingiz (2.7-bo'lim)</li></ul></div>
</div>

<h3>2.1. Loyihalash qadamlari</h3>
<ol class="steps">
<li><b>Predmet sohani 3–5 gapda tavsiflang:</b> kim, nima, qanday jarayon.</li>
<li><b>Mohiyatlarni toping</b> — tavsifdagi asosiy <b>otlar</b>: Abituriyent, Imtihon, Fakultet.</li>
<li><b>Har bir mohiyatning atributlarini</b> yozing.</li>
<li><b>Birlamchi kalit (PK)</b> tanlang — odatda sun'iy <code>…_id</code>.</li>
<li><b>Aloqalarni toping</b> — <b>fe'llar</b> (topshiradi, o'tkaziladi) — va kardinallikni aniqlang: 1:1, 1:N yoki M:N.</li>
<li><b>M:N aloqalarni</b> oraliq mohiyat bilan almashtiring.</li>
<li><b>Fizik model:</b> har bir ustunga tur va cheklov yozing.</li></ol>

<h3>2.2. ER-modelning elementlari</h3>
<div class="box def"><span class="t">Ta'riflar</span><b>Mohiyat</b> (entity) — ma'lumot saqlanadigan real yoki mavhum obyekt turi; nomi — birlik shakldagi ot: Talaba, Kitob, Buyurtma. <b>Atribut</b> — mohiyatning xususiyati. <b>Aloqa</b> (relationship) — mohiyatlar orasidagi bog'lanish; nomi — fe'l: Talaba guruhda <i>o'qiydi</i>.</div>
<table class="t"><tr><th style="width:21%">Atribut turi</th><th style="width:26%">Ma'nosi</th><th style="width:24%">Misol</th><th>Jadvalda</th></tr>
<tr><td>Oddiy</td><td>bo'linmaydi</td><td>familiya</td><td>bitta ustun</td></tr>
<tr><td>Tarkibiy</td><td>qismlarga bo'linadi</td><td>F.I.Sh. → familiya, ism, otasining ismi</td><td>har bir qism — alohida ustun</td></tr>
<tr><td>Ko'p qiymatli</td><td>bir nechta qiymat oladi</td><td>telefonlar</td><td>alohida jadval (Telefon)</td></tr>
<tr><td>Hosila</td><td>boshqasidan hisoblanadi</td><td>yosh ← tug'ilgan sana</td><td>saqlanmaydi, so'rovda hisoblanadi</td></tr>
<tr><td>Kalit</td><td>nusxani yagona aniqlaydi</td><td>talaba_id, pasport raqami</td><td><code>PRIMARY KEY</code> yoki <code>UNIQUE</code></td></tr></table>
<p><b>Kardinallik</b> — bir mohiyatning bitta nusxasiga ikkinchisining nechta nusxasi mos kelishi:</p>
<table class="t"><tr><th style="width:9%">Tur</th><th style="width:38%">Ma'nosi</th><th style="width:20%">Misol</th><th>Jadvalda qanday</th></tr>
<tr><td><b>1 : 1</b></td><td>A ning har bir nusxasiga B ning ko'pi bilan bittasi va aksincha</td><td>Fuqaro — Pasport</td><td>FK + <code>UNIQUE</code> istalgan tomonda</td></tr>
<tr><td><b>1 : N</b></td><td>A ning bitta nusxasiga B ning ko'p nusxasi; B ning nusxasiga A ning bittasi</td><td>Guruh — Talaba</td><td>FK «ko'p» tomonda: <code>talaba.guruh_id</code></td></tr>
<tr><td><b>N : 1</b></td><td>xuddi 1 : N, faqat teskari tomondan o'qiladi</td><td>Talaba — Guruh</td><td>xuddi 1 : N</td></tr>
<tr><td><b>M : N</b></td><td>ikkala tomonda ham ko'p</td><td>Talaba — Fan</td><td>oraliq jadval: <code>baho(talaba_id, fan_id)</code></td></tr></table>
<p><b>Majburiylik:</b> aloqa majburiy (har bir talaba albatta guruhga tegishli) yoki ixtiyoriy (yangi guruhda hali talaba bo'lmasligi mumkin) bo'ladi. Crow's foot belgilarida bu doiracha (○&nbsp;— «nol bo'lishi mumkin») va chiziqcha (|&nbsp;— «kamida bitta») bilan ko'rsatiladi.</p>

<h3>2.3. Belgilash usullari: Chen va crow's foot</h3>
[[FIG_NOTATION]]
<p><b>Chen usuli</b> (1976, Piter Chen): mohiyat — to'rtburchak, atribut — oval, aloqa — romb; LMS'dagi eski materiallarda shu usul ishlatilgan. <b>Crow's foot</b> («qarg'a oyog'i»): mohiyat — atributlari yozilgan jadval, aloqa — chiziq uchidagi belgilar; sanoatda va draw.io'da keng tarqalgan. Amaliyotda crow's foot'dan foydalanamiz; Chen usulida chizilgan ish ham qabul qilinadi.</p>

<h3>2.4. To'liq misol: «Qabul imtihonlari» predmet sohasi</h3>
<div class="box ex"><span class="t">1-qadam. Tavsif</span>Abituriyentlar universitetga qabul imtihonlarini topshiradi. Har bir imtihon bitta fakultet uchun o'tkaziladi va fan, sana hamda turga ega. Abituriyent bir nechta imtihon topshirishi mumkin, har bir imtihonni esa ko'p abituriyent topshiradi; har bir topshirish uchun ball qo'yiladi. Abituriyent haqida familiya, ism, otasining ismi, attestat raqami va sanasi saqlanadi.</div>
<p><b>2–6-qadamlar.</b> Mohiyatlar: <b>Abituriyent</b>, <b>Imtihon</b>, <b>Fakultet</b>. Aloqalar: Fakultet 1 : N Imtihon; Abituriyent M : N Imtihon («topshiradi»). M : N aloqa oraliq mohiyat <b>Natija</b> bilan almashtiriladi — ball shu yerda saqlanadi.</p>
[[FIG_IMTIHON]]
<p><b>Mantiqiy (relyatsion) model</b> — <u>tagiga chizilgan</u> ustun birlamchi kalit, <i>kursiv</i> ustun tashqi kalit:</p>
<ul style="column-count:2; column-gap:18px">
<li>Fakultet(<u>fakultet_id</u>, nomi)</li>
<li>Abituriyent(<u>abituriyent_id</u>, familiya, ism, otasining_ismi, attestat_raqami, attestat_sanasi)</li>
<li>Imtihon(<u>imtihon_id</u>, fan, sana, turi, <i>fakultet_id</i>)</li>
<li>Natija(<u><i>abituriyent_id</i>, <i>imtihon_id</i></u>, ball)</li></ul>
<p><b>7-qadam. Fizik model</b> (PostgreSQL uchun):</p>
<table class="t"><tr><th style="width:13%">Jadval</th><th style="width:18%">Ustun</th><th style="width:22%">Ma'nosi</th><th style="width:24%">Tur</th><th>Cheklov</th></tr>
<tr><td>fakultet</td><td>fakultet_id</td><td>fakultet raqami</td><td><code>SERIAL</code></td><td>PK</td></tr>
<tr><td></td><td>nomi</td><td>fakultet nomi</td><td><code>VARCHAR(100)</code></td><td>NOT NULL, UNIQUE</td></tr>
<tr><td>abituriyent</td><td>abituriyent_id</td><td>abituriyent raqami</td><td><code>SERIAL</code></td><td>PK</td></tr>
<tr><td></td><td>familiya, ism</td><td>familiyasi, ismi</td><td><code>VARCHAR(50)</code></td><td>NOT NULL</td></tr>
<tr><td></td><td>otasining_ismi</td><td>otasining ismi</td><td><code>VARCHAR(50)</code></td><td>—</td></tr>
<tr><td></td><td>attestat_raqami</td><td>attestat raqami</td><td><code>VARCHAR(20)</code></td><td>UNIQUE</td></tr>
<tr><td></td><td>attestat_sanasi</td><td>attestat berilgan sana</td><td><code>DATE</code></td><td>—</td></tr>
<tr><td>imtihon</td><td>imtihon_id</td><td>imtihon raqami</td><td><code>SERIAL</code></td><td>PK</td></tr>
<tr><td></td><td>fan, turi</td><td>fan nomi; yozma, test …</td><td><code>VARCHAR(50)</code>, <code>VARCHAR(20)</code></td><td>fan — NOT NULL</td></tr>
<tr><td></td><td>sana</td><td>imtihon sanasi</td><td><code>DATE</code></td><td>NOT NULL</td></tr>
<tr><td></td><td>fakultet_id</td><td>qaysi fakultet uchun</td><td><code>INTEGER</code></td><td>FK → fakultet</td></tr>
<tr><td>natija</td><td>abituriyent_id</td><td>kim topshirdi</td><td><code>INTEGER</code></td><td>PK, FK → abituriyent</td></tr>
<tr><td></td><td>imtihon_id</td><td>qaysi imtihon</td><td><code>INTEGER</code></td><td>PK, FK → imtihon</td></tr>
<tr><td></td><td>ball</td><td>to'plangan ball</td><td><code>NUMERIC(5,2)</code></td><td><code>CHECK (ball &gt;= 0)</code></td></tr></table>
<div class="box warn"><span class="t">Shu misoldagi tipik xatolar</span><ul>
<li>Natija jadvalida PK faqat <code>imtihon_id</code> bo'lsa, har bir imtihonga faqat bitta abituriyent ball olardi. To'g'risi — tarkibiy kalit <code>(abituriyent_id, imtihon_id)</code>.</li>
<li>Imtihon sanasini matn (<code>VARCHAR</code>) turida saqlash — sanalarni solishtirish va saralash buziladi. To'g'risi — <code>DATE</code>.</li>
<li>Attestat raqamini son turida saqlash — boshidagi nollar va harflar yo'qoladi. To'g'risi — <code>VARCHAR</code>.</li>
<li>Fakultet nomini har bir imtihonda matn bilan takrorlash — nomi o'zgarsa, hamma qatorni tuzatish kerak. To'g'risi — alohida Fakultet jadvali va FK.</li></ul></div>
<h4>Jadval va ustunlarni nomlash qoidalari</h4>
<ul>
<li>nom mazmunga mos bo'lsin: <code>abituriyent</code>, <code>attestat_sanasi</code>;</li>
<li>faqat lotin harflari, raqamlar va <code>_</code>; bo'sh joy, tinish belgisi va qavs ishlatmang, raqam bilan boshlamang;</li>
<li>kichik harf bilan yozing (PostgreSQL qo'shtirnoqsiz nomlarni kichik harfga aylantiradi);</li>
<li>bitta bazada bir xil nomli ikkita jadval bo'lmaydi; kalit ustun — <code>jadval_id</code> shaklida.</li></ul>

<h3>2.5. draw.io'da chizish</h3>
<ol class="steps">
<li><code>app.diagrams.net</code> → saqlash joyi: <b>Device</b> → <i>Create New Diagram</i> → <i>Blank Diagram</i>.</li>
<li>Chap panel pastida <b>+ More Shapes</b> → ✔ <b>Entity Relation</b> → <i>Apply</i>.</li>
<li><b>Table</b> shaklini sahifaga torting: sarlavhaga mohiyat nomini, qatorlarga atributlarni yozing — avval PK, keyin boshqalari, FK oxirida; har bir atribut yoniga turini yozing.</li>
<li>Aloqa: Entity Relation panelidagi chiziqni (masalan, <i>1 to many</i>) «1» jadvaldan «ko'p» jadvalga torting; chiziq uchlari jadvallarga yopishganini tekshiring.</li>
<li>Sahifa burchagiga variant raqami va familiyangizni yozing: «18 — Kutubxona · Karimov A.».</li>
<li><b>File → Save as</b> → <code>familiya_er.drawio</code>; <b>File → Export as → PNG</b> → <code>familiya_er.png</code>.</li></ol>
<p class="small">Muqobil: Lucidchart (<code>lucidchart.com</code>) — bepul tarifida hujjatlar va shakllar soni cheklangan.</p>

<h3>2.6. Tipik xatolar</h3>
<table class="t"><tr><th style="width:32%">Xato</th><th style="width:33%">Nega yomon</th><th>To'g'risi</th></tr>
<tr><td>PK yo'q yoki familiya PK qilingan</td><td>ikki Karimov bo'lishi mumkin</td><td>sun'iy <code>…_id</code> kalit</td></tr>
<tr><td>FK «1» tomonda (Guruh'da <code>talaba_id</code>)</td><td>guruhda faqat bitta talaba qoladi</td><td>FK «ko'p» tomonda: <code>talaba.guruh_id</code></td></tr>
<tr><td>M : N oraliq jadvalsiz</td><td>relyatsion bazada to'g'ridan-to'g'ri ifodalab bo'lmaydi</td><td>oraliq mohiyat (Baho, Buyurtma_tarkibi)</td></tr>
<tr><td>Bitta katakda bir nechta qiymat (telefonlar)</td><td>qidirish va o'zgartirish qiyin</td><td>alohida jadval yoki alohida qatorlar</td></tr>
<tr><td>Hosila atribut (yosh) saqlangan</td><td>har yili eskiradi</td><td>tug'ilgan sanani saqlang</td></tr>
<tr><td>Mohiyat — fe'l («Ro'yxatdan o'tkazish»)</td><td>bu jarayon, obyekt emas</td><td>ot: Ro'yxat, Bron, Buyurtma</td></tr>
<tr><td>Chiziq bor, lekin FK ustuni yo'q</td><td>jadvalga aylantirganda bog'lanish yo'qoladi</td><td>har bir 1 : N da «ko'p» jadvalga FK ustuni</td></tr></table>

<h3>2.7. Topshiriq</h3>
<p><b>Variant</b> — jurnaldagi raqamingiz; raqamingiz 30 dan katta bo'lsa, undan 30 ni ayiring (31 → 1, 45 → 15).</p>
[[VARIANTS]]
<div class="box key"><span class="t">2-amaliy mashg'ulot: talablar</span><ol>
<li>Variantingiz bo'yicha <b>ER-diagramma</b> chizing (crow's foot yoki Chen usulida): kamida <b>5 ta mohiyat</b>, har birida birlamchi kalit (PK), atributlar turlari bilan.</li>
<li>Kamida bitta <b>1 : N</b> va bitta <b>M : N</b> aloqa bo'lsin; M : N oraliq mohiyat orqali ko'rsatilsin.</li>
<li>Har bir 1 : N aloqada «ko'p» tomondagi jadvalda <b>tashqi kalit (FK)</b> ustuni bo'lsin — shunda diagramma bir vaqtda mantiqiy va fizik model ham bo'ladi.</li>
<li>Diagramma burchagida variant raqami va familiyangiz yozilsin.</li>
<li>Fayllar: <code>familiya_er.drawio</code> va <code>familiya_er.png</code>.</li></ol>
<p style="margin:5px 0 0">Tavsiya: diagramma ustiga predmet sohani 2–3 gapda o'zingiz tavsiflang. Topshirish tartibi, muddati va baholash — LMS'dagi topshiriqda. Boshqa talabanikidan ko'chirilgan ish va sun'iy intellekt yozgan matn-hisobot qabul qilinmaydi.</p></div>
<h4>Nazorat savollari</h4>
<ol class="q2"><li>Predmet soha nima? O'z variantingizdagi predmet sohani tavsiflang.</li>
<li>Mohiyat, atribut va aloqaga ta'rif bering.</li>
<li>Atributlarning qanday turlari bor? Ko'p qiymatli atribut jadvalda qanday ifodalanadi?</li>
<li>O'z variantingizdan 1 : 1, 1 : N va M : N aloqalarga misol keltiring.</li>
<li>M : N aloqa relyatsion modelda qanday ifodalanadi?</li>
<li>Chen va crow's foot belgilash usullarining farqi nimada?</li>
<li>Fizik modelda har bir ustun uchun nimalar ko'rsatiladi?</li></ol>

<h2 id="i">Ilovalar</h2>
<h3>A. Test: o'zingizni tekshiring</h3>
<div class="test"><ol>
<li>Kutubxonaning elektron katalogi (kitoblar haqidagi ma'lumotlar) qaysi turdagi MB? [[P1]]</li>
<li>Har bir yozuvi faqat bitta «otaga» ega bo'lgan model: [[P2]]</li>
<li>Butun bazaning mantiqiy tuzilmasini tavsiflaydigan sath: [[P3]]</li>
<li>Diskka yangi indeks qo'shilganda SQL so'rovlarning o'zgarmasligi — bu: [[P4]]</li>
<li>«Brauzer — Moodle — PostgreSQL» qaysi arxitektura? [[P5]]</li>
<li>ER-diagramma qaysi bosqichning natijasi? [[P6]]</li>
<li>Crow's foot belgilashida «qarg'a oyog'i» nimani bildiradi? [[P7]]</li>
<li>Talaba va Fan orasidagi M : N aloqa qanday ifodalanadi? [[P8]]</li>
</ol><p class="small">Javoblar qo'llanmaning eng oxirida.</p></div>

<h3>B. Lug'at</h3>
<table class="t lug"><tr><th style="width:31%">O'zbekcha</th><th style="width:37%">Ruscha</th><th>Inglizcha</th></tr>
<tr><td>faktografik / hujjatli MB</td><td>фактографическая / документальная БД</td><td>factual / document database</td></tr>
<tr><td>ierarxik, tarmoq, relyatsion model</td><td>иерархическая, сетевая, реляционная модель</td><td>hierarchical, network, relational model</td></tr>
<tr><td>uch sathli arxitektura</td><td>трёхуровневая архитектура ANSI/SPARC</td><td>three-level (ANSI/SPARC) architecture</td></tr>
<tr><td>tashqi / konseptual / ichki sath</td><td>внешний / концептуальный / внутренний уровень</td><td>external / conceptual / internal level</td></tr>
<tr><td>ma'lumotlar mustaqilligi</td><td>независимость данных</td><td>data independence</td></tr>
<tr><td>mijoz-server arxitekturasi</td><td>архитектура «клиент — сервер»</td><td>client–server architecture</td></tr>
<tr><td>konseptual (infologik) model</td><td>инфологическая модель</td><td>conceptual model</td></tr>
<tr><td>mantiqiy (datalogik) model</td><td>даталогическая модель</td><td>logical model</td></tr>
<tr><td>mohiyat / atribut / aloqa</td><td>сущность / атрибут / связь</td><td>entity / attribute / relationship</td></tr>
<tr><td>kardinallik</td><td>кардинальность (мощность связи)</td><td>cardinality</td></tr>
<tr><td>birlamchi / tashqi kalit</td><td>первичный / внешний ключ</td><td>primary / foreign key</td></tr></table>

<h3>C. Qo'shimcha o'qish</h3>
<ul><li>S. I. Zokirov, M. M. Sobirov. <i>Ma'lumotlar bazasi.</i> Darslik. Farg'ona: Fer-Teach, 2026.</li>
<li>M. M. Burxonova. <i>Ma'lumotlar bazasi.</i> O'quv qo'llanma. Farg'ona: Fer-Teach, 2025.</li>
<li>ER-diagrammalar haqida qisqa qo'llanma: <code>lucidchart.com/pages/er-diagrams</code> (inglizcha).</li>
<li>draw.io: <code>app.diagrams.net</code> → <i>Help</i> bo'limi.</li></ul>
<div class="ans">Test javoblari: 1 — B, 2 — C, 3 — B, 4 — B, 5 — C, 6 — A, 7 — B, 8 — C.</div>
"""

OPTS2 = {
    "P1": opts("A) hujjatli", "B) faktografik", "C) multimedia", "D) taqsimlangan"),
    "P2": opts("A) tarmoq", "B) relyatsion", "C) ierarxik", "D) NoSQL"),
    "P3": opts("A) tashqi", "B) konseptual", "C) ichki", "D) foydalanuvchi"),
    "P4": opts("A) mantiqiy mustaqillik", "B) fizik mustaqillik", "C) yaxlitlik", "D) tranzaksiya"),
    "P5": opts("A) 1-pog'onali", "B) 2-pog'onali", "C) 3-pog'onali", "D) fayl-server"),
    "P6": opts("A) konseptual", "B) fizik", "C) ichki", "D) tashqi"),
    "P7": opts("A) bitta", "B) ko'p", "C) majburiy", "D) kalit"),
    "P8": opts("A) Talaba jadvaliga fan_id qo'shiladi", "B) Fan jadvaliga talaba_id qo'shiladi",
               "C) oraliq jadval (talaba_id, fan_id)", "D) ifodalab bo'lmaydi"),
}


# ====================================================================
# Yig'ish
# ====================================================================
def build(name, title, footer, body, repl):
    for k, v in repl.items():
        body = body.replace(f"[[{k}]]", v)
    assert "[[" not in body, body[body.index("[["):body.index("[[") + 40]
    # sarlavha qatori — <thead>: keyingi betda takrorlanadi va bet oxirida yolg'iz qolmaydi
    body, n = re.subn(r'<table class="(t[^"]*)"><tr>(<th.*?)</tr>', r'<table class="\1"><thead><tr>\2</tr></thead><tbody>',
                      body, flags=re.S)
    assert n == body.count('<table class="t')
    body = body.replace("</table>", "</tbody></table>")
    html = (f'<!DOCTYPE html>\n<html lang="uz">\n<head>\n<meta charset="utf-8">\n<title>{title}</title>\n'
            f'<style>{CSS}</style>\n</head>\n<body>\n{DEFS}\n{body}\n</body>\n</html>\n')
    h = HERE / f"{name}.html"
    pdf = HERE / f"{name}.pdf"
    tmp = HERE / f"{name}.tmp.pdf"
    h.write_text(html, encoding="utf-8")
    subprocess.run([EDGE, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={tmp}", h.as_uri()], check=True, capture_output=True)
    doc = pymupdf.open(tmp)
    n = len(doc)
    for i, page in enumerate(doc, 1):
        W, H = page.rect.width, page.rect.height
        page.insert_text((42.5, H - 22), footer, fontsize=8, fontname="helv", color=(0.36, 0.39, 0.47))
        s = f"{i} / {n}"
        page.insert_text((W - 42.5 - pymupdf.get_text_length(s, "helv", 8), H - 22), s,
                         fontsize=8, fontname="helv", color=(0.36, 0.39, 0.47))
    doc.set_metadata({"title": title, "subject": "Ma'lumotlar bazasi fani, o'quv qo'llanma"})
    doc.save(pdf, garbage=3, deflate=True)
    doc.close()
    tmp.unlink()
    print(f"{pdf.name}: {n} bet, {pdf.stat().st_size // 1024} KB")


if __name__ == "__main__":
    build("1-dars_qollanma", "MB 1-dars: Ma'lumotlar bazasiga kirish. MBBT'ni o'rnatish",
          "Ma'lumotlar bazasi · 1-dars qo'llanmasi", DOC1,
          {"FIG_AT": fig_at(), "FIG_JADVAL": fig_jadval(), "FIG_MBBT": fig_mbbt(), **OPTS1})
    variants = '<ol class="cols3">' + "".join(f"<li>{v}</li>" for v in VARIANTS) + "</ol>"
    build("2-dars_qollanma", "MB 2-dars: MB arxitekturasi va modellashtirish. ER-diagramma",
          "Ma'lumotlar bazasi · 2-dars qo'llanmasi", DOC2,
          {"FIG_MODELS": fig_models(), "FIG_ANSI": fig_ansi(), "FIG_TIERS": fig_tiers(),
           "FIG_STAGES": fig_stages(), "FIG_NOTATION": fig_notation(), "FIG_IMTIHON": fig_imtihon(),
           "VARIANTS": variants, **OPTS2})
