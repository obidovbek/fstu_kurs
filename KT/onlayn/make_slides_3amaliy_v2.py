# -*- coding: utf-8 -*-
"""KT 3-amaliy, 2-versiya (kurs 22, o'zbekcha): switch va router CLI — oddiydan murakkabga.

1-versiya (make_slides_3amaliy.py) darhol katta tarmoqdan (/26, uch qurilma) boshlangan edi. Bu versiyada:
  - tarmoq bittadan qurilmaga o'sadi: 1 switch → + kompyuter → + router → + begona noutbuk (7 daraja);
  - manzillar 2-amaliy 2-versiyadagi 1-misoldan: 192.168.1.0/24 va 192.168.2.0/24;
  - har misol ikki slaydda: A — buyruqlar o'rnida sariq «?», B — javob (sariq) va izoh.
    Taklifnoma (Switch>, SW1(config)# ...) kichik simulyator bilan hisoblanadi: u «?» ni topishga yordam beradi.
Chiqish matnlari 1-versiyadagidek (Packet Tracer 9.0 bilan solishtirilgan, packet-tracer.md).

Ishga tushirish:  python KT/onlayn/make_slides_3amaliy_v2.py [--no-pdf]
Natija: KT/onlayn/3-amaliy/2-versiya/slaydlar.pptx + .pdf, buyruqlar.txt
"""
import ipaddress as ipa
import math
import re
import sys
from pathlib import Path

from lxml import etree
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

sys.path.insert(0, str(Path(__file__).parent))
from pptx_kit import (BLUE, CODEBG, DARK, GRAY, GREEN, LGRAY, LIGHT, MONO, NAVY, ORANGE, PALE, RED,  # noqa: E402
                      WHITE, Deck, box, export_pdf, line, poll, rgb, text)
from make_slides_2amaliy_v2 import ask_box, atable, card, note_box  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "KT/onlayn/3-amaliy/2-versiya"
HINT = "Javobni BBB so'rovnomasida belgilang."
HL = "FFE699"          # sariq — topiladigan buyruqlar
LAPC = "FBE5D6"        # begona noutbuk

# ======================================================================
# Tarmoq (2-amaliy 2-versiya, 1-misol) — tekshiriladi
# ======================================================================
MASK = "255.255.255.0"
A = {"R1g0": "192.168.1.1", "R1g1": "192.168.2.1", "SW1": "192.168.1.2", "PC1": "192.168.1.10",
     "PC2": "192.168.2.10", "LAP": "192.168.1.20"}
N1, N2 = ipa.ip_network("192.168.1.0/24"), ipa.ip_network("192.168.2.0/24")
for k_ in ("R1g0", "SW1", "PC1", "LAP"):
    assert ipa.ip_address(A[k_]) in N1, k_
for k_ in ("R1g1", "PC2"):
    assert ipa.ip_address(A[k_]) in N2, k_
assert len(set(A.values())) == len(A)

# ======================================================================
# Taklifnoma simulyatori
# ======================================================================
PROMPT = {"user": ">", "priv": "#", "config": "(config)#", "if": "(config-if)#", "line": "(config-line)#"}
UP = {"if": "config", "line": "config", "config": "priv", "priv": "user", "user": "user"}
OUTC = {"~": GRAY, "!": RED, "+": GREEN, "=": DARK}


def sim(host, mode, items):
    """items: '?buyruq' — topiladigan, 'buyruq' — ko'rinadigan, '' — bo'sh taklifnoma;
    '~' kulrang, '!' qizil, '+' yashil, '=' oddiy — qurilma chiqishi (taklifnomasiz)."""
    rows = []
    for it in items:
        if it[:1] in OUTC:
            rows.append({"kind": "out", "text": it[1:], "color": OUTC[it[0]]})
            continue
        hidden = it.startswith("?")
        cmd = it[1:] if hidden else it
        rows.append({"kind": "cmd", "prompt": host + PROMPT[mode], "cmd": cmd, "hidden": hidden})
        w = cmd.split()
        if not w:
            continue
        if cmd == "enable":
            mode = "priv"
        elif cmd == "disable":
            mode = "user"
        elif cmd in ("configure terminal", "conf t"):
            mode = "config"
        elif w[0] in ("interface", "int"):
            mode = "if"
        elif w[0] == "line":
            mode = "line"
        elif cmd == "exit":
            mode = UP[mode]
        elif cmd == "end":
            mode = "priv"
        elif w[0] == "hostname":
            host = w[1]
    return rows


def row_text(r):
    return r["prompt"] + r["cmd"] if r["kind"] == "cmd" else r["text"]


# ======================================================================
# Chizish yordamchilari
# ======================================================================
LX, LW = 0.6, 5.6          # chap ustun: sxema, 1. Hozir, 2. Kerak
RX, RW = 6.55, 6.2         # o'ng ustun: 3. Buyruqlar, savol yoki izoh
SHRUNK = []


def fit(texts, w, size, min_size=10.5):
    """Consolas: belgi kengligi ≈ 0.55 em. Eng uzun satr sig'maguncha shriftni kichraytiradi."""
    n = max((len(t) for t in texts), default=1)
    s0 = size
    while size > min_size and n * 0.55 * size / 72 + 0.32 > w:
        size -= 0.5
    if size != s0:
        SHRUNK.append((s0, size, n, round(w, 2)))
    return size


def mono_box(s, x, y, w, lines, size, h=None):
    """lines: [[(matn, rang, qalin, fon|None), ...], ...] — har satr bir nechta bo'lak."""
    hh = h or (len(lines) * size * 1.2 / 72 + 0.22)
    b = box(s, x, y, w, hh, None, fill=CODEBG, border=LGRAY, shape="rect")
    tf = b.text_frame
    tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = tf.margin_right = Inches(0.15)
    tf.margin_top = Inches(0.1)
    for i, segs in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.LEFT
        p.space_after = Pt(0)
        p.line_spacing = 1.0
        for t, col, bold, hl in (segs or [(" ", DARK, False, None)]):
            r = p.add_run()
            r.text = t if t else " "
            r.font.size = Pt(size)
            r.font.bold = bold
            r.font.color.rgb = rgb(col)
            if hl:   # matn foni: <a:highlight> solidFill dan keyin, latin dan oldin turishi kerak
                rPr = r._r.get_or_add_rPr()
                e = etree.Element(qn("a:highlight"))
                etree.SubElement(e, qn("a:srgbClr")).set("val", hl)
                rPr.find(qn("a:solidFill")).addnext(e)
            r.font.name = MONO
    return y + hh


def screen(s, x, y, w, items, size=13, min_size=10.5):
    """Qurilma yoki kompyuter ekrani: '~' kulrang, '!' qizil, '+' yashil, boshqasi — qora."""
    lines, texts = [], []
    for it in items:
        col = DARK
        if it[:1] in OUTC:
            col, it = OUTC[it[0]], it[1:]
        texts.append(it)
        lines.append([(it, col, False, None)])
    size = fit(texts, w, size, min_size)
    return mono_box(s, x, y, w, lines, size)


def term(s, x, y, w, rows, answer, size=14, min_size=11):
    """Buyruqlar oynasi. A (answer=False): yashirin buyruq o'rnida sariq «?»; B: buyruq sariq fonda."""
    size = fit([row_text(r) for r in rows], w, size, min_size)   # A va B da bir xil o'lcham
    lines = []
    for r in rows:
        if r["kind"] == "out":
            lines.append([(r["text"], r["color"], False, None)])
            continue
        segs = [(r["prompt"], NAVY, False, None)]
        if r["hidden"]:
            segs.append((r["cmd"], DARK, True, HL) if answer else ("   ?   ", RED, True, HL))
        elif r["cmd"]:
            segs.append((r["cmd"], DARK, False, None))
        lines.append(segs)
    return mono_box(s, x, y, w, lines, size)


def plain(t):
    return re.sub(r"\*\*|`", "", t)


def est_h(paras, w, size, space=4, margin=0.44, cw=0.5):
    """Matn balandligini taxminan hisoblaydi (Calibri ≈ 0.5 em)."""
    cap = max(10, int((w - margin) / (size * cw / 72)))
    n = sum(max(1, math.ceil(len(plain(p if isinstance(p, str) else p[0])) / cap)) for p in paras)
    return n * size * 1.22 / 72 + len(paras) * space / 72 + 0.12


def fit_text(paras, w, h, size, min_size=12.5, **kw):
    while size > min_size and est_h(paras, w, size, **kw) > h:
        size -= 0.5
    if est_h(paras, w, size, **kw) > h + 0.05:
        print("  ! sig'madi:", plain(paras[0])[:50], round(est_h(paras, w, size, **kw), 2), ">", round(h, 2))
    return size


