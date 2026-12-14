# -*- coding: utf-8 -*-
"""KT 13-hafta: "13-Amaliyot ishi" metodik qo'llanmasi (DOCX -> PDF) va LMS matni.

Uslub 10-, 11-Amaliy.pdf dagidek: A4, Times New Roman 14, rasm va jadvallar, Consolas kod.
Ishlatish:  python -X utf8 KT/onlayn/make_amaliy13_pdf.py
Natija:     KT/13-dars/13-Amaliy.pdf, KT/13-dars/topshiriq.txt
"""
import re
import subprocess
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "KT" / "13-dars"
TMP = Path(sys.argv[1]) if len(sys.argv) > 1 else OUT_DIR
TMP.mkdir(parents=True, exist_ok=True)
DOCX = TMP / "13-Amaliy.docx"
PDF = OUT_DIR / "13-Amaliy.pdf"
TXT = OUT_DIR / "topshiriq.txt"


# ---------------------------------------------------------------- matn
def uz(s: str) -> str:
    """o' g' -> o‘ g‘, qolgan apostrof -> ’ ; `...` ichi o'zgarmaydi (backtick olib tashlanadi)."""
    parts = re.split(r"(`[^`]*`)", s)
    out = []
    for p in parts:
        if p.startswith("`") and p.endswith("`"):
            out.append(p[1:-1])
            continue
        p = re.sub(r"([oOgG])'", lambda m: m.group(1) + "\u2018", p)
        p = p.replace("'", "\u2019")
        out.append(p)
    return "".join(out)


TITLE = "13-Amaliyot ishi"
MAVZU = ("Kommutator va marshrutizatorni buyruqlar qatori orqali sozlash. "
         "Masofaviy boshqaruv (Telnet, SSH) va port xavfsizligi")

TOPSHIRIQ = [
    "Har bir talaba Cisco Packet Tracer'da 2911 marshrutizator, ikkita 2960 kommutator, to'rtta kompyuter "
    "va bitta noutbukdan iborat tarmoqni yig'ishi, qurilmalarga o'z familiyasi bilan nom berishi "
    "(hostname – Familiya-R1, Familiya-SW1, Familiya-SW2), IP manzillar rejasini tuzishi "
    "(LAN-1 – 192.168.N.0/26, LAN-2 – 192.168.N.64/26, N – jurnaldagi tartib raqami, masalan, "
    "7-talaba uchun 192.168.7.0/26 va 192.168.7.64/26; marshrutizator – .1 va .65, kommutatorlar – .2 va .66, "
    "kompyuterlar – .10, .11, .74, .75), uchala qurilmada konsol parolini (cisco), enable secret ni (class), "
    "service password-encryption ni va o'z F.I.Sh. yozilgan banner ni sozlashi, marshrutizator "
    "interfeyslarini, kommutatorlarning Vlan1 interfeysi va ip default-gateway ni faqat CLI orqali sozlab, "
    "kompyuterlardan ping bilan tekshirishi, show ip interface brief va show running-config buyruqlari "
    "natijasi bilan ko'rsatib o'tishi kerak.",
    "Har bir talaba uchala qurilmada SSH ni sozlashi (domen – familiya.uz, RSA kalit – 1024 bit, "
    "foydalanuvchi – o'z familiyasi kichik harflarda, paroli – cisco123, login local, transport input ssh, "
    "ip ssh version 2), PC2 dan Familiya-SW1 ga ssh -l buyrug'i bilan ulanishi, Familiya-SW1 ning "
    "FastEthernet0/1 va 0/2 portlarida port xavfsizligini (maximum 1, sticky, violation shutdown) sozlab, "
    "Fa0/1 ga begona noutbukni ulash orqali portning o'chishini show port-security interface fa0/1 "
    "buyrug'i bilan tekshirishi, sozlamalarni copy running-config startup-config bilan saqlashi va "
    "natijasi bilan ko'rsatib o'tishi kerak.",
]
TOPSHIRILADI = (
    "Topshiriladi: bitta ZIP arxiv (Familiya_13-amaliy.zip) – ichida Familiya_13-amaliy.pkt fayli va "
    "4 ta skrinshot: butun topologiya; PC2 dan Familiya-SW1 ga SSH orqali ulanish va show ip interface brief; "
    "Familiya-R1 da show running-config (hostname, enable secret, username, line vty qismlari); "
    "Familiya-SW1 da show port-security interface fa0/1 (Secure-shutdown). Parollarni (cisco, class, "
    "cisco123) o'zgartirmang – o'qituvchi faylni ochib tekshiradi. Muddat: 17-dekabr, 23:59."
)


