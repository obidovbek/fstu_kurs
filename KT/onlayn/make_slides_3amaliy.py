# -*- coding: utf-8 -*-
"""KT 3-amaliy slaydlari (kurs 22, o'zbekcha): switch va router CLI, parollar, Telnet/SSH, port security.

Har misol ikki slaydda (A va B) — MB 3–4-amaliy uslubida:
  A: 1) Holat — tarmoq va hozirgi ekran; 2) Kerakli natija; 3) Qanday qilinadi — bo'sh, savol bilan.
  B: xuddi shu, 3-qismda buyruqlar.
Buyruqlarning taklifnomasi (Switch>, SW1(config)# ...) kichik simulyator bilan hisoblanadi, shuning uchun
slayddagi va buyruqlar.txt dagi buyruqlar bir xil.

Chiqish matnlari Packet Tracer 9.0.1 dan: LMS'dagi eski qo'llanmalar skrinshotlari (KT/9-dars 12-, 13-amaliy,
KT/13-dars 19-amaliy) va PacketTracer.exe ichidagi xabar satrlari bilan solishtirilgan.

Ishga tushirish:  python -X utf8 KT/onlayn/make_slides_3amaliy.py [--no-pdf]
Natija: KT/onlayn/3-amaliy/slaydlar.pptx + .pdf, buyruqlar.txt
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from pptx_kit import (BLUE, DARK, GRAY, GREEN, LGRAY, LIGHT, NAVY, ORANGE, PALE, RED, WHITE, YELLOW,
                      Deck, box, export_pdf, line, poll, table, text)
from pptx_kit import code as _code

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "KT/onlayn/3-amaliy"
HINT = "Javobni BBB so'rovnomasida belgilang."
HL = "FFE699"            # sariq — shu misolda ishlaydigan qurilma
MASK = "255.255.255.192"

# ======================================================================
# Buyruqlar: taklifnoma simulyatori
# ======================================================================
PROMPT = {"user": ">", "priv": "#", "config": "(config)#", "if": "(config-if)#", "line": "(config-line)#"}
UP = {"if": "config", "line": "config", "config": "priv", "priv": "user", "user": "user"}


def cli(host, mode, items):
    """items: '~matn' — qurilma chiqishi (kulrang), '!matn' — xato (qizil), '*buyruq' — asosiy (ko'k),
    oddiy satr — buyruq. Natija: (satrlar, host, mode); satr = (matn, rang, buyruq|None, rejim)."""
    out = []
    for it in items:
        if it.startswith("~"):
            out.append((it[1:], GRAY, None, mode))
            continue
        if it.startswith("!"):
            out.append((it[1:], RED, None, mode))
            continue
        col = DARK
        if it.startswith("*"):
            it, col = it[1:], NAVY
        out.append((host + PROMPT[mode] + it, col, it, mode))
        w = it.split()
        if it == "enable":
            mode = "priv"
        elif it == "disable":
            mode = "user"
        elif it in ("configure terminal", "conf t"):
            mode = "config"
        elif w[0] in ("interface", "int"):
            mode = "if"
        elif w[0] == "line":
            mode = "line"
        elif it == "exit":
            mode = UP[mode]
        elif it == "end":
            mode = "priv"
        elif w[0] == "hostname":
            host = w[1]
    return out, host, mode


# Namoyish tartibi: (kalit, qurilma, boshlang'ich host, rejim, sarlavha, buyruqlar)
DEMO = [
    ("sw_name", "SW1", "Switch", "user", "nom (hostname)", [
        "enable", "configure terminal", "~Enter configuration commands, one per line.  End with CNTL/Z.",
        "*hostname SW1", "no ip domain-lookup"]),
    ("sw_pass", "SW1", "SW1", "config", "konsol paroli va enable secret", [
        "*line console 0", "*password cisco", "*login", "exit", "*enable secret class", "end", "exit"]),
    ("sw_enc", "SW1", "SW1", "config", "parollarni yashirish va ogohlantirish", [
        "*service password-encryption", "*banner motd #Faqat ruxsat etilganlar uchun!#"]),
    ("sw_save", "SW1", "SW1", "priv", "saqlash", [
        "*copy running-config startup-config", "~Destination filename [startup-config]?",
        "~Building configuration...", "~[OK]"]),
    ("r_if", "R1", "Router", "config", "router: nom va interfeyslar", [
        "hostname R1", "no ip domain-lookup", "*interface g0/0", f"*ip address 192.168.10.1 {MASK}", "*no shutdown",
        "~%LINK-5-CHANGED: Interface GigabitEthernet0/0, changed state to up",
        "interface g0/1", f"ip address 192.168.10.65 {MASK}", "no shutdown"]),
    ("sw_svi", "SW1", "SW1", "config", "switch'ga IP (Vlan1)", [
        "*interface vlan 1", f"*ip address 192.168.10.2 {MASK}", "*no shutdown",
        "~%LINK-5-CHANGED: Interface Vlan1, changed state to up",
        "~%LINEPROTO-5-UPDOWN: Line protocol on Interface Vlan1,", "~ changed state to up"]),
    ("sw_vty", "SW1", "SW1", "config", "Telnet: masofaviy kirish paroli", [
        "*line vty 0 15", "*password cisco", "*login"]),
    ("sw_gw", "SW1", "SW1", "config", "switch'ning darvozasi", [
        "*ip default-gateway 192.168.10.1"]),
    ("r_ssh", "R1", "R1", "config", "router: SSH", [
        "enable secret class", "*ip domain-name fstu.uz", "*crypto key generate rsa general-keys modulus 1024",
        "*username admin secret cisco123", "line vty 0 4", "*login local", "*transport input ssh", "exit",
        "ip ssh version 2"]),
    ("sw_ps", "SW1", "SW1", "config", "port security (Fa0/1)", [
        "interface fa0/1", "*switchport mode access", "*switchport port-security",
        "*switchport port-security maximum 1", "*switchport port-security mac-address sticky",
        "*switchport port-security violation shutdown"]),
    ("sw_ps_fix", "SW1", "SW1", "config", "port security: portni qayta yoqish", [
        "interface fa0/1", "*shutdown", "*no shutdown"]),
]
DEMO_BY = {k[0]: k for k in DEMO}


def cl(key, upto=None):
    """Kalit bo'yicha slayd uchun satrlar [(matn, rang)]."""
    _, _, host, mode, _, items = DEMO_BY[key]
    rows, _, _ = cli(host, mode, items[:upto] if upto else items)
    return [(t, c) for t, c, _, _ in rows]


# ======================================================================
# Yordamchilar (MB 4-amaliy generatoridagidek)
# ======================================================================
LX, LW = 0.6, 5.9          # chap ustun: 1. Holat
RX, RW = 6.85, 5.9         # o'ng ustun: 2. Kerakli natija, 3. Qanday qilinadi
LBL_Y, TOP = 1.36, 1.76
SHRUNK = []


def fit_size(lines, w, size, min_size=10.0):
    """Consolas: belgi kengligi ≈ 0.55 em. Eng uzun satr sig'maguncha shriftni kichraytiradi."""
    n = max((len(ln[0] if isinstance(ln, tuple) else ln) for ln in lines), default=1)
    s0 = size
    while size > min_size and n * 0.55 * size / 72 + 0.32 > w:
        size -= 0.5
    if size != s0:
        SHRUNK.append((s0, size, n, round(w, 2)))
    return size


def code_h(n, size):
    return n * size * 1.2 / 72 + 0.22


def code(s, x, y, w, lines, size=13, min_size=10.0, h=None):
    size = fit_size(lines, w, size, min_size)
    hh = h or code_h(len(lines), size)
    _code(s, x, y, w, hh, lines, size=size)
    return y + hh


def BRIEF(intf, ip, status, proto, ipw=15, stw=9):
    """show ip interface brief satri (OK? va Method ustunlarisiz)."""
    return f"{intf:<20}{ip:<{ipw}}{status:<{stw}}{proto}"


def lbl(s, x, y, t, w=6.0, size=15, color=BLUE):
    text(s, x, y, w, 0.36, [t], size=size, bold=True, color=color, space=0)


def caption(s, x, y, w, t, size=13, color=GRAY, h=0.45):
    text(s, x, y, w, h, t if isinstance(t, list) else [t], size=size, color=color, space=2)


def ask(s, y, hint, x=RX, w=RW, h=None):
    lbl(s, x, y, "3. Qanday qilinadi", w=w)
    h = h or min(1.5, 6.8 - y - 0.4)
    box(s, x, y + 0.4, w, h, ["**Qanday yozamiz?**", hint], fill=WHITE, border=BLUE, dash=True, size=15,
        align="left", anchor="middle", margin=0.2, space=4)


def how(s, y, lines, notes=None, size=13, notes_size=13, x=RX, w=RW):
    lbl(s, x, y, "3. Qanday qilinadi", w=w)
    bottom = code(s, x, y + 0.4, w, lines, size=size)
    if notes:
        text(s, x, bottom + 0.08, w, max(0.4, 6.9 - (bottom + 0.08)), notes, size=notes_size, space=3)
    return bottom


def out(*items):
    """Chiqish satrlari: '~' — kulrang, '!' — qizil, '*' — ko'k, oddiy — qora."""
    res = []
    for it in items:
        if it.startswith("~"):
            res.append((it[1:], GRAY))
        elif it.startswith("!"):
            res.append((it[1:], RED))
        elif it.startswith("*"):
            res.append((it[1:], NAVY))
        else:
            res.append((it, DARK))
    return res


# ---------------- tarmoq sxemasi ----------------
def node(s, cx, cy, label, kind, hl=False, off=False, size=12, k=1.0, dashed=False):
    w, h = {"r": (1.1, 0.42), "sw": (1.0, 0.38), "pc": (0.98, 0.38)}[kind]
    w, h = w * k, h * k
    if kind == "pc":
        fill, col, border, shape = LIGHT, NAVY, BLUE, "round"
    else:
        fill, col, border, shape = NAVY, WHITE, NAVY, ("oval" if kind == "r" else "rect")
    if hl:
        fill, col, border = HL, DARK, ORANGE
    if off:
        fill, col, border = WHITE, GRAY, LGRAY
    box(s, cx - w / 2, cy - h / 2, w, h, [label], fill=fill, border=border, size=size, bold=True, color=col,
        shape=shape, bw=1.25, dash=dashed)
    return w, h


def _edge(p, q, w, h, gap=0.07):
    """p markazli w×h qutining chegarasidan q tomonga gap masofadagi nuqta."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    ln = math.hypot(dx, dy) or 1
    t = min((w / 2) / abs(dx) if dx else 9e9, (h / 2) / abs(dy) if dy else 9e9)
    t += gap / ln
    return p[0] + dx * t, p[1] + dy * t


def topo(s, x, y, w=LW, hl=(), names=None, ips=True, laptop=False, dots=None, k=1.0, size=12, sub=11):
    """Kichik sxema: R1, SW1, SW2, PC0, PC1, PC2 (laptop=True — PC0 o'rnida Laptop0).
    hl — sariq qurilmalar; names — boshqa yozuv ({'R1': 'Router'}); dots — {'r-sw1': RED, ...}."""
    nm = {"R1": "R1", "SW1": "SW1", "SW2": "SW2", "PC0": "PC0", "PC1": "PC1", "PC2": "PC2", "LAP": "Laptop0"}
    nm.update(names or {})
    P = {"R1": (x + w * 0.5, y + 0.26 * k), "SW1": (x + w * 0.27, y + 0.96 * k),
         "SW2": (x + w * 0.76, y + 0.96 * k), "PC0": (x + w * 0.11, y + 1.66 * k),
         "PC1": (x + w * 0.43, y + 1.66 * k), "PC2": (x + w * 0.76, y + 1.66 * k)}
    kind = {"R1": "r", "SW1": "sw", "SW2": "sw", "PC0": "pc", "PC1": "pc", "PC2": "pc", "LAP": "pc"}
    first = "LAP" if laptop else "PC0"
    if laptop:
        P["LAP"] = P["PC0"]
    links = [("r-sw1", "R1", "SW1"), ("r-sw2", "R1", "SW2"), ("sw1-pc0", "SW1", first),
             ("sw1-pc1", "SW1", "PC1"), ("sw2-pc2", "SW2", "PC2")]
    sizes = {n: tuple(v * k for v in {"r": (1.1, 0.42), "sw": (1.0, 0.38), "pc": (0.98, 0.38)}[kind[n]])
             for n in P}
    for key, a, b in links:
        line(s, *P[a], *P[b], color=DARK, width=1.5)
    for n in ["R1", "SW1", "SW2", first, "PC1", "PC2"]:
        node(s, *P[n], nm[n], kind[n], hl=n in hl, size=size, k=k)
    for key, a, b in links:
        col = (dots or {}).get(key)
        if col:
            for p, q in ((P[a], P[b]), (P[b], P[a])):
                ex, ey = _edge(p, q, *sizes[a if p == P[a] else b])
                box(s, ex - 0.055, ey - 0.055, 0.11, 0.11, None, fill=col, border=col, shape="oval")
    if ips:
        r, s1, s2 = P["R1"], P["SW1"], P["SW2"]
        text(s, x, (r[1] + s1[1]) / 2 - 0.2, (r[0] + s1[0]) / 2 - x - 0.05, 0.35, ["G0/0  .1"], size=sub,
             color=BLUE, bold=True, align="right", space=0)
        text(s, (r[0] + s2[0]) / 2 + 0.08, (r[1] + s2[1]) / 2 - 0.2, 1.6, 0.35, ["G0/1  .65"], size=sub,
             color=BLUE, bold=True, space=0)
        text(s, x - 0.05, s1[1] - 0.17, s1[0] - x - 0.5 * k - 0.05, 0.35, ["Vlan1 .2"], size=sub, color=GRAY,
             align="right", space=0)
        for n, ip in ((first, ".20" if laptop else ".10"), ("PC1", ".11"), ("PC2", ".74")):
            px, py = P[n]
            text(s, px - 0.6, py + 0.19 * k, 1.2, 0.3, [ip], size=sub, color=GRAY, align="center", space=0)
    return y + 2.0 * k


# ======================================================================
# Slaydlar
# ======================================================================
SLIDE_OF = {}


def pair(d, title, notes, holat, natija, hint, b_lines, b_notes=None, b_size=13, how_y=None):
    """A va B slaydlar. holat(s), natija(s) — chizuvchi funksiyalar; natija oxirgi y ni qaytaradi."""
    for k in DEMO_BY:
        if cl(k) == b_lines:
            SLIDE_OF[k] = f"{d.n + 1}–{d.n + 2}"
    for st in "AB":
        s = d.slide(title, notes=notes)
        lbl(s, LX, LBL_Y, "1. Holat")
        holat(s)
        lbl(s, RX, LBL_Y, "2. Kerakli natija")
        y = natija(s)
        y = how_y or max(y + 0.12, 3.9)
        if st == "A":
            ask(s, y, hint)
        else:
            how(s, y, b_lines, notes=b_notes, size=b_size)


def build():
    d = Deck("Kompyuter tarmoqlari · 3-amaliy mashg'ulot")

    # 1 — sarlavha
    s = d.slide()
    text(s, 0.9, 1.55, 7, 0.5, ["Kompyuter tarmoqlari"], size=20, color=BLUE)
    text(s, 0.9, 2.05, 7.2, 0.9, ["3-amaliy mashg'ulot"], size=40, bold=True, color=NAVY)
    text(s, 0.9, 3.0, 6.8, 1.3, ["Switch va routerni buyruqlar bilan sozlaymiz"], size=28, space=0)
    line(s, 0.95, 4.35, 7.5, 4.35, color=BLUE, width=2)
    text(s, 0.9, 4.5, 6.6, 1.3, ["Parollar, Telnet va SSH, port xavfsizligi.",
                                 "2-amaliydagi tarmoq — endi Config oynasisiz, faqat CLI."],
         size=18, color=GRAY, space=2)
    code(s, 7.9, 1.45, 4.85, out("~SW1 con0 is now available", "", "~Press RETURN to get started.", "",
                                 "Faqat ruxsat etilganlar uchun!", "", "~User Access Verification", "",
                                 "*Password:", "SW1>enable", "*Password:", "SW1#"), size=13)
    caption(s, 7.9, 4.45, 4.85, "Dars oxirida switch sizdan parol so'raydi — o'zingiz qo'ygan parolni.", h=0.7)

    # 2 — bugungi tarmoq
    s = d.slide("Bugungi tarmoq: 2-amaliydagidek, endi buyruqlar bilan",
                notes="Kechqurun tayyorlangan 3-amaliy_boshlash.pkt ni oching: qurilmalar ulangan, PC'larga IP "
                      "berilgan, router va switch'lar sozlanmagan. Laptop0 chetda, ulanmagan.")
    topo(s, 0.6, 1.55, w=6.2, k=1.12, size=13, sub=12)
    box(s, 5.35, 3.9, 1.35, 0.42, ["Laptop0"], fill=WHITE, border=GRAY, size=13, bold=True, color=GRAY,
        shape="round", dash=True)
    caption(s, 4.65, 4.35, 2.2, "keyinroq: «begona» .20", size=12)
    rows = [["Qurilma", "Manzil", "Gateway"],
            ["R1  G0/0", "192.168.10.1", "—"], ["R1  G0/1", "192.168.10.65", "—"],
            ["SW1  (Vlan1)", "192.168.10.2", "192.168.10.1"],
            ["PC0", "192.168.10.10", "192.168.10.1"], ["PC1", "192.168.10.11", "192.168.10.1"],
            ["PC2", "192.168.10.74", "192.168.10.65"], ["Laptop0 (begona)", "192.168.10.20", "192.168.10.1"]]
    table(s, 7.15, 1.5, 5.6, rows, [2.0, 1.8, 1.8], size=14, row_h=0.4, aligns="lll", bold_first_col=True)
    caption(s, 7.15, 4.75, 5.6, "Maska hammasida: 255.255.255.192 (/26). SW2 — uy vazifasida.", size=14)
    box(s, 0.6, 5.0, 12.15, 1.6, [
        "**Birga qilamiz:**  2911 router, ikkita 2960 switch, uchta PC — 2-amaliydagidek ulang (Copper Straight-Through).",
        "PC'larga IP: **Desktop → IP Configuration** — jadvaldan. Laptop0 ni hozircha ulamang.",
        "Router va switch'larning **Config** oynasiga kirmang — bugun hammasi **CLI** orqali."],
        fill=PALE, border=None, size=16, align="left", anchor="middle", margin=0.25, space=6)

    # 3 — rejimlar
    s = d.slide("CLI rejimlari — telefon kabi")
    steps = [("Switch>", "Foydalanuvchi rejimi: **qulflangan telefon** — soat va xabarlarni ko'rasiz, "
                         "hech narsani o'zgartira olmaysiz."),
             ("Switch#", "Imtiyozli rejim: **ochilgan telefon** — hamma narsani ko'rasiz (`show`), "
                         "saqlaysiz (`copy`)."),
             ("Switch(config)#", "Sozlash rejimi: **Sozlamalar** ilovasi — nom, parollar."),
             ("Switch(config-if)#", "Bitta port yoki kirish yo'li: **Sozlamalar → Wi-Fi**. "
                                    "Yana: `(config-line)#`.")]
    arrows = [("enable", "disable"), ("configure terminal", "end"), ("interface …  /  line …", "exit")]
    y = 1.5
    for i, (pr, desc) in enumerate(steps):
        box(s, 0.6, y, 6.4, 0.86, [(pr, {"font": "Consolas", "size": 18, "bold": True, "color": NAVY}),
                                   (desc, {"size": 14})],
            fill=LIGHT if i else WHITE, border=BLUE, align="left", anchor="middle", margin=0.18, space=1)
        if i < 3:
            dn, up = arrows[i]
            line(s, 1.0, y + 0.88, 1.0, y + 1.28, color=BLUE, width=1.75, end_arrow=True)
            text(s, 1.12, y + 0.9, 2.9, 0.36, [f"`{dn}`"], size=14, color=NAVY, space=0)
            line(s, 4.3, y + 1.28, 4.3, y + 0.88, color=GRAY, width=1.5, end_arrow=True)
            text(s, 4.42, y + 0.9, 2.5, 0.36, [f"`{up}`"], size=14, color=GRAY, space=0)
        y += 1.3
    table(s, 7.4, 1.5, 5.35, [["Buyruq", "Qayerda yoziladi"],
                              ["`show`, `copy`, `ping`", "`#`"],
                              ["`hostname`, `enable secret`, `banner`", "`(config)#`"],
                              ["`ip address`, `no shutdown`, `switchport`", "`(config-if)#`"],
                              ["`password`, `login`", "`(config-line)#`"]],
          [3.35, 2.0], size=14, row_h=0.46, aligns="ll")
    box(s, 7.4, 4.0, 5.35, 2.55, ["`exit` — bir qadam orqaga (telefondagi «Orqaga»).",
                                  "`end` yoki **Ctrl+Z** — to'g'ri `#` ga («Bosh ekran»).",
                                  "Qayerdaligingizni taklifnomadagi belgi aytadi: `>`, `#` yoki `(config)`.",
                                  "Parol qo'yilsa, `enable` dan keyin `Password:` — telefon PIN-kodi kabi."],
        fill=PALE, border=None, size=15, align="left", anchor="middle", margin=0.22, space=7)

    # 4 — yordam va xatolar
    s = d.slide("CLI bilan ishlash: ?, Tab, qisqartma va xato xabarlari",
                notes="PT'da ko'rsating: Switch# da co? → configure connect copy. Keyin ataylab shw yozing — "
                      "Translating... kutish. Shuning uchun har qurilmada no ip domain-lookup.")
    table(s, 0.6, 1.45, 6.0, [["Yozasiz", "Nima bo'ladi"],
                              ["`?`", "shu joyda nima yozish mumkin — ro'yxat"],
                              ["`co?`", "`co` bilan boshlanadiganlar: configure, connect, copy"],
                              ["`conf` + **Tab**", "so'zni to'ldiradi: `configure`"],
                              ["`en`", "`enable`"],
                              ["`conf t`", "`configure terminal`"],
                              ["`int g0/0`", "`interface GigabitEthernet0/0`"],
                              ["`sh ip int br`", "`show ip interface brief`"],
                              ["`do sh run`", "`(config)` ichida turib `show running-config`"],
                              ["**↑**", "oldingi buyruq qaytadi"]],
          [1.75, 4.25], size=14, row_h=0.47, aligns="ll")
    errs = [("% Invalid input detected at '^' marker.",
             "So'z xato yoki bu rejimda bunday buyruq yo'q. `^` — xato boshlangan joy."),
            ("% Incomplete command.", "Buyruq chala: davomi kerak (masalan, `ip address` dan keyin manzil va maska)."),
            ('% Ambiguous command: "s"', "Qisqartma bir nechta buyruqqa mos: `show`, `ssh`, `setup`. Yana harf qo'shing."),
            ('Translating "shw"...domain server (255.255.255.255)',
             "Xato so'zni kompyuter nomi deb o'yladi — biroz kutasiz. Oldini olish: `no ip domain-lookup`.")]
    y = 1.45
    for msg, why in errs:
        y = code(s, 6.95, y, 5.8, [(msg, RED)], size=13)
        text(s, 6.95, y + 0.02, 5.8, 0.62, [why], size=14, space=0)
        y += 0.72

    # 5–6 — hostname
    def h_name(s):
        topo(s, LX, TOP, hl=("SW1", "SW2"), ips=False)
        for i, dn in enumerate(("SW1", "SW2")):
            x = LX + i * 3.05
            caption(s, x, 3.92, 2.85, f"{dn} → CLI", size=13, h=0.32)
            y = code(s, x, 4.25, 2.85, out("Switch>enable", "*Switch#"), size=14)
        caption(s, LX, y + 0.12, LW, ["Rasmda SW1 va SW2 (Display Name), CLI'da esa ikkalasi ham `Switch#`. "
                                      "Uchta oyna ochiq bo'lsa — qaysi biri qaysi? Xato oynada sozlash oson."],
                size=14, color=DARK, h=1.0)

    def n_name(s):
        for i, dn in enumerate(("SW1", "SW2", "R1")):
            x = RX + i * 2.0
            caption(s, x, TOP - 0.02, 1.85, f"{dn} → CLI", size=13, h=0.32)
            y = code(s, x, TOP + 0.3, 1.85, out(f"*{dn}#"), size=14)
        caption(s, RX, y + 0.1, RW, "Har qurilma o'zini o'z nomi bilan ataydi. Nom SSH kalitida ham kerak bo'ladi.",
                size=13, h=0.6)
        return y + 0.65

    pair(d, "Ikkala switch ham «Switch» — qaysi oyna qaysi?",
         "SW1 ni bosing → CLI → Enter. Hammasini o'zingiz yozing, talabalar parallel. "
         "no ip domain-lookup — 4-slayddagi Translating kutishining oldini oladi.",
         h_name, n_name,
         "Nom qaysi rejimda o'zgaradi: `>`, `#` yoki `(config)#`? Buyruq — inglizcha «xost nomi».",
         cl("sw_name"),
         ["Nom Enter bosilishi bilan o'zgaradi. PT'dagi rasm ostidagi yozuv (Display Name) — boshqa narsa.",
          "`no ip domain-lookup` — xato so'zni kompyuter nomi deb izlamasin."])

    # 7–8 — konsol paroli va enable secret
    def h_pass(s):
        topo(s, LX, TOP, hl=("SW1",), ips=False)
        y = code(s, LX, 3.95, LW, out("~Press RETURN to get started.", "", "SW1>enable", "SW1#configure terminal",
                                      "SW1(config)#"))
        caption(s, LX, y + 0.08, LW, ["Konsol kabelini ulagan **har kim** ikki buyruqda sozlash rejimiga kiradi.",
                                      "Server xonasiga kirgan begona odam ham."], size=14, color=DARK, h=1.0)

    def n_pass(s):
        y = code(s, RX, TOP, RW, out("~Press RETURN to get started.", "",
                                     "~User Access Verification", "", "*Password:", "SW1>enable", "*Password:",
                                     "SW1#"))
        caption(s, RX, y + 0.04, RW, "Ikki qulf: kirishga — konsol paroli, `#` ga — enable secret.", h=0.4)
        return y + 0.4

    pair(d, "Switch'ga kim xohlasa kiradi",
         "Tekshirish: end → exit → Enter → Password: cisco → enable → Password: class. "
         "Parol yozilganda ekranda ko'rinmaydi.",
         h_pass, n_pass,
         "Kirishga: `line console 0` ichida parol va yana bitta so'z — «parol so'ra». `#` ga: `enable …`.",
         cl("sw_pass"),
         ["`login` — «kirishda parol so'ra». Usiz parol yoziladi, lekin so'ralmaydi.",
          "Parol yozilganda ekranda ko'rinmaydi — bu normal."])

    # 9 — so'rovnoma 1
    poll(d, "So'rovnoma 1", "Konsolga `password cisco` yozildi, `login` esa yozilmadi. Nima bo'ladi?",
         ["A) Kirishda parol so'raladi", "B) Parol so'ralmaydi — hamma kiradi",
          "C) `% Incomplete command.` chiqadi", "D) Konsol bloklanadi"], HINT,
         notes="Javob: B. Parol yozilgan, lekin login bo'lmasa tekshirilmaydi.")

    # 10–11 — service password-encryption + banner
    def h_enc(s):
        topo(s, LX, TOP, hl=("SW1",), ips=False)
        y = code(s, LX, 3.95, LW, out("SW1#show running-config", "~...", "hostname SW1", "~!",
                                      "enable secret 5 $1$mERr$9cTjUIEqNGurQiFU.ZeCi1", "~!", "line con 0",
                                      "!" + " password cisco", " login"), size=12)
        caption(s, LX, y + 0.05, LW, ["enable secret yashirin, konsol paroli — ochiq. Ekranni ulashsangiz "
                                      "(BBB'da hozir ham!) hamma o'qiydi."], size=13, color=DARK, h=0.75)

    def n_enc(s):
        y = code(s, RX, TOP, RW, out("line con 0", "* password 7 0822455D0A16", " login"))
        y = code(s, RX, y + 0.12, RW, out("*Faqat ruxsat etilganlar uchun!", "", "~User Access Verification", "",
                                          "Password:"))
        caption(s, RX, y + 0.04, RW, "Parol yashirindi; kirishdan oldin ogohlantirish chiqadi.", h=0.4)
        return y + 0.4

    pair(d, "Parol ekranda ochiq turibdi",
         "show running-config da 7 dan keyingi raqamlar sizda boshqacha bo'lishi mumkin. Vaqt yetmasa — "
         "buyruqlarni faqat slayddan ko'rsating.",
         h_enc, n_enc,
         "Bitta buyruq hamma ochiq parolni yashiradi: «xizmat: parolni shifrlash». Ogohlantirish — `banner motd`.",
         cl("sw_enc"),
         ["`#` — matnning boshi va oxiri (matn ichida `#` bo'lmasin).",
          "7-tur — kuchsiz shifr, bir soniyada ochiladi: faqat yelkadan qarovchidan himoya. Shuning uchun "
          "`#` uchun `enable secret` (5-tur), `enable password` emas."])

    # 12–13 — saqlash
    def h_save(s):
        topo(s, LX, TOP, hl=("SW1",), ips=False)
        y = code(s, LX, 3.95, LW, out("SW1#reload", "~System configuration has been modified. Save? [yes/no]:no",
                                      "~Proceed with reload? [confirm]", "~...", "~Press RETURN to get started!", "",
                                      "!Switch>"), size=12)
        caption(s, LX, y + 0.05, LW, ["Chiroq o'chdi (yoki `reload`). Qaytib yonganda — `Switch>`: nom ham, "
                                      "parollar ham yo'q."], size=14, color=DARK, h=0.8)

    def n_save(s):
        y = code(s, RX, TOP, RW, out("~Press RETURN to get started!", "", "Faqat ruxsat etilganlar uchun!", "",
                                     "~User Access Verification", "*Password:", "*SW1>"))
        caption(s, RX, y + 0.04, RW, "O'chib-yonsa ham SW1, parol va banner joyida.", h=0.4)
        return y + 0.4

    pair(d, "Switch o'chib-yondi — sozlamalar yo'q",
         "reload'ni darsda ko'rsatish shart emas (qayta yuklash 1 daqiqacha). Asosiysi — saqlash buyrug'i.",
         h_save, n_save,
         "Sozlama ikki joyda: hozir ishlayotgani (running) va yoqilganda o'qiladigani (startup). "
         "Qayerdan qayerga nusxalaymiz?",
         cl("sw_save"),
         ["Savolga Enter. Qisqasi — `write memory` (`wr`): savol bermaydi.",
          "running — operativ xotirada: Word'da yozilgan, lekin saqlanmagan matn. startup — NVRAM'da: "
          "saqlangan fayl."])

    # 14 — so'rovnoma 2
    poll(d, "So'rovnoma 2", "Siz `SW1(config)#` da turibsiz. `show running-config` yozdingiz — "
                            "`% Invalid input detected`. Eng qisqa yo'l?",
         ["A) `do show running-config`", "B) `enable`", "C) `configure terminal`", "D) `reload`"], HINT,
         notes="Javob: A. do — sozlash rejimidan chiqmasdan # buyrug'ini bajaradi. end + show ham bo'ladi.")

    # 15–16 — router interfeyslari
    def h_rif(s):
        topo(s, LX, TOP, hl=("R1",), ips=False, dots={"r-sw1": RED, "r-sw2": RED})
        y = code(s, LX, 3.95, LW, out("~...initial configuration dialog? [yes/no]: no", "Router>enable",
                                      "Router#show ip interface brief",
                                      "~" + BRIEF("Interface", "IP-Address", "Status", "Protocol", 14, 22),
                                      "!" + BRIEF("GigabitEthernet0/0", "unassigned", "administratively down", "down",
                                                  14, 22),
                                      "!" + BRIEF("GigabitEthernet0/1", "unassigned", "administratively down", "down",
                                                  14, 22)), size=12)
        caption(s, LX, y + 0.05, LW, ["Router porti o'chiq keladi — uchlar qizil. Rasmda R1, CLI'da hali `Router`. "
                                      "OK? va Method ustunlari qisqartirildi."], size=13, h=0.7)

    def n_rif(s):
        y = code(s, RX, TOP, RW, out("R1#show ip interface brief",
                                     "~" + BRIEF("Interface", "IP-Address", "Status", "Protocol"),
                                     "*" + BRIEF("GigabitEthernet0/0", "192.168.10.1", "up", "up"),
                                     "*" + BRIEF("GigabitEthernet0/1", "192.168.10.65", "up", "up")), size=13)
        caption(s, RX, y + 0.04, RW, "Uchlar yashil. PC0 dan `ping 192.168.10.1` — javob bor.", h=0.4)
        return y + 0.4

    pair(d, "Router porti o'chiq — endi Config oynasisiz",
         "R1 → CLI. [yes/no] savoliga no. 2-amaliyda Config oynasidagi Equivalent IOS Commands — aynan shu buyruqlar.",
         h_rif, n_rif,
         "2-amaliyda Config oynasida nima qilgan edik: Port Status: On, IP, maska. Pastdagi «Equivalent IOS "
         "Commands» — aynan shu buyruqlar.",
         cl("r_if"),
         ["Router porti o'chiq keladi — `no shutdown` shart (switch porti yoqiq keladi). "
          "`g0/0` — GigabitEthernet0/0 ning qisqasi."])

    # 17–18 — switch'ga IP
    def h_svi(s):
        topo(s, LX, TOP, hl=("SW1", "PC0"))
        y = code(s, LX, 3.95, LW, out("~PC0:", "C:\\>ping 192.168.10.2", "",
                                      "~Pinging 192.168.10.2 with 32 bytes of data:", "",
                                      "!Request timed out.", "!Request timed out."), size=13)
        caption(s, LX, y + 0.05, LW, ["Switch kompyuterlar uchun ishlayapti (PC0 → PC1 ping bor), lekin uning "
                                      "o'ziga ulanib bo'lmaydi: switch portlarida IP yo'q."], size=13,
                color=DARK, h=0.8)

    def n_svi(s):
        y = code(s, RX, TOP, RW, out("SW1#show ip interface brief", "~...",
                                     "*" + BRIEF("Vlan1", "192.168.10.2", "up", "up"), "",
                                     "~PC0:", "C:\\>ping 192.168.10.2",
                                     "*Reply from 192.168.10.2: bytes=32 time<1ms TTL=255"), size=13)
        return y

    pair(d, "Switch'ga ping yo'q — unda IP yo'q",
         "Vlan1 — switch'ning o'zini boshqarish uchun interfeys (SVI). Kompyuterlar uchun hech narsa o'zgarmaydi.",
         h_svi, n_svi,
         "Switch'ga IP uning «ofis eshigi»ga beriladi — `interface vlan 1`. Router portidagidek: IP, maska, yoqish.",
         cl("sw_svi"),
         ["Vlan1 — switch'ni boshqarish uchun virtual interfeys (SVI). Kompyuterlar uchun hech narsa o'zgarmaydi."])

    # 19–20 — Telnet
    def h_tel(s):
        topo(s, LX, TOP, hl=("SW1", "PC0"))
        y = code(s, LX, 3.95, LW, out("~PC0:", "C:\\>telnet 192.168.10.2", "~Trying 192.168.10.2 ...Open", "",
                                      "!Password required, but none set", "",
                                      "~[Connection to 192.168.10.2 closed by foreign host]"), size=13)
        caption(s, LX, y + 0.05, LW, ["Switch eshikni ochdi-yu, darrov yopdi: masofadan kirish uchun parol yo'q. "
                                      "Admin har qavatdagi shkafga bormaydi — o'z stolidan boshqaradi."],
                size=13, color=DARK, h=0.8)

    def n_tel(s):
        y = code(s, RX, TOP, RW, out("C:\\>telnet 192.168.10.2", "~Trying 192.168.10.2 ...Open", "",
                                     "~User Access Verification", "", "*Password:", "SW1>enable", "*Password:",
                                     "*SW1#"), size=13)
        return y

    pair(d, "Switch'ni o'z joyingizdan boshqarish — Telnet",
         "PC0 → Desktop → Command Prompt. Banner qo'ygan bo'lsangiz, User Access Verification'dan oldin chiqadi.",
         h_tel, n_tel,
         "Masofaviy kirish yo'llari — `line vty 0 15`. Konsolga qanday parol qo'ygan edik? Xuddi shunday.",
         cl("sw_vty"),
         ["vty — 16 ta virtual «eshik»: bir vaqtda 16 kishi kira oladi.",
          "`enable secret` bo'lmasa: `enable` dan keyin `% No password set.` — masofadan `#` ga o'tib bo'lmaydi."])

    # 21–22 — default gateway
    def h_gw(s):
        topo(s, LX, TOP, hl=("SW1", "PC2"))
        y = code(s, LX, 3.95, LW, out("~PC2 (boshqa tarmoq):", "C:\\>ping 192.168.10.1",
                                      "Reply from 192.168.10.1: bytes=32 time<1ms TTL=255",
                                      "C:\\>ping 192.168.10.2", "!Request timed out.", "!Request timed out."),
                 size=13)
        caption(s, LX, y + 0.05, LW, ["Router javob beradi, switch — yo'q. PC0 dan esa switch'ga ping bor."],
                size=13, color=DARK, h=0.5)

    def n_gw(s):
        y = code(s, RX, TOP, RW, out("~PC2:", "C:\\>ping 192.168.10.2",
                                     "*Reply from 192.168.10.2: bytes=32 time<1ms TTL=254"), size=13)
        caption(s, RX, y + 0.04, RW, ["TTL=254: javob bitta routerdan o'tib keldi (255 − 1). "
                                      "Endi PC2 dan Telnet ham ishlaydi."], h=0.7)
        return y + 0.7

    pair(d, "Boshqa tarmoqdan switch'ga yetib bo'lmayapti",
         "Birinchi ping timeout bo'lishi mumkin (ARP) — yana bir marta. Asosiy fikr: javob qaytishi uchun "
         "switch ham darvozani bilishi kerak.",
         h_gw, n_gw,
         "Switch javob yozdi, lekin uni boshqa tarmoqqa qaysi eshikdan chiqarishni bilmaydi. "
         "2-amaliyda kompyuterlarga nima yozgan edik?",
         cl("sw_gw"),
         ["Kompyuterdagi **Default Gateway** ning switch'dagi nomi. Manzil — routerning shu tarmoqdagi manzili (.1).",
          "Bu faqat switch'ning o'z javoblari uchun: kompyuterlarning paketlari bunga bog'liq emas."])

    # 23 — so'rovnoma 3
    poll(d, "So'rovnoma 3", "Switch'ga o'z tarmog'idagi kompyuterdan ping bor, boshqa tarmoqdagidan yo'q. "
                            "Switch'da nima yetishmaydi?",
         ["A) `no shutdown` (Vlan1 da)", "B) `line vty` paroli", "C) `enable secret`", "D) `ip default-gateway`"],
         HINT, notes="Javob: D. Vlan1 o'chiq bo'lsa, o'z tarmog'idan ham ping bo'lmasdi.")

    # 24 — Telnet va SSH
    s = d.slide("Telnet va SSH: ochiq xat va yopiq konvert")
    box(s, 0.6, 1.5, 5.85, 2.35, ["**Telnet · 23-port**", "Hamma narsa ochiq matnda ketadi — parol ham.",
                                  "Yo'ldagi har kim o'qiydi: ochiq xatni pochtachi o'qigandek.", "",
                                  ("Password: cisco", {"font": "Consolas", "size": 16, "color": RED})],
        fill=WHITE, border=LGRAY, size=16, align="left", anchor="top", margin=0.22, space=3)
    box(s, 0.6, 4.05, 5.85, 2.35, ["**SSH · 22-port**", "Hamma narsa shifrlangan.",
                                   "Yo'lda faqat tushunarsiz baytlar: yopiq konvert.", "",
                                   ("7f 3a 91 c2 0b e4 5d 18 a6 …", {"font": "Consolas", "size": 16, "color": GREEN})],
        fill=WHITE, border=BLUE, size=16, align="left", anchor="top", margin=0.22, space=3)
    table(s, 6.8, 1.5, 5.95, [["", "Telnet", "SSH"], ["Port", "23", "22"], ["Ma'lumot", "ochiq", "shifrlangan"],
                              ["Kirish", "parol", "foydalanuvchi + parol"],
                              ["Qachon", "faqat o'rganish uchun", "haqiqiy ishda doim"]],
          [1.35, 2.0, 2.6], size=16, row_h=0.55, aligns="lcc", bold_first_col=True)
    box(s, 6.8, 4.55, 5.95, 1.85, ["Kafe Wi-Fi'ida Telnet bilan routerga kirsangiz — yon stoldagi odam maxsus "
                                   "dastur bilan parolingizni ko'radi.",
                                   "Shuning uchun bugun Telnet'ni switch'da ko'rdik, routerda esa faqat SSH."],
        fill=PALE, border=None, size=15, align="left", anchor="middle", margin=0.22, space=6)

    # 25–26 — SSH
    def h_ssh(s):
        topo(s, LX, TOP, hl=("R1", "PC0"))
        y = code(s, LX, 3.95, LW, out("~PC0:", "C:\\>ssh -l admin 192.168.10.1", "",
                                      "!% Connection refused by remote host"), size=13)
        caption(s, LX, y + 0.05, LW, ["Routerda SSH yoqilmagan: shifrlash kaliti ham, foydalanuvchi ham yo'q.",
                                      "`-l admin` — foydalanuvchi nomi (kichik L harfi)."], size=13, color=DARK,
                h=1.0)

    def n_ssh(s):
        y = code(s, RX, TOP, RW, out("C:\\>ssh -l admin 192.168.10.1", "", "*Password:", "", "R1>enable",
                                     "*Password:", "*R1#"), size=13)
        caption(s, RX, y + 0.04, RW, "Parollar: admin — cisco123, enable — class. Telnet bilan esa endi kirilmaydi.",
                h=0.6)
        return y + 0.55

    pair(d, "Routerga xavfsiz kirish — SSH",
         "Kalit yaratilganda %SSH-5-ENABLED: SSH 1.99 has been enabled chiqadi — SSH yoqildi. "
         "ip ssh version 2 — faqat ikkinchi versiya.",
         h_ssh, n_ssh,
         "SSH uchun to'rt narsa: qurilma nomi (bor), domen, shifr kaliti, foydalanuvchi. Telnet'ni yopish — "
         "`transport input`.",
         cl("r_ssh"), None)

    # 27 — SSH qatorlari
    s = d.slide("SSH: har qator nima uchun")
    table(s, 0.6, 1.45, 7.1, [["Buyruq", "Nima uchun"],
                              ["`hostname R1`", "kalit nomi: R1.fstu.uz"],
                              ["`ip domain-name fstu.uz`", "kalit nomining ikkinchi yarmi"],
                              ["`crypto key generate rsa … 1024`", "shifrlash kaliti; SSH 2 uchun kamida 768 bit"],
                              ["`username admin secret cisco123`", "kim kira oladi — ro'yxat"],
                              ["`login local`", "kirishda shu ro'yxatdan tekshir"],
                              ["`transport input ssh`", "faqat SSH: Telnet yopiladi"],
                              ["`ip ssh version 2`", "eski 1-versiya o'chadi"],
                              ["`enable secret class`", "masofadan `#` ga o'tish uchun"]],
          [3.55, 3.55], size=14, row_h=0.5, aligns="ll")
    lbl(s, 8.0, 1.45, "Xato chiqsa", w=4.7, color=RED)
    y = 1.85
    for msg, fix in [(["% Please define a hostname other", "than Router."], "avval `hostname R1`"),
                     (["% Please define a domain-name first."], "avval `ip domain-name …`"),
                     (["%Please create RSA keys (of atleast", "768 bits size) to enable SSH v2."],
                      "kalit 512 bit yoki yo'q: qaytadan, 1024 bilan")]:
        y = code(s, 8.0, y, 4.75, [(m, RED) for m in msg], size=12)
        text(s, 8.0, y + 0.02, 4.75, 0.4, [fix], size=14, space=0)
        y += 0.55
    caption(s, 8.0, y + 0.05, 4.75, ["Oddiy `crypto key generate rsa` ham bo'ladi — keyin so'raydi: "
                                     "`How many bits in the modulus [512]:` → **1024**."], size=13, color=DARK,
            h=0.9)

    # 28–29 — port security
    def h_ps(s):
        topo(s, LX, TOP, hl=("LAP",), laptop=True)
        y = code(s, LX, 3.95, LW, out("~Laptop0:", "C:\\>ping 192.168.10.1",
                                      "Reply from 192.168.10.1: bytes=32 time<1ms TTL=255",
                                      "Reply from 192.168.10.1: bytes=32 time<1ms TTL=255"), size=13)
        caption(s, LX, y + 0.05, LW, ["Kimdir PC0 kabelini sug'urib, o'z noutbukini ulab oldi — switch hech narsa "
                                      "demaydi. Yotoqxonada devordagi rozetkaga o'z routerini ulash ham shunday."],
                size=13, color=DARK, h=0.8)

    def n_ps(s):
        y = code(s, RX, TOP, RW, out("!%PM-4-ERR_DISABLE: psecure-violation error detected",
                                     "! on Fa0/1, putting Fa0/1 in err-disable state.", "",
                                     "SW1#show port-security interface fa0/1",
                                     "*Port Status                : Secure-shutdown",
                                     "Sticky MAC Addresses       : 1",
                                     "*Security Violation Count   : 1"), size=13)
        caption(s, RX, y + 0.04, RW, "Port o'chdi, uchi qizil. Noutbukka ham, PC0 ga ham tarmoq yo'q — admin "
                                     "qayta yoqmaguncha.", h=0.6)
        return y + 0.55

    pair(d, "Begona noutbuk ofis rozetkasiga ulandi",
         "Tartib: sozlang → PC0 dan ping 192.168.10.1 (switch MAC'ni eslab qoladi) → PC0 kabelini o'chiring → "
         "Laptop0 ni Fa0/1 ga ulang → Laptop0 dan ping. Log matni sizda biroz boshqacha bo'lishi mumkin.",
         h_ps, n_ps,
         "Portga kirib: port turi — access; himoyani yoqish; nechta qurilma; eslab qolish; buzilsa nima qilish. "
         "Hammasi `switchport port-security …`.",
         cl("sw_ps"),
         ["Avval PC0 dan ping — switch uning MAC manzilini eslab qoladi (sticky). Keyin noutbuk.",
          "`mode access` siz: `Command rejected: … is a dynamic port.`"])

    # 30 — tekshirish va tiklash
    s = d.slide("Port security: nima eslab qolindi va portni qanday yoqamiz",
                notes="PT'da: Laptop0 kabelini o'chiring, PC0 ni Fa0/1 ga qayta ulang, keyin shutdown / no shutdown. "
                      "Uch to'q sariq bo'lsa — Fast Forward Time.")
    SLIDE_OF["sw_ps_fix"] = str(d.n)
    lbl(s, LX, LBL_Y, "Buzilgandan keyin")
    y = code(s, LX, TOP, 6.3, out("SW1#show port-security interface fa0/1",
                                  "Port Security              : Enabled",
                                  "*Port Status                : Secure-shutdown",
                                  "Violation Mode             : Shutdown",
                                  "Maximum MAC Addresses      : 1",
                                  "Total MAC Addresses        : 1",
                                  "Sticky MAC Addresses       : 1",
                                  "Last Source Address:Vlan   : 00E0.F7A1.3C02:1",
                                  "*Security Violation Count   : 1"), size=12)
    caption(s, LX, y + 0.03, 6.3, "Qisqartirilgan. Last Source — begona noutbukning MAC manzili (sizda boshqa).",
            size=12, h=0.4)
    y = code(s, LX, y + 0.5, 6.3, out("SW1#show running-config", "~...", "interface FastEthernet0/1",
                                      " switchport mode access", " switchport port-security",
                                      " switchport port-security mac-address sticky",
                                      "* switchport port-security mac-address sticky 0060.2F84.4AB6"), size=12)
    caption(s, LX, y + 0.03, 6.3, "PC0 ning MAC manzili sozlamaga yozib qo'yildi — shuning uchun «sticky».",
            size=12, h=0.4)
    table(s, 7.2, 1.45, 5.55, [["Buzilsa (violation)", "Begona paket", "Port"],
                               ["`protect`", "jim tashlanadi", "ishlaydi"],
                               ["`restrict`", "tashlanadi + log", "ishlaydi"],
                               ["`shutdown` (standart)", "—", "o'chadi"]],
          [2.2, 1.85, 1.5], size=14, row_h=0.46, aligns="lll")
    box(s, 7.2, 3.55, 5.55, 3.0, ["**Portni qayta yoqish**",
                                  "1. Begona qurilmani uzing, PC0 ni qayta ulang.",
                                  "2. `interface fa0/1` → `shutdown` → `no shutdown`.",
                                  "3. `show port-security interface fa0/1` → **Secure-up**.",
                                  ("Bankomat kartasi kabi: PIN uch marta xato — karta bloklanadi, faqat bank ochadi.",
                                   {"color": GRAY, "size": 14})],
        fill=PALE, border=None, size=15, align="left", anchor="top", margin=0.22, space=7)

    # 31 — so'rovnoma 4
    poll(d, "So'rovnoma 4", "Portda `maximum 1`, `violation shutdown`, PC0 eslab qolingan. Shu portga begona "
                            "noutbuk ulanib, ping qildi. Nima bo'ladi?",
         ["A) Switch qayta yuklanadi", "B) Noutbuk boshqa tarmoqqa tushadi",
          "C) Port o'chadi — PC0 ham ishlamaydi", "D) Noutbuk paketlari jim tashlanadi, port ishlayveradi"],
         HINT, notes="Javob: C. D — protect rejimi.")

    # 32 — xatolar
    s = d.slide("Ko'p uchraydigan xatolar")
    table(s, 0.6, 1.4, 12.15, [["Ekranda", "Sabab", "Nima qilish"],
                               ["`% Invalid input detected at '^' marker.`", "xato yozilgan yoki rejim boshqa",
                                "belgiga qarang; `(config)#` da `do show …`"],
                               ['`Translating "..."...domain server`', "noto'g'ri so'z — nom deb izlayapti",
                                "kuting; oldindan `no ip domain-lookup`"],
                               ["router porti qizil, `administratively down`", "`no shutdown` yo'q",
                                "`interface g0/0` → `no shutdown`"],
                               ["`Password required, but none set`", "vty paroli yo'q",
                                "`line vty 0 15` → `password` → `login`"],
                               ["`% No password set.`", "masofadan `enable`, enable secret yo'q",
                                "`enable secret …`"],
                               ["boshqa tarmoqdan switch'ga ping yo'q", "darvoza yo'q", "`ip default-gateway …`"],
                               ["`% Please define a domain-name first.`", "SSH uchun domen yo'q",
                                "`ip domain-name fstu.uz`"],
                               ["`Command rejected: … is a dynamic port.`", "port access emas",
                                "`switchport mode access`"],
                               ["o'chib-yongach `Switch>` — sozlamalar yo'q", "startup'ga saqlanmagan",
                                "`copy running-config startup-config`"]],
          [4.6, 3.55, 4.0], size=13, row_h=0.5, aligns="lll")

    # 33 — xulosa
    s = d.slide("Xulosa")
    text(s, 0.8, 1.5, 11.9, 3.6, [
        "# Rejimlar: `>` → `enable` → `#` → `configure terminal` → `(config)#`. `exit` — orqaga, `end` — `#` ga.",
        "# Uch qulf: konsol (`line console 0`), masofa (`line vty`), `#` uchun `enable secret`. "
        "Ochiq parollarni `service password-encryption` yashiradi.",
        "# Router portini `no shutdown` yoqadi. Switch'ga IP — `interface vlan 1` va `ip default-gateway`.",
        "# Masofadan faqat SSH: domen, kalit 1024, foydalanuvchi, `login local`, `transport input ssh`.",
        "# Port security: access, sticky, shutdown. Har ishdan keyin — saqlash."], size=19, space=10)
    box(s, 0.8, 5.2, 11.9, 1.4, ["**Uyga:** shu tarmoq — o'z jurnal raqamingiz (N) va familiyangiz bilan. "
                                 "Topshiriq LMS'da, muddat: payshanba, 17-dekabr, 23:59.",
                                 "**Keyingi dars:** chorshanba, 16-dekabr, 13:00 — 4-amaliy: VLAN."],
        fill=PALE, border=None, size=17, align="left", margin=0.25, space=6)
    return d


# ======================================================================
# buyruqlar.txt
# ======================================================================
TXT_SWAP = {"copy running-config startup-config": "write memory"}
TXT_SKIP_LAST_EXIT = {"sw_pass"}
TXT_PRE = {"sw_name": "! SW1 → CLI → Enter. Blok Switch> dan boshlanadi.",
           "r_if": "! R1 → CLI. \"initial configuration dialog? [yes/no]\" savoliga o'zingiz: no → Enter.\n"
                   "! Keyin: enable → configure terminal (o'zingiz yozing), so'ng blokni qo'ying.",
           "sw_enc": "! SW1# da bo'lsangiz avval: configure terminal",
           "sw_save": "! (config)# da bo'lsangiz avval: end",
           "sw_svi": "! SW1# da bo'lsangiz avval: configure terminal",
           "r_ssh": "! R1# da bo'lsangiz avval: configure terminal. Kalit yaratilganda chiqadi:\n"
                    "! %SSH-5-ENABLED: SSH 1.99 has been enabled",
           "sw_ps": "! Keyin: end → PC0 dan ping 192.168.10.1 → show port-security interface fa0/1 (Sticky: 1).\n"
                    "! So'ng PC0 kabelini o'chirib, Laptop0 ni Fa0/1 ga ulang va Laptop0 dan ping qiling.",
           "sw_ps_fix": "! Avval Laptop0 kabelini o'chiring va PC0 ni Fa0/1 ga qayta ulang."}


def write_txt(path, slide_of):
    L = ["! ============================================================================",
         "! KT 3-amaliy — namoyish buyruqlari (Packet Tracer CLI)",
         "! Qurilma → CLI → blokni nusxalab, oyna pastidagi Paste tugmasini bosing.",
         "! \"!\" bilan boshlangan qatorlar — izoh, ularni nusxalash shart emas (nusxalanib ketsa va xato chiqsa — e'tibor bermang).",
         "! Har blok qaysi rejimdan boshlanishi sarlavhada yozilgan. enable paroli so'ralsa — o'zingiz yozing,",
         "! nusxalangan keyingi qator parol o'rniga ketib qolmasin.",
         "! Manzillar: LAN-1 192.168.10.0/26 (R1 .1, SW1 .2, PC0 .10, PC1 .11, Laptop0 .20),",
         "!            LAN-2 192.168.10.64/26 (R1 .65, SW2 .66, PC2 .74). Maska 255.255.255.192.",
         "! ============================================================================", ""]
    for key, dev_, host, mode, title, items in DEMO:
        start = host + PROMPT[mode]
        L.append(f"! ---- {dev_}: {title} (sl. {slide_of.get(key, '—')}) — boshlanishi: {start}")
        if key in TXT_PRE:
            L += TXT_PRE[key].split("\n")
        rows, _, _ = cli(host, mode, items)
        cmds = [(c, m) for _, _, c, m in rows if c]
        if key in TXT_SKIP_LAST_EXIT and cmds and cmds[-1][0] == "exit":
            cmds = cmds[:-1]
            L_note = ("! Tekshirish (o'zingiz yozing): exit → Enter → Password: cisco → enable → Password: class\n"
                      "! Keyingi blokdan oldin: configure terminal")
        else:
            L_note = None
        for c, m in cmds:
            c = TXT_SWAP.get(c, c)
            sub = m in ("if", "line") and c.split()[0] not in ("interface", "line", "end")
            L.append((" " if sub else "") + c)
        if L_note:
            L += L_note.split("\n")
        L.append("")
    L += ["! ---- Uy vazifasi uchun namuna: R1 ga konsol paroli, shifrlash, banner (R1(config)# dan)",
          "line console 0", " password cisco", " login", " exit", "service password-encryption",
          "banner motd #Faqat ruxsat etilganlar uchun!#", "end", "write memory", "",
          "! ---- Uy vazifasi uchun namuna: SW1 ga SSH (SW1(config)# dan)",
          "ip domain-name fstu.uz", "crypto key generate rsa general-keys modulus 1024",
          "username admin secret cisco123", "line vty 0 15", " login local", " transport input ssh", " exit",
          "ip ssh version 2", "end", "write memory", "",
          "! ---- Oxirida har qurilmada saqlash: (config)# da turgan bo'lsangiz",
          "end", "write memory", "",
          "! ---- Tekshirish buyruqlari (# rejimida)",
          "show running-config", "show ip interface brief", "show ip ssh", "show port-security interface fa0/1",
          "show port-security address", "show mac address-table", "",
          "! ---- Kompyuterlarda (Desktop → Command Prompt)",
          "! ping 192.168.10.1          ping 192.168.10.2",
          "! telnet 192.168.10.2        ssh -l admin 192.168.10.1",
          ""]
    path.write_text("\n".join(L), encoding="utf-8")
    return path


if __name__ == "__main__":
    d = build()
    OUT.mkdir(parents=True, exist_ok=True)
    print("txt", write_txt(OUT / "buyruqlar.txt", SLIDE_OF))
    if SHRUNK:
        print("kod shrifti kichraytirildi (oldin, keyin, belgilar, kenglik):", sorted(set(SHRUNK)))
    p = d.save(OUT / "slaydlar.pptx")
    if "--no-pdf" not in sys.argv:
        export_pdf(p, p.with_suffix(".pdf"))
    for i, sl in enumerate(d.prs.slides, 1):
        ttl = next((sh.text_frame.text for sh in sl.shapes if sh.has_text_frame and sh.text_frame.text.strip()), "")
        print(f"{i:2d}  {ttl[:90]}")
    print("ok", p, d.n, "slayd")