def lbl(s, x, y, t, w=6.0, size=15, color=BLUE):
    text(s, x, y, w, 0.36, [t], size=size, bold=True, color=color, space=0)


def caption(s, x, y, w, t, size=13, color=DARK):
    paras = t if isinstance(t, list) else [t]
    h = est_h(paras, w, size, space=2, margin=0.1)
    text(s, x, y, w, h, paras, size=size, color=color, space=2)
    return y + h


# ---------------- o'sib boradigan sxema ----------------
NODE = {"r": (1.1, 0.42), "sw": (1.0, 0.38), "pc": (0.98, 0.38), "lap": (1.15, 0.38)}
KIND = {"R1": "r", "SW1": "sw", "SW2": "sw", "PC1": "pc", "PC2": "pc", "LAP": "lap"}
NAME = {"LAP": "Mehmon"}


def dnode(s, cx, cy, n, hl=False, off=False, k=1.0, size=12):
    kind = KIND[n]
    w, h = NODE[kind][0] * k, NODE[kind][1] * k
    if kind == "pc":
        fill, col, border, shape = LIGHT, NAVY, BLUE, "round"
    elif kind == "lap":
        fill, col, border, shape = LAPC, ORANGE, ORANGE, "round"
    else:
        fill, col, border, shape = NAVY, WHITE, NAVY, ("oval" if kind == "r" else "rect")
    if hl:
        fill, col, border = HL, DARK, ORANGE
    if off:
        fill, col, border = WHITE, GRAY, LGRAY
    box(s, cx - w / 2, cy - h / 2, w, h, [NAME.get(n, n)], fill=fill, border=border, size=size, bold=True,
        color=col, shape=shape, bw=1.25, dash=off)


def _edge(p, q, w, h, gap=0.07):
    dx, dy = q[0] - p[0], q[1] - p[1]
    ln = math.hypot(dx, dy) or 1
    t = min((w / 2) / abs(dx) if dx else 9e9, (h / 2) / abs(dy) if dy else 9e9)
    t += gap / ln
    return p[0] + dx * t, p[1] + dy * t


def mini(s, x, y, w, level, hl=(), red=(), ips=(), state="lap", k=1.0, size=12, sub=11):
    """Daraja bo'yicha sxema. 1–2: SW1; 3–4: SW1 + PC1; 5–6: R1, SW1, SW2, PC1, PC2;
    7: SW1, PC1 va Mehmon (state='lap' — Fa0/1 da Mehmon, 'pc' — PC1).
    red — qizil nuqtali ulanishlar {'R1-SW1', ...}; ips — IP yozuvi chiqadigan qurilmalar."""
    if level <= 2:
        P = {"SW1": (x + w * 0.5, y + 0.3 * k)}
        L, bottom = [], y + 0.72 * k
    elif level <= 4:
        P = {"SW1": (x + w * 0.5, y + 0.3 * k), "PC1": (x + w * 0.5, y + 1.15 * k)}
        L, bottom = [("SW1", "PC1")], y + 1.72 * k
    elif level <= 6:
        P = {"R1": (x + w * 0.5, y + 0.25 * k), "SW1": (x + w * 0.27, y + 0.92 * k),
             "SW2": (x + w * 0.73, y + 0.92 * k), "PC1": (x + w * 0.27, y + 1.59 * k),
             "PC2": (x + w * 0.73, y + 1.59 * k)}
        L, bottom = [("R1", "SW1"), ("R1", "SW2"), ("SW1", "PC1"), ("SW2", "PC2")], y + 2.12 * k
    else:
        P = {"SW1": (x + w * 0.5, y + 0.3 * k), "PC1": (x + w * 0.27, y + 1.15 * k),
             "LAP": (x + w * 0.73, y + 1.15 * k)}
        L, bottom = [("SW1", "LAP" if state == "lap" else "PC1")], y + 1.72 * k
    sz = {n: (NODE[KIND[n]][0] * k, NODE[KIND[n]][1] * k) for n in P}
    connected = {n for ab in L for n in ab}
    for a, b in L:
        line(s, *P[a], *P[b], color=DARK, width=1.5)
    for n, (cx, cy) in P.items():
        dnode(s, cx, cy, n, hl=n in hl, off=level == 7 and n not in connected, k=k, size=size)
    for a, b in L:
        if f"{a}-{b}" in red:
            for p, q, n in ((P[a], P[b], a), (P[b], P[a], b)):
                ex, ey = _edge(p, q, *sz[n])
                box(s, ex - 0.055, ey - 0.055, 0.11, 0.11, None, fill=RED, border=RED, shape="oval")
    # yozuvlar
    for n, ip in (("PC1", A["PC1"]), ("PC2", A["PC2"]), ("LAP", A["LAP"])):
        if n in P and n in ips:
            cx, cy = P[n]
            text(s, cx - 1.0, cy + sz[n][1] / 2 + 0.02, 2.0, 0.3, [ip], size=sub, color=GRAY, align="center",
                 space=0)
    if "SW1" in ips:
        cx, cy = P["SW1"]
        if level <= 4 or level == 7:
            text(s, cx + sz["SW1"][0] / 2 + 0.1, cy - 0.17, 2.2, 0.35, [f"Vlan1 · {A['SW1']}"], size=sub,
                 color=GRAY, space=0)
        else:
            text(s, x - 0.05, cy - 0.18, cx - sz["SW1"][0] / 2 - x - 0.03, 0.6, ["Vlan1", A["SW1"]], size=sub,
                 color=GRAY, align="right", space=0, line_sp=0.95)
    if "R1" in ips:
        r, s1, s2 = P["R1"], P["SW1"], P["SW2"]
        m1 = ((r[0] + s1[0]) / 2, (r[1] + s1[1]) / 2)
        m2 = ((r[0] + s2[0]) / 2, (r[1] + s2[1]) / 2)
        text(s, x, m1[1] - 0.2, m1[0] - x - 0.1, 0.35, [f"G0/0 · {A['R1g0']}"], size=sub, color=BLUE, bold=True,
             align="right", space=0)
        text(s, m2[0] + 0.1, m2[1] - 0.2, x + w - m2[0] - 0.1, 0.35, [f"G0/1 · {A['R1g1']}"], size=sub,
             color=BLUE, bold=True, space=0)
    if level == 7:
        a, b = L[0]
        px = P[a][0] + (P[b][0] - P[a][0]) * 0.45
        py = P[a][1] + (P[b][1] - P[a][1]) * 0.45
        dx = -0.75 if P[b][0] < P[a][0] else 0.12
        text(s, px + dx, py - 0.18, 0.7, 0.3, ["Fa0/1"], size=sub, color=BLUE, bold=True,
             align="right" if dx < 0 else "left", space=0)
    return bottom


# ======================================================================
# Misollar
# ======================================================================
def BRIEF(intf, ip, status, proto, ipw=12, stw=22):
    return f"{intf:<20}{ip:<{ipw}}{status:<{stw}}{proto}"