# ---------------------------------------------------------------- rasmlar
BLUE, BLUE_F = "#2E75B6", "#DDEBF7"
GREEN, GREEN_F = "#548235", "#E2EFDA"
ORANGE, ORANGE_F = "#C55A11", "#FBE5D6"
RED = "#C00000"
GRAY = "#595959"


def box(ax, x, y, w, h, text, ec=BLUE, fc=BLUE_F, size=9, bold=False, ls="-"):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                ec=ec, fc=fc, lw=1.3, ls=ls))
    ax.text(x, y, text, ha="center", va="center", fontsize=size, family="DejaVu Sans",
            weight="bold" if bold else "normal", color="#1F1F1F", linespacing=1.25)


def arrow(ax, p, q, text="", color=GRAY, rad=0.0, size=8.5, off=(0, 0), style="-|>", lw=1.2, ls="-"):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=11, color=color, lw=lw, ls=ls,
                                 connectionstyle=f"arc3,rad={rad}", shrinkA=2, shrinkB=2))
    if text:
        ax.text((p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1], text, ha="center", va="center",
                fontsize=size, color=color, family="DejaVu Sans Mono")


def fig_modes(path):
    fig, ax = plt.subplots(figsize=(7.2, 2.7), dpi=200)
    ax.set_xlim(0, 10.2); ax.set_ylim(0.2, 4.1); ax.axis("off")
    xs, w, y0 = [1.1, 3.75, 6.4, 9.05], 1.95, 2.6
    labels = ["Switch>\nfoydalanuvchi\nrejimi", "Switch#\nimtiyozli\nrejim", "Switch(config)#\nglobal\nsozlash",
              "(config-if)#\n(config-line)#\ninterfeys, liniya"]
    for x, s in zip(xs, labels):
        box(ax, x, y0, w, 1.1, s, size=8.4)
    for i, s in enumerate(["enable", "configure terminal", "interface … / line …"]):
        a, b = xs[i] + w / 2, xs[i + 1] - w / 2
        arrow(ax, (a, y0 + 0.25), (b, y0 + 0.25), color=BLUE)
        ax.text((xs[i] + xs[i + 1]) / 2, y0 + 0.88, s, ha="center", fontsize=8, color=BLUE,
                family="DejaVu Sans Mono")
    for i, s in enumerate(["disable", "exit", "exit"]):
        a, b = xs[i + 1] - w / 2, xs[i] + w / 2
        arrow(ax, (a, y0 - 0.25), (b, y0 - 0.25), color=GRAY)
        ax.text((xs[i] + xs[i + 1]) / 2, y0 - 0.85, s, ha="center", fontsize=8, color=GRAY,
                family="DejaVu Sans Mono")
    arrow(ax, (9.05, y0 - 0.58), (3.75, y0 - 0.58), color=ORANGE, rad=-0.22)
    ax.text(6.4, 0.45, "end yoki Ctrl+Z — to‘g‘ri imtiyozli rejimga", ha="center", fontsize=8.3,
            color=ORANGE, family="DejaVu Sans")
    fig.savefig(path, bbox_inches="tight", facecolor="white"); plt.close(fig)


def fig_telnet_ssh(path):
    fig, ax = plt.subplots(figsize=(7.2, 3.3), dpi=200)
    ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.axis("off")
    for y, name, pkt, ec, fc, seen, scol in [
            (3.85, "Telnet (TCP 23)", "Password: cisco", RED, "#FDECEA", "parolni o‘qidi: cisco", RED),
            (1.45, "SSH (TCP 22)", "7f 3a 91 c2 0b e4 5d …", GREEN, GREEN_F, "tushunarsiz baytlar", GREEN)]:
        ax.text(0.05, y + 0.78, name, fontsize=9.5, weight="bold", color=ec, family="DejaVu Sans")
        box(ax, 0.95, y, 1.5, 0.8, "PC0\n192.168.10.10", size=8.3)
        box(ax, 9.0, y, 1.6, 0.8, "R1\n192.168.10.1", size=8.3)
        arrow(ax, (1.72, y), (8.18, y), color=GRAY, lw=1.0)
        box(ax, 5.0, y + 0.02, 2.9, 0.5, pkt, ec=ec, fc=fc, size=8.3)
        box(ax, 5.0, y - 1.02, 2.0, 0.56, "Tinglovchi", ec=GRAY, fc="#F2F2F2", size=8.3, ls="--")
        arrow(ax, (5.0, y - 0.25), (5.0, y - 0.72), color=GRAY, lw=0.9, ls=":")
        ax.text(6.15, y - 1.02, seen, fontsize=8.3, color=scol, va="center", family="DejaVu Sans")
    fig.savefig(path, bbox_inches="tight", facecolor="white"); plt.close(fig)


def fig_topology(path):
    fig, ax = plt.subplots(figsize=(7.4, 4.5), dpi=200)
    ax.set_xlim(0, 10); ax.set_ylim(0, 6.2); ax.axis("off")
    ax.add_patch(FancyBboxPatch((0.1, 0.1), 4.85, 4.15, boxstyle="round,pad=0,rounding_size=0.15",
                                ec="#BDD7EE", fc="#F3F8FD", lw=1))
    ax.add_patch(FancyBboxPatch((5.05, 0.1), 4.85, 4.15, boxstyle="round,pad=0,rounding_size=0.15",
                                ec="#C5E0B4", fc="#F5FAF1", lw=1))
    ax.text(0.25, 4.0, "LAN-1: 192.168.10.0/26", fontsize=8.5, color=BLUE, style="italic")
    ax.text(5.2, 4.0, "LAN-2: 192.168.10.64/26", fontsize=8.5, color=GREEN, style="italic")
    box(ax, 5.0, 5.45, 3.3, 0.95, "R1 (2911)\nG0/0: 192.168.10.1   G0/1: 192.168.10.65", size=8.3, bold=False)
    box(ax, 2.5, 3.05, 2.5, 0.8, "SW1 (2960)\nVlan1: 192.168.10.2", size=8.3)
    box(ax, 7.5, 3.05, 2.5, 0.8, "SW2 (2960)\nVlan1: 192.168.10.66", size=8.3)
    ax.plot([4.1, 2.5], [5.0, 3.45], color="#404040", lw=1.2)
    ax.plot([5.9, 7.5], [5.0, 3.45], color="#404040", lw=1.2)
    ax.text(2.55, 4.35, "G0/0 — Gig0/1", fontsize=7.6, color=GRAY)
    ax.text(6.5, 4.35, "G0/1 — Gig0/1", fontsize=7.6, color=GRAY)
    pcs = [(0.9, "PC0\n192.168.10.10", "Fa0/1", BLUE, BLUE_F), (2.45, "PC1\n192.168.10.11", "Fa0/2", BLUE, BLUE_F),
           (6.5, "PC2\n192.168.10.74", "Fa0/1", BLUE, BLUE_F), (8.55, "PC3\n192.168.10.75", "Fa0/2", BLUE, BLUE_F)]
    for x, t, port, ec, fc in pcs:
        sx = 2.5 if x < 5 else 7.5
        ax.plot([sx + (x - sx) * 0.25, x], [2.65, 1.45], color="#404040", lw=1.1)
        ax.text((sx + x) / 2 + (0.18 if x > sx else -0.42), 2.05, port, fontsize=7.6, color=GRAY)
        box(ax, x, 1.05, 1.45, 0.78, t, ec=ec, fc=fc, size=8)
    box(ax, 4.1, 1.05, 1.45, 0.78, "Laptop0\n192.168.10.20", ec=ORANGE, fc=ORANGE_F, size=8, ls="--")
    ax.plot([4.1, 3.05], [1.45, 2.65], color=ORANGE, lw=1.1, ls="--")
    ax.text(3.62, 2.12, "begona: sinovda\nFa0/1 ga ulanadi", fontsize=7.2, color=ORANGE, linespacing=1.1)
    ax.text(5.0, 0.28, "maska 255.255.255.192; SW1 Fa0/1, Fa0/2 — port security", ha="center", fontsize=7.8,
            color=GRAY)
    fig.savefig(path, bbox_inches="tight", facecolor="white"); plt.close(fig)


# ---------------------------------------------------------------- hujjat
doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
sec.left_margin, sec.right_margin = Cm(3.0), Cm(1.5)
sec.top_margin, sec.bottom_margin = Cm(2.0), Cm(2.0)

st = doc.styles["Normal"]
st.font.name = "Times New Roman"
st.font.size = Pt(14)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
pf = st.paragraph_format
pf.space_before = Pt(0); pf.space_after = Pt(0); pf.line_spacing = 1.0


def _font(run, name):
    run.font.name = name
    rpr = run._element.get_or_add_rPr()
    rpr.get_or_add_rFonts().set(qn("w:eastAsia"), name)
    rpr.get_or_add_rFonts().set(qn("w:cs"), name)


def para(text="", bold=False, italic=False, align="j", indent=True, size=14, label=None, keep=False):
    p = doc.add_paragraph()
    p.alignment = {"j": WD_ALIGN_PARAGRAPH.JUSTIFY, "c": WD_ALIGN_PARAGRAPH.CENTER,
                   "l": WD_ALIGN_PARAGRAPH.LEFT}[align]
    if indent:
        p.paragraph_format.first_line_indent = Cm(1.25)
    if keep:
        p.paragraph_format.keep_with_next = True
    if label:
        r = p.add_run(uz(label)); r.bold = True; r.italic = True; r.font.size = Pt(size)
        if text:
            p.add_run(" ")
    if text:
        r = p.add_run(uz(text)); r.bold = bold; r.italic = italic; r.font.size = Pt(size)
    return p