BANNER = "Faqat ruxsat etilganlar uchun!"
MIS = [
    dict(key="m1", num=1, lvl=1, title="switch'ga nom",
         mini=dict(level=1, hl=("SW1",)),
         now=["~Press RETURN to get started!", "", "Switch>"],
         now_cap="Yangi switch. Rasmda SW1, CLI'da esa `Switch>`. Xonada 10 ta switch bo'lsa, hammasi «Switch» — "
                 "qaysi oynada turganingiz bilinmaydi.",
         kerak="taklifnomada o'z nomi bo'lsin: `SW1`.",
         term=("Switch", "user", ["?enable", "?configure terminal", "?hostname SW1", ""]),
         hint=["**Qanday topamiz?**",
               "Taklifnomaga qarang: `>` → `#` → `(config)#`, keyin `Switch` → `SW1`. Har o'zgarish — bitta buyruq.",
               "Nom inglizcha — «host name»."],
         expl=["`enable` — `>` dan `#` ga: telefon qulfini ochdik.",
               "`configure terminal` — sozlash rejimi: telefondagi «Sozlamalar».",
               "`hostname SW1` — nom Enter bosilishi bilan o'zgaradi.",
               "Qisqasi: `en`, `conf t`. **Tab** so'zni to'ldiradi, `?` — yordam."],
         notes_a="Chatga: uchta ? o'rniga nima? 30–40 soniya kuting. Ishora: taklifnoma qanday o'zgaryapti?",
         notes_b="PT: SW1 → CLI → Enter. O'zingiz sekin yozing: en, Tab bilan conf → configure, t. "
                 "Oxirida no ip domain-lookup ham yozing (Xatoni toping, 4-holat).",
         txt=["! SW1 → CLI → Enter. Blok Switch> dan boshlanadi.", "enable", "configure terminal", "hostname SW1",
              "no ip domain-lookup"]),
    dict(key="m2", num=2, lvl=1, title="«#» ga parol",
         mini=dict(level=1, hl=("SW1",)),
         now=["SW1>enable", "SW1#"],
         now_cap="Kim `enable` yozsa — darrov `#`: hamma narsani ko'radi va o'zgartiradi. PIN-kodsiz telefon kabi.",
         kerak="`#` ga faqat parol bilan o'tilsin. Parol: `class`.",
         term=("SW1", "config", ["?enable secret class", "?end", "exit", "~SW1 con0 is now available",
                                 "~Press RETURN to get started.", "enable", "+Password:", ""]),
         hint=["**Qanday topamiz?**",
               "Parol — sozlama, demak `(config)#` da: `enable …` va inglizcha «sir» so'zi.",
               "`(config)#` dan to'g'ri `#` ga — bitta qisqa so'z (rejimlar slaydi)."],
         expl=["`enable secret class` — `#` eshigiga qulf, parol `class`.",
               "`end` — to'g'ri `#` ga. `#` da `exit` — konsoldan chiqish.",
               "Parol yozilganda ekranda **ko'rinmaydi** — bu normal."],
         notes_a="Chatga. Ishora: secret — sir.",
         notes_b="PT: enable secret class → end → exit → Enter → enable → Password: class → SW1#. "
                 "Parol ko'rinmasligini ayting.",
         txt=["! Boshlanishi: SW1(config)#", "enable secret class", "end",
              "! Tekshirish (o'zingiz yozing): exit → Enter → enable → Password: class"]),
    dict(key="m3", num=3, lvl=2, title="konsol paroli",
         mini=dict(level=2, hl=("SW1",)),
         now=["~Press RETURN to get started.", "", "SW1>"],
         now_cap="`#` ga qulf bor, lekin kirish eshigi (konsol) ochiq: switch oldiga kelib kabel ulagan har kim kiradi.",
         kerak="kirishning o'zida parol so'ralsin. Parol: `cisco`.",
         term=("SW1", "config", ["?line console 0", "?password cisco", "?login", "end", "exit",
                                 "~Press RETURN to get started.", "~User Access Verification", "+Password:", ""]),
         hint=["**Qanday topamiz?**",
               "Konsol — «konsol yo'li»: `line console 0`. Taklifnomada `(config-line)#` bo'ladi.",
               "Ichida: kalit (parol) va «kirishda so'ra» degan bitta so'z."],
         expl=["`line console 0` — konsol eshigi: `(config-line)#`.",
               "`password cisco` — kalit; `login` — «eshikda kalitni so'ra».",
               "`login` siz parol yoziladi, lekin **so'ralmaydi**.",
               "Endi ikki qulf: kirish — `cisco`, `#` — `class`."],
         notes_a="Chatga: uchta ?. Ishora: konsol — inglizcha console.",
         notes_b="PT: SW1(config)# da yozing → end → exit → Enter → Password: cisco → enable → Password: class.",
         txt=["! Boshlanishi: SW1(config)#  (SW1# da bo'lsangiz: configure terminal)", "line console 0",
              " password cisco", " login", " end",
              "! Tekshirish: exit → Enter → Password: cisco → enable → Password: class"]),
    dict(key="m4", num=4, lvl=2, title="parol ekranda ochiq",
         mini=dict(level=2, hl=("SW1",)),
         now=["SW1#show running-config", "~...", "enable secret 5 $1$mERr$9cTjUIEqNGurQiFU.ZeCi1", "~!",
              "line con 0", "! password cisco", " login"],
         now_cap="`enable secret` shifrlangan, konsol paroli — ochiq. Ekranni ulashsangiz (BBB'da hozir!) "
                 "hamma o'qiydi.",
         kerak="parol ochiq ko'rinmasin; kirishdan oldin ogohlantirish chiqsin.",
         term=("SW1", "config", ["?service password-encryption", f"?banner motd #{BANNER}#",
                                 "do show running-config", "~...", "=line con 0", "+ password 7 0822455D0A16",
                                 "= login"]),
         hint=["**Qanday topamiz?**",
               "Yashirish — «xizmat: parolni shifrlash» (service … encryption).",
               "Ogohlantirish — `banner`, «kun xabari» — `motd`. Matn ikkita `#` orasida."],
         expl=["`service password-encryption` — ochiq parollar `7 …` bo'lib qoladi.",
               "`banner motd #…#` — kirishdan oldingi yozuv; `#` — matnning boshi va oxiri.",
               "7-tur kuchsiz, faqat yelkadan qarovchidan himoya. `#` uchun shuning uchun `enable secret`.",
               "`do` — `(config)#` dan chiqmasdan `show`."],
         notes_a="Chatga. Javobni aytmang, 30 soniya kuting.",
         notes_b="PT: ikkala buyruq, keyin do show running-config → line con 0 ostida password 7 ... "
                 "7 dan keyingi raqamlar sizda boshqacha bo'lishi mumkin. Banner keyingi kirishda chiqadi.",
         txt=["! Boshlanishi: SW1(config)#", "service password-encryption", f"banner motd #{BANNER}#",
              "do show running-config"]),
    dict(key="m5", num=5, lvl=2, title="o'chib-yonsa ham qolsin",
         mini=dict(level=2, hl=("SW1",)),
         now=["SW1#reload", "~System configuration has been modified. Save? [yes/no]:no",
              "~Proceed with reload? [confirm]", "~...", "~Press RETURN to get started!", "", "!Switch>"],
         now_cap="Elektr o'chib-yondi: nom ham, parollar ham yo'q. Word'da yozib, saqlamay yopgandek.",
         kerak="o'chib-yonsa ham nom, parollar va banner joyida qolsin.",
         term=("SW1", "priv", ["?copy running-config startup-config", "~Destination filename [startup-config]?",
                               "~Building configuration...", "~[OK]", "reload", "~...", f"+{BANNER}",
                               "~User Access Verification", "+Password:", "=SW1>"]),
         hint=["**Qanday topamiz?**",
               "Sozlama ikki joyda: **running** — hozir ishlayotgani, **startup** — yoqilganda o'qiladigani.",
               "Qaysini qaysiga nusxalaymiz (`copy`)?"],
         expl=["`copy running-config startup-config` — Word'dagi **Ctrl+S**. Savolga — Enter.",
               "Qisqasi: `write memory` (`wr`).",
               "running — operativ xotirada (o'chsa yo'qoladi), startup — NVRAM'da (qoladi).",
               "Har ishdan keyin saqlang."],
         notes_a="Chatga. Ishora: copy — nusxalash; running va startup — ikkita fayl nomi.",
         notes_b="PT: copy running-config startup-config → Enter. reload'ni darsda ko'rsatish shart emas "
                 "(1 daqiqa kutiladi) — slayddagi natija yetadi.",
         txt=["! Boshlanishi: SW1#  ((config)# da bo'lsangiz: end)", "copy running-config startup-config",
              "! Savolga Enter. Qisqasi: write memory"]),
    dict(key="m6", num=6, lvl=3, title="switch'ga IP",
         mini=dict(level=3, hl=("SW1",), ips=("PC1",)),
         now=["~PC1:", "C:\\>ping 192.168.1.2", "~Pinging 192.168.1.2 with 32 bytes of data:",
              "!Request timed out.", "!Request timed out."],
         now_cap="PC1 switch orqali ishlaydi, lekin switch'ning **o'ziga** murojaat yo'q: unda IP yo'q. "
                 "Raqami yo'q telefonga qo'ng'iroq qilib bo'lmaydi.",
         kerak="PC1 switch'ga ping qila olsin. Switch manzili: `192.168.1.2`.",
         term=("SW1", "config", ["?interface vlan 1", f"?ip address {A['SW1']} {MASK}", "?no shutdown",
                                 "~%LINK-5-CHANGED: Interface Vlan1, changed state to up", "~— PC1:",
                                 "=C:\\>ping 192.168.1.2", "+Reply from 192.168.1.2: bytes=32 time<1ms TTL=255"]),
         hint=["**Qanday topamiz?**",
               "Switch'ning «o'z raqami» — `interface vlan 1` (uni boshqarish uchun).",
               "Ichida: IP va mask (2-amaliydagidek), keyin yoqish."],
         expl=["`interface vlan 1` — switch'ning o'zi uchun virtual port.",
               "`ip address 192.168.1.2 255.255.255.0` — IP va mask bitta qatorda.",
               "`no shutdown` — yoqish: Vlan1 o'chiq keladi.",
               "Kompyuterlar uchun hech narsa o'zgarmadi: switch ularni IP'siz ham ulaydi."],
         notes_a="Chatga: uchta ?. Ishora: 2-amaliyda router portiga IP qanday berilgan edi?",
         notes_b="PT: SW1 da yozing. Keyin PC1 → Desktop → Command Prompt → ping 192.168.1.2. "
                 "Birinchi javob Request timed out bo'lishi mumkin (ARP) — yana bir marta.",
         txt=["! Boshlanishi: SW1(config)#", "interface vlan 1", f" ip address {A['SW1']} {MASK}", " no shutdown",
              " end", "! PC1 → Desktop → Command Prompt: ping 192.168.1.2"]),
    dict(key="m7", num=7, lvl=4, title="Telnet — masofadan kirish",
         mini=dict(level=4, hl=("SW1",), ips=("PC1", "SW1")),
         now=["~PC1:", "C:\\>telnet 192.168.1.2", "~Trying 192.168.1.2 ...Open", "!Password required, but none set",
              "~[Connection to 192.168.1.2 closed by foreign host]"],
         now_cap="Eshik ochildi-yu, darrov yopildi: masofadan kirish uchun parol yo'q.",
         kerak="PC1 dan switch'ga Telnet bilan kirilsin. Parol: `cisco`.",
         term=("SW1", "config", ["?line vty 0 15", "?password cisco", "?login", "~— PC1:",
                                 "=C:\\>telnet 192.168.1.2", "~Trying 192.168.1.2 ...Open", f"~{BANNER}",
                                 "~User Access Verification", "+Password:", "=SW1>enable", "+Password:", "=SW1#"]),
         hint=["**Qanday topamiz?**",
               "Masofaviy eshiklar — `line vty 0 15` (16 ta).",
               "Ichida — konsoldagi ikki buyruq (3-misol)."],
         expl=["`line vty 0 15` — 16 ta masofaviy eshik (0 dan 15 gacha).",
               "`password cisco` + `login` — konsoldagidek.",
               "`enable secret` bo'lmasa: `% No password set.` — masofadan `#` ga o'tib bo'lmaydi.",
               "Admin o'z stolidan boshqaradi. Chiqish — `exit`."],
         notes_a="Chatga. Ishora: vty — virtual terminal.",
         notes_b="PT: SW1 da yozing. PC1 → Command Prompt → telnet 192.168.1.2 → cisco → enable → class. "
                 "Endi switch oldiga bormasdan, PC1 dan boshqaryapmiz. exit — chiqish.",
         txt=["! Boshlanishi: SW1(config)#", "line vty 0 15", " password cisco", " login", " end",
              "! PC1: telnet 192.168.1.2 → Password: cisco → enable → Password: class. Chiqish: exit"]),
    dict(key="m8", num=8, lvl=5, title="router porti o'chiq",
         mini=dict(level=5, hl=("R1",), red=("R1-SW1", "R1-SW2"), ips=("PC1", "PC2", "SW1"), k=0.9),
         now=["Router#show ip interface brief",
              "~" + BRIEF("Interface", "IP-Address", "Status", "Protocol"),
              "!" + BRIEF("GigabitEthernet0/0", "unassigned", "administratively down", "down"),
              "!" + BRIEF("GigabitEthernet0/1", "unassigned", "administratively down", "down")],
         now_cap="Router porti o'chiq keladi — rasmda uchlar qizil. 2-amaliyda Config oynasida «On» bosgan edik.",
         kerak="ikkala port yoqilsin: G0/0 — `192.168.1.1`, G0/1 — `192.168.2.1`.",
         term=("Router", "config", ["hostname R1", "?interface g0/0", f"?ip address {A['R1g0']} {MASK}",
                                    "?no shutdown", "interface g0/1", f"?ip address {A['R1g1']} {MASK}",
                                    "no shutdown", "end", "show ip interface brief",
                                    "+" + BRIEF("GigabitEthernet0/0", A["R1g0"], "up", "up", 14, 5),
                                    "+" + BRIEF("GigabitEthernet0/1", A["R1g1"], "up", "up", 14, 5)]),
         hint=["**Qanday topamiz?**",
               "Xuddi 6-misoldagi Vlan1 kabi: portga kiring → IP va mask → yoqing.",
               "`g0/0` — GigabitEthernet0/0 ning qisqasi. Manzillar — 2-amaliydagi."],
         expl=["Har port uchun uch qadam: `interface …` → `ip address …` → `no shutdown`.",
               "Router porti o'chiq keladi (switch porti — yoqiq), shuning uchun `no shutdown` shart.",
               "2-amaliydagi Config oynasining pastidagi «Equivalent IOS Commands» — aynan shular."],
         notes_a="Chatga: to'rtta ?. Ishora: 6-misolni eslang.",
         notes_b="PT: R1 → CLI. [yes/no] savoliga no → Enter → enable → configure terminal → blok. "
                 "no shutdown'dan keyin %LINK-5-CHANGED chiqadi, uchlar avval to'q sariq, keyin yashil "
                 "(sekin bo'lsa — Fast Forward Time).",
         txt=["! R1 → CLI. \"initial configuration dialog? [yes/no]\" savoliga: no → Enter.", "enable",
              "configure terminal", "hostname R1", "no ip domain-lookup", "interface g0/0",
              f" ip address {A['R1g0']} {MASK}", " no shutdown", "interface g0/1", f" ip address {A['R1g1']} {MASK}",
              " no shutdown", " end", "show ip interface brief"]),
    dict(key="m9", num=9, lvl=5, title="boshqa tarmoqdan switch'ga",
         mini=dict(level=5, hl=("SW1",), ips=("PC1", "PC2", "SW1", "R1"), k=0.9),
         now=["~PC2:", "C:\\>ping 192.168.1.1", "Reply from 192.168.1.1: bytes=32 time<1ms TTL=255",
              "C:\\>ping 192.168.1.2", "!Request timed out.", "!Request timed out."],
         now_cap="Router javob beradi, SW1 — yo'q. PC1 dan esa SW1 ga ping bor. Nega?",
         kerak="boshqa tarmoqdagi PC2 ham SW1 ga yeta olsin.",
         term=("SW1", "config", [f"?ip default-gateway {A['R1g0']}", "~— PC2:", "=C:\\>ping 192.168.1.2",
                                 "+Reply from 192.168.1.2: bytes=32 time<1ms TTL=254",
                                 "+Reply from 192.168.1.2: bytes=32 time<1ms TTL=254"]),
         hint=["**Qanday topamiz?**",
               "So'rov SW1 ga yetdi, javob qaytmadi: SW1 boshqa tarmoqqa qaysi eshikdan chiqishni bilmaydi.",
               "2-amaliyda kompyuterga nima yozgan edik? Switch'ga ham shu — «standart darvoza» "
               "(inglizcha default gateway)."],
         expl=["`ip default-gateway 192.168.1.1` — kompyuterdagi **Default Gateway** ning switch'dagi nomi.",
               "Manzil — routerning SW1 tarmog'idagi porti (G0/0).",
               "Bu faqat switch'ning o'z javoblari uchun: kompyuterlar paketiga bog'liq emas.",
               "**TTL=254** — javob bitta routerdan o'tdi (255 − 1)."],
         notes_a="Chatga. Ishora: 2-amaliydagi kompyuter sozlamasining uchinchi qatori.",
         notes_b="PT: SW1 da yozing. PC2 → ping 192.168.1.2. Birinchisi timeout bo'lishi mumkin — yana bir marta.",
         txt=["! Boshlanishi: SW1(config)#", f"ip default-gateway {A['R1g0']}",
              "! PC2: ping 192.168.1.2 → Reply ... TTL=254"]),
    dict(key="m10", num=10, lvl=6, title="SSH uchun kalit",
         mini=dict(level=6, hl=("R1",), ips=("PC1", "PC2", "R1"), k=0.9),
         now=["~PC1:", "C:\\>ssh -l admin 192.168.1.1", "", "!% Connection refused by remote host"],
         now_cap="Routerda SSH yo'q: shifr kaliti ham, foydalanuvchi ham yo'q. `-l admin` — foydalanuvchi nomi "
                 "(kichik L harfi).",
         kerak="routerda shifr kaliti bo'lsin — SSH yoqilsin.",
         term=("R1", "config", ["enable secret class", "?ip domain-name fstu.uz",
                                "?crypto key generate rsa general-keys modulus 1024",
                                "~The name for the keys will be: R1.fstu.uz", "~% The key modulus size is 1024 bits",
                                "~% Generating 1024 bit RSA keys, keys will be", "~  non-exportable...[OK]",
                                "+%SSH-5-ENABLED: SSH 1.99 has been enabled"]),
         hint=["**Qanday topamiz?**",
               "Chiqishga qarang: kalit nomi `R1.fstu.uz` = qurilma nomi + **domen**. Domen — `ip domain-name …`.",
               "Kalit: `crypto key generate rsa …`, oxirida bit soni."],
         expl=["`ip domain-name fstu.uz` — kalit nomining ikkinchi yarmi.",
               "`crypto key generate rsa … 1024` — shifr kaliti (kamida 768 bit).",
               "Nom `Router` bo'lsa: `% Please define a hostname other than Router.`",
               "`enable secret class` — SSH'dan kirgach `#` ga o'tish uchun."],
         notes_a="Chatga: domen qaysi? (javob chiqishda yozilgan — R1.fstu.uz).",
         notes_b="PT: R1(config)# da yozing. Kalit yaratish 1–2 soniya. Oddiy crypto key generate rsa yozsangiz, "
                 "bit sonini so'raydi — 1024.",
         txt=["! Boshlanishi: R1(config)#", "enable secret class", "ip domain-name fstu.uz",
              "crypto key generate rsa general-keys modulus 1024"]),
    dict(key="m11", num=11, lvl=6, title="SSH: kim kira oladi",
         mini=dict(level=6, hl=("R1",), ips=("PC1", "PC2", "R1"), k=0.9),
         now=["R1#show ip ssh", "+SSH Enabled - version 1.99",
              "~Authentication timeout: 120 secs; Authentication retries: 3"],
         now_cap="SSH yoqildi. Lekin router hali **kimni** kiritishni bilmaydi: foydalanuvchilar ro'yxati yo'q.",
         kerak="faqat SSH bilan va faqat ro'yxatdagilar kirsin: `admin` / `cisco123`.",
         term=("R1", "config", ["?username admin secret cisco123", "line vty 0 4", "?login local",
                                "?transport input ssh", "exit", "ip ssh version 2", "~— PC1:",
                                "=C:\\>ssh -l admin 192.168.1.1", "+Password:", "=R1>enable", "+Password:", "=R1#"]),
         hint=["**Qanday topamiz?**",
               "1) ro'yxatga odam: «foydalanuvchi nomi … sir …» (`username …`).",
               "2) vty'da: «kirishda ro'yxatdan tekshir» (`login …`) va «faqat SSH kirsin» (`transport input …`)."],
         expl=["`username admin secret cisco123` — ro'yxat: kim va qaysi parol bilan.",
               "`login local` — kirishda shu ro'yxatdan tekshir.",
               "`transport input ssh` — faqat SSH, Telnet yopiq.",
               "`line vty 0 4` — routerda 5 ta eshik. `ip ssh version 2` — faqat yangi versiya."],
         notes_a="Chatga: uchta ?. Ishora: local — mahalliy (shu routerdagi ro'yxat).",
         notes_b="PT: R1 da yozing. PC1 → ssh -l admin 192.168.1.1 → cisco123 → enable → class. Vaqt bo'lsa: "
                 "telnet 192.168.1.1 — endi kirib bo'lmaydi.",
         txt=["! Boshlanishi: R1(config)#", "username admin secret cisco123", "line vty 0 4", " login local",
              " transport input ssh", " exit", "ip ssh version 2", "end",
              "! PC1: ssh -l admin 192.168.1.1 → Password: cisco123 → enable → Password: class"]),
    dict(key="m12", num=12, lvl=7, title="begona noutbuk",
         mini=dict(level=7, hl=("SW1",), ips=("PC1", "LAP"), state="lap"),
         now=["~Mehmon noutbuki (SW1 Fa0/1 da):", "C:\\>ping 192.168.1.1",
              "Reply from 192.168.1.1: bytes=32 time<1ms TTL=255",
              "Reply from 192.168.1.1: bytes=32 time<1ms TTL=255"],
         now_cap="Kimdir PC1 kabelini sug'urib, o'z noutbukini uladi — switch hech narsa demadi.",
         kerak="Fa0/1 ga faqat PC1 ulansin. Begona ulansa — port o'chsin.",
         term=("SW1", "config", ["interface fa0/1", "?switchport mode access", "?switchport port-security",
                                 "switchport port-security maximum 1", "switchport port-security mac-address sticky",
                                 "?switchport port-security violation shutdown", "~— Mehmon ulanib, ping qilganda:",
                                 "!%PM-4-ERR_DISABLE: psecure-violation error detected",
                                 "! on Fa0/1, putting Fa0/1 in err-disable state."]),
         hint=["**Qanday topamiz?**",
               "1) port turi — kompyuter uchun: `switchport mode …`",
               "2) himoyani yoqish — inglizcha «port security».",
               "3) buzilsa (violation) — portni o'chir (shutdown)."],
         expl=["`switchport mode access` — «bu port kompyuter uchun». Usiz: `Command rejected`.",
               "`switchport port-security` — turniketni yoqish.",
               "`maximum 1` — bitta propusk · `sticky` — birinchi kelganni eslab qol · "
               "`violation shutdown` — begona kelsa, o'chir.",
               "Tartib: sozlash → PC1 dan ping (MAC eslab qolinadi) → keyin noutbuk."],
         notes_a="Avval holatni ko'rsating (PT): PC1 kabelini o'chiring, Mehmon'ni Fa0/1 ga ulang, ping — ishlaydi. "
                 "Keyin chatga: uchta ?.",
         notes_b="PT: Mehmon'ni uzing, PC1 ni Fa0/1 ga qayta ulang → SW1 da blok → PC1 dan ping 192.168.1.1 "
                 "(MAC eslab qolinadi) → PC1 ni uzib, Mehmon'ni ulang → Mehmon'dan ping → port o'chadi, uch qizil.",
         txt=["! Avval: Mehmon kabelini o'chiring, PC1 ni SW1 Fa0/1 ga qayta ulang. Boshlanishi: SW1(config)#",
              "interface fa0/1", " switchport mode access", " switchport port-security",
              " switchport port-security maximum 1", " switchport port-security mac-address sticky",
              " switchport port-security violation shutdown", " end",
              "! PC1: ping 192.168.1.1 → SW1# show port-security interface fa0/1 → Secure-up",
              "! Keyin PC1 kabelini o'chiring, Mehmon'ni Fa0/1 ga ulang, Mehmon: ping 192.168.1.1 → port o'chadi"]),
    dict(key="m13", num=13, lvl=7, title="port o'chdi — qanday yoqamiz",
         mini=dict(level=7, hl=("SW1",), ips=("PC1", "LAP"), state="pc", red=("SW1-PC1",)),
         now=["SW1#show port-security interface fa0/1", "!Port Status                : Secure-shutdown",
              "Violation Mode             : Shutdown", "Sticky MAC Addresses       : 1",
              "!Security Violation Count   : 1"],
         now_cap="Noutbukni olib, PC1 ni qayta uladik — baribir ishlamaydi: port o'chgan.",
         kerak="PC1 yana ishlasin.",
         term=("SW1", "config", ["interface fa0/1", "?shutdown", "?no shutdown", "end",
                                 "show port-security interface fa0/1", "+Port Status                : Secure-up"]),
         hint=["**Qanday topamiz?**",
               "Port o'zi yoqilmaydi. Admin uni avval o'chiradi, keyin yoqadi — ikki buyruq.",
               "Router portini qaysi buyruq bilan yoqqan edik?"],
         expl=["Avval begonani uzing, o'z kompyuterini ulang.",
               "`shutdown` → `no shutdown` — portni qayta ishga tushirish.",
               "Bank kartasi bloklansa, uni faqat bank ochadi — bu yerda bank = admin."],
         notes_a="Chatga: ikkita ?.",
         notes_b="PT: Mehmon'ni uzing, PC1 ni Fa0/1 ga ulang → blok. Uch to'q sariq bo'lsa — Fast Forward Time. "
                 "PC1 dan ping 192.168.1.1 — ishlaydi.",
         txt=["! Avval: Mehmon kabelini o'chiring, PC1 ni Fa0/1 ga qayta ulang. Boshlanishi: SW1(config)#",
              "interface fa0/1", " shutdown", " no shutdown", " end", "show port-security interface fa0/1"]),
]
MIS_BY = {m["key"]: m for m in MIS}
SLIDE_OF = {}