def code(lines):
    for i, line in enumerate(lines):
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.75)
        p.paragraph_format.keep_with_next = i < len(lines) - 1 and len(lines) <= 22
        r = p.add_run(line if line else " ")
        _font(r, "Consolas"); r.font.size = Pt(10)


def caption(text, before=False):
    p = para(text, italic=True, align="c", indent=False, size=12, keep=before)
    if not before:
        p.paragraph_format.space_after = Pt(6)
    return p


def table(title, rows, widths):
    caption(title, before=True)
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = "Table Grid"
    for k, row in enumerate(t.rows):          # jadval bo'linmasin
        tr = row._tr.get_or_add_trPr()
        cs = tr.makeelement(qn("w:cantSplit"), {}); tr.append(cs)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.cell(i, j)
            c.width = Cm(widths[j])
            c.text = ""
            p = c.paragraphs[0]
            r = p.add_run(uz(val)); r.font.size = Pt(12); r.bold = (i == 0)
            p.paragraph_format.keep_with_next = i < len(rows) - 1
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def picture(path, width_cm, title):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(path), width=Cm(width_cm))
    caption(title)


def step(text):
    para(text, bold=True, keep=True)


img1, img2, img3 = TMP / "rasm1.png", TMP / "rasm2.png", TMP / "rasm3.png"
fig_modes(img1); fig_telnet_ssh(img2); fig_topology(img3)

para(TITLE, bold=True, align="c", indent=False)
para("Mavzu: " + MAVZU, bold=True, align="c", indent=False)
para("Cisco IOS buyruqlar qatori interfeysi (CLI) rejimlarini, tarmoq qurilmalariga kirishni parollar bilan "
     "himoyalash usullarini, Telnet va SSH protokollarining farqini hamda kommutator portlarida xavfsizlik "
     "mexanizmini o'rganish, Cisco Packet Tracer dasturida kommutator va marshrutizatorni faqat buyruqlar "
     "orqali sozlash, ularga SSH orqali masofadan ulanish va begona qurilma ulanganda portni avtomatik "
     "o'chirish bo'yicha ko'nikmaga ega bo'lish.", label="Ishdan maqsad:")
para("ikki lokal tarmoq uchun IP manzillar rejasini tuzish, Cisco Packet Tracer'da marshrutizator, ikki "
     "kommutator, to'rt kompyuter va noutbukdan iborat tarmoqni yig'ish, qurilmalarga nom, parollar va "
     "ogohlantirish xabarini o'rnatish, marshrutizator interfeyslarini va kommutatorlarning boshqaruv manzilini "
     "sozlash, Telnet va SSH orqali masofadan ulanishni tekshirish, kommutator portida port xavfsizligini "
     "sozlab, uni begona qurilma ulash orqali sinash.", label="Masalani qo'yilishi:")
para("", label="Uslubiy ko'rsatmalar:")
para("Cisco kommutatorlari va marshrutizatorlari IOS (Internetwork Operating System) operatsion tizimi bilan "
     "ishlaydi. Ularning ekrani yo'q: administrator qurilmani buyruqlar qatori interfeysi – CLI (Command Line "
     "Interface) orqali boshqaradi. Yangi qurilmaga birinchi marta konsol kabeli orqali ulaniladi: kabelning "
     "bir uchi qurilmaning Console portiga, ikkinchisi kompyuterga ulanadi va terminal dasturi (masalan, PuTTY) "
     "ochiladi. Cisco Packet Tracer'da qurilmaning CLI yorlig'i shu ulanish vazifasini bajaradi. Config "
     "yorlig'idagi oyna faqat Packet Tracer'ning qulayligi: haqiqiy qurilmada bunday oyna yo'q.")
para("CLI bir necha rejimdan iborat va har bir rejimda faqat o'ziga tegishli buyruqlar ishlaydi (1-jadval, "
     "1-rasm). Qaysi rejimda turganingizni buyruqlar qatori boshidagi taklifnoma (prompt) ko'rsatadi. `exit` "
     "buyrug'i bir pog'ona orqaga, `end` buyrug'i (yoki Ctrl+Z) to'g'ridan-to'g'ri imtiyozli rejimga "
     "qaytaradi. Sozlash rejimida turib `show` buyrug'ini bajarish uchun uning oldiga `do` so'zi qo'shiladi: "
     "`do show running-config`.")