def wsize(texts, w, size, min_size=10.5):
    """Kenglik bo'yicha eng katta shrift (Consolas ≈ 0.55 em)."""
    n = max((len(t) for t in texts), default=1)
    while size > min_size and n * 0.55 * size / 72 + 0.32 > w:
        size -= 0.5
    return size


def steps(hi, lo):
    return [hi - 0.5 * i for i in range(int((hi - lo) / 0.5) + 1)]


def pair(d, m):
    rows = sim(*m["term"])
    SLIDE_OF[m["key"]] = f"{d.n + 1}–{d.n + 2}"
    mk = dict(m["mini"])
    mk.setdefault("k", {1: 1.2, 2: 1.2, 5: 0.9, 6: 0.9}.get(mk["level"], 1.0))
    paras_b = ["- " + e for e in m["expl"]]
    kp = [f"**2. Kerak:** {m['kerak']}"]
    # o'ng ustun: buyruqlar oynasi qanchalik katta bo'lsa yaxshi, lekin savol/izoh 15–16 pt da sig'sin
    texts = [row_text(r) for r in rows]
    for ts in steps(18, 11):
        tsz = wsize(texts, RW, ts)
        th = len(rows) * tsz * 1.2 / 72 + 0.22
        room = 6.85 - (1.74 + th + 0.15)
        if room >= max(est_h(m["hint"], RW, 16), est_h(paras_b, RW, 15)):
            break
    fs = next((f for f in steps(18, 12.5) if max(est_h(m["hint"], RW, f), est_h(paras_b, RW, f)) <= room), 12.5)
    bh = min(room, max(1.0, max(est_h(m["hint"], RW, fs), est_h(paras_b, RW, fs)) + 0.2))
    for ans in (False, True):
        title = f"{m['lvl']}-daraja · {m['num']}-misol: {m['title']}" if not ans else f"{m['num']}-misol: javob"
        s = d.slide(title, notes=m["notes_b"] if ans else m["notes_a"])
        # chap ustun: sxema, 1. Hozir (ekran + izoh), 2. Kerak
        yb = mini(s, LX, 1.45, LW, **mk)
        lbl(s, LX, yb + 0.04, "1. Hozir")
        now_t = [it[1:] if it[:1] in OUTC else it for it in m["now"]]
        for ss in steps(16, 10.5):
            ssz = wsize(now_t, LW, ss)
            cs = 14 if ssz >= 12 else 13
            ks = 16 if ssz >= 12 else 14.5
            tot = (yb + 0.42 + len(now_t) * ssz * 1.2 / 72 + 0.22 + 0.05
                   + est_h([m["now_cap"]], LW, cs, space=2, margin=0.1) + 0.12 + est_h(kp, LW, ks, margin=0.36) + 0.1)
            if tot <= 6.85:
                break
        else:
            print("  ! chap ustun sig'madi:", title, round(tot, 2))
        y = screen(s, LX, yb + 0.42, LW, m["now"], size=ssz, min_size=ssz)
        y = caption(s, LX, y + 0.05, LW, m["now_cap"], size=cs)
        kh = est_h(kp, LW, ks, margin=0.36) + 0.1
        box(s, LX, y + 0.12, LW, kh, kp, fill=PALE, border=None, size=ks, align="left", anchor="middle",
            margin=0.18)
        # o'ng ustun
        lbl(s, RX, 1.36, "3. Buyruqlar: «?» o'rniga nima yoziladi?" if not ans else "3. Buyruqlar — javob", w=RW)
        y = term(s, RX, 1.74, RW, rows, ans, size=tsz, min_size=tsz) + 0.15
        if not ans:
            ask_box(s, RX, y, RW, bh, m["hint"], size=fs)
        else:
            note_box(s, RX, y, RW, bh, paras_b, size=fs)