table("1-jadval. CLI rejimlari", [
    ["Rejim", "Taklifnoma", "Qanday kiriladi", "Vazifasi"],
    ["Foydalanuvchi (User EXEC)", "Switch>", "qurilmaga ulanganda", "holatni ko'rish, ping"],
    ["Imtiyozli (Privileged EXEC)", "Switch#", "enable", "barcha show buyruqlari, saqlash, qayta yuklash"],
    ["Global sozlash", "Switch(config)#", "configure terminal", "qurilma nomi, parollar, banner"],
    ["Interfeysni sozlash", "Switch(config-if)#", "interface g0/0", "port manzili, yoqish va o'chirish"],
    ["Liniyani sozlash", "Switch(config-line)#", "line console 0, line vty 0 15", "kirish paroli va usuli"],
], [3.6, 3.7, 4.0, 5.0])
picture(img1, 15.0, "1-rasm. CLI rejimlari va ular orasida o'tish")
para("CLI'da ishlashni osonlashtiradigan imkoniyatlar: `?` – shu joyda yozish mumkin bo'lgan buyruqlar "
     "ro'yxati; Tab – buyruqni to'ldirish; qisqartmalar (`conf t` – `configure terminal`, `sh ip int br` – "
     "`show ip interface brief`); yuqori strelka – oldingi buyruq. Xato yozilgan buyruqqa qurilma "
     "`% Invalid input detected at '^' marker.` xabarini, chala buyruqqa `% Incomplete command.` xabarini "
     "beradi. Notanish so'zni IOS kompyuter nomi deb hisoblab, DNS orqali qidiradi va bir necha soniya kutadi "
     "(Translating...). Buning oldini `no ip domain-lookup` buyrug'i oladi.")
para("Qurilmaga kirishning uch yo'li alohida himoyalanadi: konsol porti (`line console 0`), masofaviy virtual "
     "liniyalar (`line vty 0 15` – kommutatorda 16 ta, marshrutizatorda odatda `line vty 0 4` sozlanadi) va "
     "imtiyozli rejim (`enable secret`). Liniyada parol `password` buyrug'i bilan yoziladi, `login` buyrug'i esa "
     "kirishda parol so'rashni yoqadi: `login` yozilmasa, parol so'ralmaydi. `login local` buyrug'i parolni "
     "qurilmadagi foydalanuvchilar ro'yxatidan (`username … secret …`) tekshiradi.")
para("`enable password` buyrug'i parolni konfiguratsiyada ochiq saqlaydi, `enable secret` esa MD5 xesh "
     "ko'rinishida (5-tur). Ikkalasi ham berilgan bo'lsa, `enable secret` ishlatiladi. `service "
     "password-encryption` buyrug'i konfiguratsiyadagi barcha ochiq parollarni 7-tur shifrga o'tkazadi "
     "(`password 7 0822455D0A16`). 7-tur qaytariladigan kuchsiz shifr bo'lib, faqat ekranga qaragan begona "
     "ko'zdan himoya qiladi. `banner motd` buyrug'i qurilmaga kirishdan oldin chiqadigan ogohlantirish xabarini "
     "o'rnatadi.")
para("Qurilma konfiguratsiyasi ikki joyda saqlanadi: running-config – operativ xotirada, hozir ishlab turgan "
     "sozlamalar; startup-config – NVRAM xotirada, qurilma yoqilganda yuklanadigan sozlamalar. Kiritilgan har "
     "bir buyruq darhol running-config'ga yoziladi, lekin qurilma qayta yuklansa, yo'qoladi. Saqlash uchun "
     "`copy running-config startup-config` (qisqasi – `write memory`) buyrug'i bajariladi.")
para("Marshrutizator interfeyslari dastlab o'chirilgan (administratively down) bo'ladi va `no shutdown` "
     "buyrug'i bilan yoqiladi; kommutator portlari esa dastlab yoqilgan. Kommutator kadrlarni MAC manzillar "
     "bo'yicha uzatadi va ishlashi uchun IP manzil talab qilmaydi. Kommutatorni masofadan boshqarish (Telnet, "
     "SSH, ping) uchun unga virtual interfeys – SVI (`interface vlan 1`) orqali IP manzil beriladi, boshqa "
     "tarmoqlar bilan aloqa uchun esa `ip default-gateway` buyrug'i bilan shlyuz ko'rsatiladi.")
para("Telnet (TCP 23-port) va SSH (TCP 22-port) – qurilmani tarmoq orqali boshqarish protokollari. Telnet "
     "barcha ma'lumotni, jumladan parolni, ochiq matn ko'rinishida uzatadi: trafikni tinglagan har kim parolni "
     "o'qiy oladi (2-rasm). SSH esa seansni shifrlaydi va foydalanuvchini nomi hamda paroli bilan tekshiradi "
     "(2-jadval). Shu sababli amalda tarmoq qurilmalari faqat SSH orqali boshqariladi.")