def xato(d, title, cards, notes, code_size=12):
    for ans in (False, True):
        s = d.slide(title + (" — javob" if ans else ""), notes=None if ans else notes)
        for i, (t_, ln_, sym, a_) in enumerate(cards):
            x = 0.6 + (i % 2) * 6.2
            y = 1.45 + (i // 2) * 2.75
            card(s, x, y, 5.95, 2.6, t_, ln_, sym, a_ if ans else None, code_size=code_size)


# ======================================================================
# Slaydlar
# ======================================================================
def build():
    d = Deck("Kompyuter tarmoqlari · 3-amaliy mashg'ulot (2-versiya)")

    # 1 — sarlavha
    s = d.slide(notes="Packet Tracer ochiq: 3-amaliy_v2_boshlash.pkt. Bugun hamma ish CLI oynasida.")
    text(s, 0.9, 1.45, 7, 0.5, ["Kompyuter tarmoqlari"], size=20, color=BLUE)
    text(s, 0.9, 1.95, 7.2, 0.9, ["3-amaliy mashg'ulot"], size=40, bold=True, color=NAVY)
    text(s, 0.9, 2.9, 6.6, 1.3, ["Switch va router buyruqlar bilan:", "oddiydan murakkabga"], size=28, space=0)
    line(s, 0.95, 4.4, 6.9, 4.4, color=BLUE, width=2)
    text(s, 0.9, 4.55, 6.5, 1.0, ["Parollar, Telnet va SSH, port xavfsizligi",
                                  "Packet Tracer kerak bo'ladi"], size=18, color=GRAY, space=2)
    y = screen(s, 7.9, 1.45, 4.85, ["~SW1 con0 is now available", "", "~Press RETURN to get started.", "",
                                    f"+{BANNER}", "", "~User Access Verification", "", "Password:", "SW1>enable",
                                    "Password:", "SW1#"], size=13)
    caption(s, 7.9, y + 0.1, 4.85, "Dars oxirida switch sizdan parol so'raydi — o'zingiz qo'ygan parolni.",
            color=GRAY)

    # 2 — darajalar
    s = d.slide("Bugungi yo'l: 7 ta daraja",
                notes="Bitta switch'dan boshlaymiz, har darajada tarmoqqa bitta qurilma qo'shiladi. Har misolda avval "
                      "savol (?), keyin javob, keyin Packet Tracer'da birga yozamiz.")
    text(s, 0.6, 1.4, 12.1, 1.0, [
        "Bitta switch'dan boshlab, kichik ofis tarmog'ini to'liq sozlaymiz. Har misolda buyruqlar o'rnida **?** turadi: "
        "nima yozilishini taklifnomaga qarab o'zingiz topasiz, chatga yozasiz.",
        "Keyingi slaydda — javob, keyin Packet Tracer'da birga yozamiz."], size=17, space=4)
    steps = [("1-daraja", "Rejimlar va nom", "1 switch"), ("2-daraja", "Parollar va saqlash", "1 switch"),
             ("3-daraja", "Switch'ga IP", "+ kompyuter"), ("4-daraja", "Telnet: masofadan", "switch + kompyuter"),
             ("5-daraja", "Router va darvoza", "+ router, 2-tarmoq"), ("6-daraja", "SSH: xavfsiz kirish", "router"),
             ("7-daraja", "Port security", "+ begona noutbuk")]
    for i, (h_, t_, q_) in enumerate(steps):
        bh = 1.25 + i * 0.42
        x = 0.6 + i * 1.75
        box(s, x, 6.55 - bh, 1.65, bh, [h_, (t_, {"bold": False, "size": 15, "color": DARK}),
                                        (q_, {"bold": False, "size": 13, "color": GRAY})],
            fill=LIGHT if i < 2 else PALE, border=BLUE, size=16, bold=True, color=NAVY, anchor="top",
            align="left", margin=0.1, space=3)

    # 3 — rejimlar
    s = d.slide("CLI: rejimlar — telefon kabi",
                notes="SW1 ni bosing → CLI yorlig'i → Enter. Taklifnomani ko'rsating: Switch>. "
                      "'Bugun har buyruqdan keyin shu belgiga qaraymiz — u qayerda turganimizni aytadi.'")
    steps = [("Switch>", "Foydalanuvchi rejimi: **qulflangan telefon** — ko'rasiz, lekin o'zgartira olmaysiz."),
             ("Switch#", "Imtiyozli rejim: **ochilgan telefon** — hammasini ko'rasiz (`show`), saqlaysiz."),
             ("Switch(config)#", "Sozlash rejimi: **Sozlamalar** ilovasi — nom, parollar."),
             ("Switch(config-if)#", "Bitta port yoki eshik: **Sozlamalar → Wi-Fi**. Yana: `(config-line)#`.")]
    arrows = [("enable", "disable"), ("configure terminal", "end"), ("interface …  /  line …", "exit")]
    y = 1.5
    for i, (pr, desc) in enumerate(steps):
        box(s, 0.6, y, 6.4, 0.86, [(pr, {"font": MONO, "size": 18, "bold": True, "color": NAVY}),
                                   (desc, {"size": 14})],
            fill=LIGHT if i else WHITE, border=BLUE, align="left", anchor="middle", margin=0.18, space=1)
        if i < 3:
            dn, up = arrows[i]
            line(s, 1.0, y + 0.88, 1.0, y + 1.28, color=BLUE, width=1.75, end_arrow=True)
            text(s, 1.12, y + 0.9, 2.9, 0.36, [f"`{dn}`"], size=14, color=NAVY, space=0)
            line(s, 4.3, y + 1.28, 4.3, y + 0.88, color=GRAY, width=1.5, end_arrow=True)
            text(s, 4.42, y + 0.9, 2.5, 0.36, [f"`{up}`"], size=14, color=GRAY, space=0)
        y += 1.3
    lbl(s, 7.4, 1.45, "Taklifnoma qayerdaligingizni aytadi", w=5.4)
    tb = text(s, 7.4, 1.9, 5.4, 0.7, [""], size=30, font=MONO)
    p = tb.text_frame.paragraphs[0]
    for t_, c_ in (("SW1", NAVY), ("(config-if)", BLUE), ("#", ORANGE)):
        r = p.add_run()
        r.text = t_
        r.font.size = Pt(30)
        r.font.bold = True
        r.font.name = MONO
        r.font.color.rgb = rgb(c_)
    text(s, 7.4, 2.65, 5.4, 1.3, ["**SW1** — qurilma nomi (`hostname`)",
                                  "**(config-if)** — rejim: port sozlanyapti",
                                  "**#** — o'zgartirish mumkin; **>** — faqat ko'rish"], size=15, space=3)
    box(s, 7.4, 4.05, 5.35, 2.5, ["**CLI qayerda:** qurilmani bosing → **CLI** yorlig'i → Enter.",
                                  "`?` — shu joyda nima yozish mumkin.",
                                  "**Tab** — so'zni to'ldiradi: `conf` → `configure`.",
                                  "**↑** — oldingi buyruq qaytadi.",
                                  "Qisqartma: `en` = `enable`, `conf t` = `configure terminal`."],
        fill=PALE, border=None, size=15, align="left", anchor="middle", margin=0.22, space=6)

    # 1-daraja
    pair(d, MIS_BY["m1"])
    pair(d, MIS_BY["m2"])
    xato(d, "Xatoni toping: buyruq ishlamayapti", [
        ("1-holat", ["Switch>configure terminal", ("       ^", RED), ("% Invalid input detected at '^' marker.", RED)],
         "Sozlash rejimiga kirmayapti.", ["`>` da sozlash yo'q. Avval `enable`, keyin `configure terminal`."]),
        ("2-holat", ["SW1#hostname SW2", ("    ^", RED), ("% Invalid input detected at '^' marker.", RED)],
         "Nomni o'zgartirmoqchi edi.", ["`hostname` — `(config)#` da. Avval `configure terminal`."]),
        ("3-holat", ["SW1(config)#show running-config", ("            ^", RED),
                     ("% Invalid input detected at '^' marker.", RED)],
         "Sozlamani ko'rmoqchi edi.", ["`show` — `#` da. Yoki shu joyning o'zida: `do show running-config`."]),
        ("4-holat", ["SW1#shw run", ('Translating "shw"...domain server (255.255.255.255)', GRAY)],
         "Ekran 5–10 soniya qotib qoldi.",
         ["Xato so'zni kompyuter nomi deb izladi. Oldini olish: `(config)#` da `no ip domain-lookup`."]),
    ], notes="Chatga: har holatda nima xato? 1 daqiqa. Ishora: taklifnomadagi belgiga qarang.")

    # 2-daraja
    pair(d, MIS_BY["m3"])
    poll(d, "So'rovnoma 1", "Konsolga `password cisco` yozildi, `login` esa yozilmadi. Nima bo'ladi?",
         ["A) Kirishda parol so'raladi", "B) Parol so'ralmaydi — hamma kiradi",
          "C) `% Incomplete command.` chiqadi", "D) Konsol bloklanadi"], HINT,
         notes="Javob: B. Parol yozilgan, lekin login bo'lmasa tekshirilmaydi.")
    pair(d, MIS_BY["m4"])
    pair(d, MIS_BY["m5"])

    # 3–4-daraja
    pair(d, MIS_BY["m6"])
    pair(d, MIS_BY["m7"])

    # 5-daraja
    s = d.slide("5-daraja: router qo'shamiz — 2-amaliydagi tarmoq",
                notes="Faylda R1, SW2 va PC2 bor edi — endi ular ham ishga tushadi. Router hali sozlanmagan: "
                      "uchlari qizil. Manzillar 2-amaliydagi 1-misoldan.")
    mini(s, 0.6, 1.55, 6.2, level=5, ips=("R1", "SW1", "PC1", "PC2"), k=1.15, size=13, sub=12)
    atable(s, 7.1, 1.5, 5.65, [["Qurilma", "Manzil", "Gateway"], ["R1  G0/0", A["R1g0"], "—"],
                               ["R1  G0/1", A["R1g1"], "—"], ["SW1  Vlan1", A["SW1"], A["R1g0"]],
                               ["PC1", A["PC1"], A["R1g0"]], ["PC2", A["PC2"], A["R1g1"]],
                               ["Mehmon (7-daraja)", A["LAP"], A["R1g0"]]],
           [2.1, 1.8, 1.75], size=15, row_h=0.42, aligns="lll")
    text(s, 7.1, 4.55, 5.65, 0.4, [f"Mask hammasida: {MASK}."], size=14, color=GRAY)
    box(s, 0.6, 5.1, 12.15, 1.45, [
        "**Packet Tracer'da (faylda bor):** R1 — 2911, SW2 — 2960, PC2. Ulanish 2-amaliydagidek: "
        "R1 G0/0 → SW1 G0/1, R1 G0/1 → SW2 G0/1.",
        "Kompyuterlarga IP berilgan. **Router hali sozlanmagan** — uni endi faqat buyruqlar bilan sozlaymiz."],
        fill=PALE, border=None, size=16, align="left", anchor="middle", margin=0.25, space=6)
    pair(d, MIS_BY["m8"])
    pair(d, MIS_BY["m9"])
    poll(d, "So'rovnoma 2", "Switch'ga o'z tarmog'idagi kompyuterdan ping bor, boshqa tarmoqdagidan yo'q. "
                            "Switch'da nima yetishmaydi?",
         ["A) `no shutdown` (Vlan1 da)", "B) `line vty` paroli", "C) `enable secret`", "D) `ip default-gateway`"],
         HINT, notes="Javob: D. Vlan1 o'chiq bo'lsa, o'z tarmog'idan ham ping bo'lmasdi.")

    # 6-daraja
    s = d.slide("6-daraja: Telnet — ochiq xat, SSH — yopiq konvert",
                notes="Telnet'da hamma narsa, parol ham, ochiq ketadi. Shuning uchun switch'da Telnet'ni ko'rdik, "
                      "routerda esa faqat SSH.")
    box(s, 0.6, 1.5, 5.85, 2.35, ["**Telnet · 23-port**", "Hamma narsa ochiq matnda ketadi — parol ham.",
                                  "Yo'ldagi har kim o'qiydi: ochiq xatni pochtachi o'qigandek.", "",
                                  ("Password: cisco", {"font": MONO, "size": 16, "color": RED})],
        fill=WHITE, border=LGRAY, size=16, align="left", anchor="top", margin=0.22, space=3)
    box(s, 0.6, 4.05, 5.85, 2.35, ["**SSH · 22-port**", "Hamma narsa shifrlangan.",
                                   "Yo'lda faqat tushunarsiz baytlar: yopiq konvert.", "",
                                   ("7f 3a 91 c2 0b e4 5d 18 a6 …", {"font": MONO, "size": 16, "color": GREEN})],
        fill=WHITE, border=BLUE, size=16, align="left", anchor="top", margin=0.22, space=3)
    atable(s, 6.8, 1.5, 5.95, [["", "Telnet", "SSH"], ["Port", "23", "22"], ["Ma'lumot", "ochiq", "shifrlangan"],
                               ["Kirish", "parol", "foydalanuvchi + parol"],
                               ["Qachon", "faqat o'rganish uchun", "haqiqiy ishda doim"]],
           [1.35, 2.0, 2.6], size=16, row_h=0.55, aligns="lcc", bold={(r, 0) for r in range(1, 5)})
    box(s, 6.8, 4.55, 5.95, 1.85, ["Kafe Wi-Fi'ida Telnet bilan routerga kirsangiz — yon stoldagi odam maxsus "
                                   "dastur bilan parolingizni ko'radi.",
                                   "SSH uchun routerga to'rt narsa kerak: nom (bor), domen, kalit, foydalanuvchi."],
        fill=PALE, border=None, size=15, align="left", anchor="middle", margin=0.22, space=6)
    pair(d, MIS_BY["m10"])
    pair(d, MIS_BY["m11"])

    # 7-daraja
    pair(d, MIS_BY["m12"])
    pair(d, MIS_BY["m13"])
    poll(d, "So'rovnoma 3", "Portda `maximum 1`, `violation shutdown`, PC1 eslab qolingan. Shu portga begona "
                            "noutbuk ulanib, ping qildi. Nima bo'ladi?",
         ["A) Switch qayta yuklanadi", "B) Noutbuk boshqa tarmoqqa tushadi",
          "C) Port o'chadi — PC1 ham ishlamaydi", "D) Noutbuk paketlari jim tashlanadi, port ishlayveradi"],
         HINT, notes="Javob: C. D — protect rejimi (bugun ishlatmadik).")
    xato(d, "Xatoni toping: SSH, port security, saqlash", [
        ("1-holat · R1", ["R1(config)#crypto key generate rsa general-keys modulus 1024",
                          ("% Please define a domain-name first.", RED)],
         "SSH kaliti yaratilmayapti.", ["Avval `ip domain-name fstu.uz`, keyin kalit."]),
        ("2-holat · PC1", ["C:\\>ssh -l Admin 192.168.1.1", "Password:", ("% Login invalid", RED)],
         "Parol to'g'ri yozildi: cisco123.",
         ["Nom katta harf bilan: `Admin` ≠ `admin`. Katta-kichik harf farq qiladi."]),
        ("3-holat · SW1", ["SW1(config-if)#switchport port-security",
                           ("Command rejected: FastEthernet0/1 is a dynamic port.", RED)],
         "Port security yoqilmayapti.", ["Avval `switchport mode access`."]),
        ("4-holat · SW1", [("Press RETURN to get started!", GRAY), "", ("Switch>", RED)],
         "Kecha hammasi sozlangan edi. Bugun yoqildi — nom ham, parol ham yo'q.",
         ["Saqlanmagan. Har ishdan keyin: `copy running-config startup-config`."]),
    ], notes="Chatga: har holatda nima xato? 1 daqiqa.", code_size=11)

    # shpargalka
    s = d.slide("Qaysi buyruq qayerda yoziladi",
                notes="Uy vazifasida shu jadvalga qarab ishlashsin. % Invalid input chiqsa — birinchi navbatda "
                      "taklifnomaga qarash.")
    atable(s, 0.6, 1.45, 12.15, [
        ["Taklifnoma", "Qanday kiriladi", "Bugungi buyruqlar"],
        ["`SW1>`", "boshlanishi", "`enable`"],
        ["`SW1#`", "`enable`", "`configure terminal`, `show …`, `copy running-config startup-config`"],
        ["`SW1(config)#`", "`configure terminal`",
         "`hostname`, `enable secret`, `service password-encryption`, `banner motd`, `no ip domain-lookup`, "
         "`ip default-gateway`, `ip domain-name`, `crypto key generate rsa …`, `username … secret …`, "
         "`ip ssh version 2`"],
        ["`SW1(config-line)#`", "`line console 0`, `line vty 0 15`",
         "`password`, `login`, `login local`, `transport input ssh`"],
        ["`SW1(config-if)#`", "`interface vlan 1`, `g0/0`, `fa0/1`",
         "`ip address`, `no shutdown`, `shutdown`, `switchport mode access`, `switchport port-security …`"]],
        [2.45, 2.75, 6.95], size=15, row_h=0.66, aligns="lll")
    box(s, 0.6, 5.85, 12.15, 0.75, ["`exit` — bir qadam orqaga  ·  `end` — to'g'ri `#` ga  ·  "
                                   "`do …` — `(config)` ichidan `show`  ·  `?` — yordam"],
        fill=PALE, border=None, size=16, align="left", anchor="middle", margin=0.25)

    # uy vazifasi
    s = d.slide("Uy vazifasi: bugungi tarmoq — o'z familiyangiz bilan",
                notes="LMS'da 13-hafta → 13-amaliy mashg'ulot topshirig'i. Manzillar jadvalda tayyor.")
    atable(s, 0.6, 1.45, 12.15, [
        ["Qadam", "Nima qilasiz", "Daraja"],
        ["1", "Uchala qurilmada: nom `Familiya-R1`, `-SW1`, `-SW2`; parollar `cisco` va `class`; "
              "shifrlash; banner", "1–2"],
        ["2", "R1 portlari; SW1 va SW2 ga Vlan1 manzili va `ip default-gateway`", "3, 5"],
        ["3", "SSH uchala qurilmada: foydalanuvchi — familiyangiz, parol `cisco123`", "6"],
        ["4", "Port security: SW1 Fa0/1 va Fa0/2, noutbuk bilan sinov", "7"],
        ["5", "Saqlash; `.pkt` + 4 ta skrinshot → `Familiya_13-amaliy.zip`", "2"]],
        [1.0, 9.6, 1.55], size=15, row_h=0.5, aligns="clc")
    box(s, 0.6, 4.75, 12.15, 1.8, [
        "**Manzillar uyda boshqacha:** 192.168.**N**.0/26 va 192.168.**N**.64/26 (mask 255.255.255.192 — "
        "2-amaliydagi «quti 64»). Jadval topshiriqda tayyor, hisoblash shart emas.",
        "**Muddat:** seshanba, 22-dekabr, 23:59 · LMS → 13-hafta → «13-amaliy mashg'ulot topshirig'i»"],
        fill=PALE, border=None, size=17, align="left", anchor="middle", margin=0.25, space=8)

    # xulosa
    s = d.slide("Bugun nimani o'rgandik")
    text(s, 0.8, 1.5, 11.9, 3.6, [
        "# Taklifnoma qayerdaligingizni aytadi: `>` → `enable` → `#` → `configure terminal` → `(config)#`.",
        "# Uch qulf: konsol (`line console 0`), masofa (`line vty`), `#` (`enable secret`). "
        "Ochiq parollarni `service password-encryption` yashiradi.",
        "# Switch'ga IP — `interface vlan 1` va `ip default-gateway`. Router porti — `ip address` va `no shutdown`.",
        "# Masofadan — faqat SSH: domen, kalit, foydalanuvchi, `login local`, `transport input ssh`.",
        "# Port security: access, sticky, shutdown. Har ishdan keyin — saqlash."], size=19, space=10)
    box(s, 0.8, 5.25, 11.9, 1.3, ["**Keyingi dars — 4-amaliy: VLAN** — bitta switch'da bir nechta alohida tarmoq."],
        fill=PALE, border=None, size=18, align="left", margin=0.25, space=6)
    return d


# ======================================================================
# buyruqlar.txt
# ======================================================================
def write_txt(path):
    L = ["! ============================================================================",
         "! KT 3-amaliy (2-versiya) — namoyish buyruqlari (Packet Tracer CLI)",
         "! Qurilma → CLI → blokni nusxalab, oyna pastidagi Paste tugmasini bosing.",
         "! \"!\" bilan boshlangan qatorlar — izoh, ularni nusxalash shart emas.",
         "! Password: so'ralsa — parolni o'zingiz yozing (cisco, class, cisco123).",
         f"! Manzillar: 192.168.1.0/24 — R1 G0/0 {A['R1g0']}, SW1 {A['SW1']}, PC1 {A['PC1']}, Mehmon {A['LAP']};",
         f"!            192.168.2.0/24 — R1 G0/1 {A['R1g1']}, PC2 {A['PC2']}. Mask {MASK}.",
         "! ============================================================================", ""]
    for m in MIS:
        dev_ = "R1" if m["term"][0] in ("R1", "Router") else "SW1"
        L.append(f"! ---- {m['num']}-misol (sl. {SLIDE_OF[m['key']]}) · {dev_}: {m['title']}")
        L += m["txt"]
        L.append("")
    L += ["! ---- Oxirida: SW1 va R1 da saqlash (# rejimida)", "copy running-config startup-config", "",
          "! ---- Tekshirish buyruqlari (# rejimida)", "show running-config", "show ip interface brief",
          "show ip ssh", "show port-security interface fa0/1", "",
          "! ---- Kompyuterlarda (Desktop → Command Prompt)",
          "! ping 192.168.1.2            telnet 192.168.1.2", "! ssh -l admin 192.168.1.1", ""]
    path.write_text("\n".join(L), encoding="utf-8")
    return path


if __name__ == "__main__":
    d = build()
    OUT.mkdir(parents=True, exist_ok=True)
    print("txt", write_txt(OUT / "buyruqlar.txt"))
    if SHRUNK:
        print("kod shrifti kichraytirildi (oldin, keyin, belgilar, kenglik):", sorted(set(SHRUNK)))
    p = d.save(OUT / "slaydlar.pptx")
    if "--no-pdf" not in sys.argv:
        export_pdf(p, p.with_suffix(".pdf"))
    for i, sl in enumerate(d.prs.slides, 1):
        ttl = next((sh.text_frame.text for sh in sl.shapes if sh.has_text_frame and sh.text_frame.text.strip()), "")
        print(f"{i:2d}  {ttl[:90]}")
    print("ok", p, d.n, "slayd")