picture(img2, 15.0, "2-rasm. Telnet va SSH orqali uzatilgan parolni tinglovchi qanday ko'radi")
table("2-jadval. Telnet va SSH", [
    ["Belgi", "Telnet", "SSH"],
    ["Port", "TCP 23", "TCP 22"],
    ["Ma'lumot uzatish", "ochiq matn", "shifrlangan"],
    ["Tekshiruv", "parol", "foydalanuvchi nomi va parol"],
    ["Cisco'da sozlash", "line vty: password, login", "hostname, ip domain-name, RSA kalit, username, login local"],
    ["Qo'llanilishi", "faqat o'quv laboratoriyasida", "amaldagi barcha tarmoqlarda"],
], [3.6, 5.2, 7.5])
para("Cisco qurilmasida SSH'ni yoqish uchun qurilmaga standartdan farqli nom (`hostname`) beriladi, domen "
     "nomi ko'rsatiladi (`ip domain-name`), RSA kalitlari juftligi yaratiladi (`crypto key generate rsa`; SSH "
     "2-versiyasi uchun kalit uzunligi kamida 768 bit, odatda 1024 yoki 2048 bit), lokal foydalanuvchi "
     "qo'shiladi (`username`), vty liniyalarida `login local` va `transport input ssh` buyruqlari beriladi. "
     "Kalit nomi qurilma nomi va domendan hosil bo'ladi, masalan, R1.fstu.uz.")
para("Kommutator portiga ulangan har qanday qurilma avtomatik ravishda tarmoqqa kiradi. Port xavfsizligi "
     "(port security) portga ulanishi mumkin bo'lgan MAC manzillar sonini va ro'yxatini cheklaydi. Ruxsat "
     "etilgan MAC manzillar qo'lda (static), avtomatik (dynamic) yoki avtomatik o'rganilib konfiguratsiyaga "
     "yoziladigan usulda (sticky) belgilanadi. Ruxsat etilmagan qurilma ulanganda kommutator 3-jadvaldagi uch "
     "rejimdan biri bo'yicha harakat qiladi. Port xavfsizligi faqat access rejimidagi portda yoqiladi "
     "(`switchport mode access`), aks holda kommutator `Command rejected: … is a dynamic port.` xabarini "
     "beradi.")
table("3-jadval. Port xavfsizligi buzilgandagi rejimlar", [
    ["Rejim", "Begona kadrlar", "Port holati", "Xabar va hisoblagich"],
    ["protect", "tashlab yuboriladi", "ishlayveradi", "yo'q"],
    ["restrict", "tashlab yuboriladi", "ishlayveradi", "bor"],
    ["shutdown (standart)", "–", "o'chadi (err-disabled)", "bor"],
], [4.0, 4.0, 4.6, 3.7])
para("shutdown rejimida o'chgan port begona qurilma uzilgandan keyin administrator tomonidan qayta yoqiladi: "
     "interfeysda avval `shutdown`, keyin `no shutdown` buyrug'i beriladi.")
para("Parollar, SSH va port xavfsizligi sozlangan tarmoq misolini ko'rib chiqamiz (N = 10).")

step("1) IP manzillar rejasi")
para("LAN-1 tarmog'i 192.168.10.0/26: R1 – .1, SW1 – .2, PC0 – .10, PC1 – .11, sinov noutbuki – .20. "
     "LAN-2 tarmog'i 192.168.10.64/26: R1 – .65, SW2 – .66, PC2 – .74, PC3 – .75. Tarmoq niqobi "
     "255.255.255.192 (4-jadval, 3-rasm).")
table("4-jadval. IP manzillar rejasi", [
    ["Qurilma", "Interfeys", "IP manzil", "Tarmoq niqobi", "Standart shlyuz"],
    ["R1", "G0/0", "192.168.10.1", "255.255.255.192", "–"],
    ["R1", "G0/1", "192.168.10.65", "255.255.255.192", "–"],
    ["SW1", "Vlan1", "192.168.10.2", "255.255.255.192", "192.168.10.1"],
    ["SW2", "Vlan1", "192.168.10.66", "255.255.255.192", "192.168.10.65"],
    ["PC0, PC1", "Fa0", "192.168.10.10, .11", "255.255.255.192", "192.168.10.1"],
    ["PC2, PC3", "Fa0", "192.168.10.74, .75", "255.255.255.192", "192.168.10.65"],
    ["Laptop0", "Fa0", "192.168.10.20", "255.255.255.192", "192.168.10.1"],
], [2.4, 2.2, 4.0, 3.9, 3.8])
picture(img3, 15.5, "3-rasm. Loyiha topologiyasi")

step("2) Tarmoqni yig'ish")
para("Ish maydoniga 2911 marshrutizatorni (R1), ikkita 2960 kommutatorni (SW1, SW2), to'rtta PC-PT va bitta "
     "Laptop-PT qurilmasini qo'ying. Copper Straight-Through kabeli bilan R1 ning GigabitEthernet0/0 portini SW1 "
     "ning GigabitEthernet0/1 portiga, R1 ning GigabitEthernet0/1 portini SW2 ning GigabitEthernet0/1 portiga, "
     "PC0 va PC1 ni SW1 ning FastEthernet0/1–0/2 portlariga, PC2 va PC3 ni SW2 ning FastEthernet0/1–0/2 "
     "portlariga ulang. Noutbukni hozircha ulamang. Kompyuterlarga 4-jadval bo'yicha Desktop → IP Configuration "
     "orqali statik manzil bering. Marshrutizator va kommutatorlarning Config yorlig'idan foydalanmang – ular "
     "faqat CLI orqali sozlanadi.")

step("3) Kommutatorni dastlabki sozlash")
para("SW1 ni bosing → CLI → Enter:", keep=True)
code(["Switch>enable",
      "Switch#configure terminal",
      "Switch(config)#hostname SW1",
      "SW1(config)#no ip domain-lookup",
      "SW1(config)#line console 0",
      "SW1(config-line)#password cisco",
      "SW1(config-line)#login",
      "SW1(config-line)#exit",
      "SW1(config)#enable secret class",
      "SW1(config)#service password-encryption",
      "SW1(config)#banner motd #Faqat ruxsat etilganlar uchun!#",
      "SW1(config)#end",
      "SW1#copy running-config startup-config",
      "Destination filename [startup-config]?",
      "Building configuration...",
      "[OK]"])
para("Konfiguratsiyada parollar endi ochiq ko'rinmaydi (natijadan parcha):", keep=True)
code(["SW1#show running-config",
      "...",
      "enable secret 5 $1$mERr$9cTjUIEqNGurQiFU.ZeCi1",
      "...",
      "line con 0",
      " password 7 0822455D0A16",
      " login"])
para("`exit` buyrug'idan keyin Enter bosilsa, qurilma ogohlantirish xabarini chiqarib, parol so'raydi. SW2 ham "
     "xuddi shu tartibda sozlanadi (`hostname SW2`).")

step("4) Marshrutizatorni sozlash")
para("R1 ni bosing → CLI. Initial configuration dialog savoliga no deb javob bering:", keep=True)
code(["Router>enable",
      "Router#configure terminal",
      "Router(config)#hostname R1",
      "R1(config)#no ip domain-lookup",
      "R1(config)#interface GigabitEthernet0/0",
      "R1(config-if)#ip address 192.168.10.1 255.255.255.192",
      "R1(config-if)#no shutdown",
      "R1(config-if)#interface GigabitEthernet0/1",
      "R1(config-if)#ip address 192.168.10.65 255.255.255.192",
      "R1(config-if)#no shutdown",
      "R1(config-if)#end"])
para("Konsol paroli, enable secret, parollarni shifrlash va banner kommutatordagidek beriladi. Interfeyslar "
     "holatini tekshiring (natijadan parcha):", keep=True)
code(["R1#show ip interface brief",
      "Interface              IP-Address      OK? Method Status                Protocol",
      "GigabitEthernet0/0     192.168.10.1    YES manual up                    up",
      "GigabitEthernet0/1     192.168.10.65   YES manual up                    up",
      "..."])

step("5) Kommutatorga boshqaruv manzili berish")
code(["SW1(config)#interface vlan 1",
      "SW1(config-if)#ip address 192.168.10.2 255.255.255.192",
      "SW1(config-if)#no shutdown",
      "SW1(config-if)#exit",
      "SW1(config)#ip default-gateway 192.168.10.1"])
para("SW2 da manzil 192.168.10.66, shlyuz 192.168.10.65. PC2 dan SW1 ga ping yuboring (natijadan parcha):",
     keep=True)
code(["C:\\>ping 192.168.10.2",
      "Reply from 192.168.10.2: bytes=32 time<1ms TTL=254"])
para("TTL=254 javob bitta marshrutizatordan o'tib kelganini ko'rsatadi. `ip default-gateway` berilmasa, "
     "kommutatorga faqat o'z tarmog'idagi kompyuterlardan ping o'tadi.")

step("6) Telnet orqali ulanish")
code(["SW1(config)#line vty 0 15",
      "SW1(config-line)#password cisco",
      "SW1(config-line)#login",
      "SW1(config-line)#end"])
para("PC0 → Desktop → Command Prompt (natijadan parcha):", keep=True)
code(["C:\\>telnet 192.168.10.2",
      "Trying 192.168.10.2 ...Open",
      "...",
      "User Access Verification",
      "",
      "Password:",
      "SW1>enable",
      "Password:",
      "SW1#"])
para("vty liniyalarida parol bo'lmasa, ulanish `Password required, but none set` xabari bilan uziladi; "
     "enable secret berilmagan bo'lsa, masofadan imtiyozli rejimga o'tib bo'lmaydi (`% No password set.`).")

step("7) SSH ni sozlash")
code(["R1(config)#ip domain-name fstu.uz",
      "R1(config)#crypto key generate rsa general-keys modulus 1024",
      "The name for the keys will be: R1.fstu.uz",
      "",
      "% The key modulus size is 1024 bits",
      "% Generating 1024 bit RSA keys, keys will be non-exportable...[OK]",
      "%SSH-5-ENABLED: SSH 1.99 has been enabled",
      "R1(config)#username admin secret cisco123",
      "R1(config)#line vty 0 4",
      "R1(config-line)#login local",
      "R1(config-line)#transport input ssh",
      "R1(config-line)#exit",
      "R1(config)#ip ssh version 2"])
para("PC0 dan SSH orqali ulaning (natijadan parcha):", keep=True)
code(["C:\\>ssh -l admin 192.168.10.1",
      "",
      "Password:",
      "",
      "R1>enable",
      "Password:",
      "R1#"])
para("`-l` kalitidan keyin foydalanuvchi nomi yoziladi. `transport input ssh` buyrug'idan keyin R1 ga Telnet "
     "orqali ulanib bo'lmaydi. SSH holatini `show ip ssh` buyrug'i ko'rsatadi (`SSH Enabled - version 2.0`). "
     "Kommutatorlarda SSH xuddi shunday sozlanadi, faqat liniyalar `line vty 0 15`.")

step("8) Port xavfsizligini sozlash")
code(["SW1(config)#interface FastEthernet0/1",
      "SW1(config-if)#switchport mode access",
      "SW1(config-if)#switchport port-security",
      "SW1(config-if)#switchport port-security maximum 1",
      "SW1(config-if)#switchport port-security mac-address sticky",
      "SW1(config-if)#switchport port-security violation shutdown",
      "SW1(config-if)#end"])
para("PC0 dan `ping 192.168.10.1` buyrug'ini bajaring – kommutator PC0 ning MAC manzilini eslab qoladi va "
     "konfiguratsiyaga yozadi (natijadan parcha, MAC manzil sizda boshqacha bo'ladi):", keep=True)
code(["SW1#show running-config",
      "...",
      "interface FastEthernet0/1",
      " switchport mode access",
      " switchport port-security",
      " switchport port-security mac-address sticky",
      " switchport port-security mac-address sticky 0060.2F84.4AB6"])
para("Sinov: PC0 kabelini o'chiring, noutbukni SW1 ning FastEthernet0/1 portiga ulang va noutbukdan "
     "`ping 192.168.10.1` bajaring. Ping o'tmaydi, kommutator portni o'chiradi, kabel uchlari qizil bo'ladi "
     "(natijadan parcha):", keep=True)
code(["SW1#show port-security interface FastEthernet0/1",
      "Port Security              : Enabled",
      "Port Status                : Secure-shutdown",
      "Violation Mode             : Shutdown",
      "Maximum MAC Addresses      : 1",
      "Total MAC Addresses        : 1",
      "Sticky MAC Addresses       : 1",
      "Security Violation Count   : 1"])
para("Portni qayta yoqish uchun noutbukni uzing, PC0 ni qayta ulang va interfeysda `shutdown`, keyin "
     "`no shutdown` buyruqlarini bering.")

step("9) Saqlash")
para("Har bir qurilmada `copy running-config startup-config` buyrug'ini bajaring. Loyihani File → Save As "
     "orqali o'z familiyangiz bilan saqlang, masalan, Karimov_13-amaliy.pkt.")

para("", label="Topshiriq:", keep=True)
for i, t in enumerate(TOPSHIRIQ, 1):
    p = para(f"{i}. {t}")
para(TOPSHIRILADI)

doc.save(DOCX)
print("docx", DOCX)

# ---------------------------------------------------------------- LMS matni
txt = (f"{TITLE}\nMavzu: {uz(MAVZU)}\nTopshiriq:\n" +
       "\n".join(f"{i}. {uz(t)}" for i, t in enumerate(TOPSHIRIQ, 1)) + "\n" + uz(TOPSHIRILADI) + "\n")
TXT.write_text(txt, encoding="utf-8")
print("txt", TXT)

# ---------------------------------------------------------------- PDF (Word)
ps = f"""
$w = New-Object -ComObject Word.Application
$w.Visible = $false
$d = $w.Documents.Open('{DOCX}')
$d.SaveAs([ref]'{PDF}', [ref]17)
$d.Close()
$w.Quit()
"""
subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True)
print("pdf", PDF)
