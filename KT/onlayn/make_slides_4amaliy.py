# -*- coding: utf-8 -*-
"""KT 4-amaliy slaydlari (kurs 22, o'zbekcha): VLAN, trunk (802.1Q) va VLANlararo marshrutlash (router-on-a-stick).

3-amaliy uslubida: har misol ikki slaydda (A va B).
  A: 1) Holat — tarmoq va hozirgi ekran; 2) Kerakli natija; 3) Qanday qilinadi — bo'sh, savol bilan.
  B: xuddi shu, 3-qismda buyruqlar.
Taklifnoma (Switch>, SW1(config-vlan)#, R1(config-subif)# ...) kichik simulyator bilan hisoblanadi, shuning uchun
slayddagi va buyruqlar.txt dagi buyruqlar bir xil.

Tekshirilgan manbalar (Packet Tracer 9.0.1):
  - help/default/CLI_switchIOS.htm, CLI_routerIOS15.htm: vlan / name, switchport mode access|trunk,
    switchport access vlan <1-1005>, encapsulation dot1q <1-1005>, show vlan brief, show interfaces trunk;
  - PacketTracer.exe satrlari: (config-vlan)#, (config-subif)#, "% Access VLAN does not exist. Creating vlan",
    "% Configuring IP routing on a LAN subinterface is only allowed if that ...", show interfaces trunk sarlavhalari;
  - KT/5-dars/7-amaliy skrinshotlari: show vlan brief (Fa0/1, Gig0/1, 1002–1005 active), show interfaces trunk.

Ishga tushirish:  python -X utf8 KT/onlayn/make_slides_4amaliy.py [--no-pdf]
Natija: KT/onlayn/4-amaliy/slaydlar.pptx + .pdf, buyruqlar.txt
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from pptx_kit import (BLUE, DARK, GRAY, GREEN, LGRAY, LIGHT, NAVY, ORANGE, PALE, RED, WHITE,
                      Deck, box, export_pdf, line, poll, table, text)
from pptx_kit import code as _code

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "KT/onlayn/4-amaliy"
HINT = "Javobni BBB so'rovnomasida belgilang."
HL = "FFE699"            # sariq — shu misolda sozlanayotgan qurilma
MASK = "255.255.255.0"
V20F, V20T = "FBE5D6", "843C0C"
VFILL = {10: LIGHT, 20: V20F}
VBORD = {10: BLUE, 20: ORANGE}
VTEXT = {10: NAVY, 20: V20T}

# ======================================================================
# Buyruqlar: taklifnoma simulyatori
# ======================================================================
PROMPT = {"user": ">", "priv": "#", "config": "(config)#", "if": "(config-if)#", "subif": "(config-subif)#",
          "vlan": "(config-vlan)#", "line": "(config-line)#"}
UP = {"if": "config", "subif": "config", "vlan": "config", "line": "config", "config": "priv", "priv": "user",
      "user": "user"}


def cli(host, mode, items):
    """items: '~matn' — qurilma chiqishi (kulrang), '!matn' — xato (qizil), '*buyruq' — asosiy (ko'k),
    '^buyruq' — slaydda ko'rsatilmaydi (faqat buyruqlar.txt da), oddiy satr — buyruq.
    Natija: (satrlar, host, mode); satr = (matn, rang, buyruq|None, rejim, yashirin)."""
    out = []
    for it in items:
        if it.startswith("~"):
            out.append((it[1:], GRAY, None, mode, False))
            continue
        if it.startswith("!"):
            out.append((it[1:], RED, None, mode, False))
            continue
        hidden = it.startswith("^")
        if hidden:
            it = it[1:]
        col = DARK
        if it.startswith("*"):
            it, col = it[1:], NAVY
        out.append((host + PROMPT[mode] + it, col, it, mode, hidden))
        w = it.split()
        if it == "enable":
            mode = "priv"
        elif it == "disable":
            mode = "user"
        elif it in ("configure terminal", "conf t"):
            mode = "config"
        elif w[0] in ("interface", "int"):
            mode = "subif" if "." in w[-1] else "if"
        elif w[0] == "vlan" and mode != "priv":
            mode = "vlan"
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
    ("sw1_vlan", "SW1", "Switch", "user", "VLAN yaratish va nom berish", [
        "enable", "configure terminal", "hostname SW1", "^no ip domain-lookup",
        "*vlan 10", "*name XODIMLAR", "exit", "*vlan 20", "*name TALABALAR", "exit"]),
    ("sw1_ports", "SW1", "SW1", "config", "portlarni VLAN'ga biriktirish", [
        "interface fa0/1", "*switchport mode access", "*switchport access vlan 10",
        "interface fa0/2", "*switchport mode access", "*switchport access vlan 20", "end"]),
    ("sw2_all", "SW2", "Switch", "user", "xuddi shu VLAN'lar va portlar", [
        "enable", "configure terminal", "hostname SW2", "^no ip domain-lookup",
        "vlan 10", "name XODIMLAR", "exit", "vlan 20", "name TALABALAR", "exit",
        "interface fa0/1", "switchport mode access", "switchport access vlan 10",
        "interface fa0/2", "switchport mode access", "switchport access vlan 20", "end"]),
    ("sw1_trunk", "SW1", "SW1", "priv", "switch'lar orasidagi port — trunk", [
        "configure terminal", "*interface g0/2", "*switchport mode trunk", "^end"]),
    ("sw2_trunk", "SW2", "SW2", "priv", "switch'lar orasidagi port — trunk", [
        "configure terminal", "*interface g0/1", "*switchport mode trunk", "^end"]),
    ("r1_subif", "R1", "Router", "config", "router: sub-interfeyslar (router-on-a-stick)", [
        "hostname R1", "^no ip domain-lookup", "*interface g0/0", "*no shutdown",
        "*interface g0/0.10", "*encapsulation dot1Q 10", f"*ip address 192.168.10.1 {MASK}",
        "interface g0/0.20", "encapsulation dot1Q 20", f"ip address 192.168.20.1 {MASK}", "end"]),
    ("sw1_trunk_r", "SW1", "SW1", "priv", "routerga qaragan port — trunk", [
        "configure terminal", "*interface g0/1", "*switchport mode trunk", "^end"]),
]
DEMO_BY = {k[0]: k for k in DEMO}


def cl(key):
    """Kalit bo'yicha slayd uchun satrlar [(matn, rang)] — yashirinlarsiz."""
    _, _, host, mode, _, items = DEMO_BY[key]
    rows, _, _ = cli(host, mode, items)
    return [(t, c) for t, c, _, _, hid in rows if not hid]


# ======================================================================
# Yordamchilar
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


def VLB(vid, name, ports="", status="active", nw=13):
    """show vlan brief satri (Name ustuni toraytirilgan)."""
    return f"{vid:<5}{name:<{nw}}{status:<8}{ports}".rstrip()


VLB_HEAD = VLB("VLAN", "Name", "Ports", status="Status")
VLB_CONT = " " * 26


def BRIEF(intf, ip, status, proto, iw=22, ipw=14, stw=8):
    """show ip interface brief satri (OK? va Method ustunlarisiz)."""
    return f"{intf:<{iw}}{ip:<{ipw}}{status:<{stw}}{proto}"


def TRK(port, mode, enc, status, native):
    """show interfaces trunk 1-bo'limi (ustunlar orasidagi bo'sh joy qisqartirilgan)."""
    return f"{port:<8}{mode:<6}{enc:<15}{status:<10}{native}"


# ---------------- tarmoq sxemasi ----------------
SIZES = {"r": (1.1, 0.42), "sw": (1.0, 0.38), "pc": (0.98, 0.38)}
KIND = {"R1": "r", "SW1": "sw", "SW2": "sw", "PC0": "pc", "PC1": "pc", "PC2": "pc", "PC3": "pc"}
VLAN_OF = {"PC0": 10, "PC1": 20, "PC2": 10, "PC3": 20}
IP_OF = {"PC0": "192.168.10.10", "PC1": "192.168.20.11", "PC2": "192.168.10.12", "PC3": "192.168.20.13"}


def node(s, cx, cy, label, kind, k=1.0, size=12, hl=False, vlan=None, focus=False):
    w, h = SIZES[kind]
    w, h = w * k, h * k
    if kind == "pc":
        fill, col, border, shape = VFILL[vlan], VTEXT[vlan], VBORD[vlan], "round"
    else:
        fill, col, border, shape = NAVY, WHITE, NAVY, ("oval" if kind == "r" else "rect")
    if hl:
        fill, col, border = HL, DARK, ORANGE
    bw = 1.25
    if focus:
        border, bw = DARK, 3.0
    box(s, cx - w / 2, cy - h / 2, w, h, [label], fill=fill, border=border, size=size, bold=True, color=col,
        shape=shape, bw=bw)
    return w, h


def legend(s, x, y, rows, size=11):
    for i, (fill, border, t) in enumerate(rows):
        yy = y + i * 0.27
        box(s, x, yy + 0.04, 0.26, 0.18, None, fill=fill, border=border, shape="rect", bw=1.0)
        text(s, x + 0.32, yy - 0.03, 3.2, 0.3, [t], size=size, color=DARK, space=0)


def topo(s, x, y, w=LW, k=1.0, hl=(), focus=(), trunks=(), pings=(), ips=True, ports=False, ipover=None,
         link_note=None, leg="vlan", size=12, sub=10.5, floors=False):
    """Sxema: R1 — SW1 — SW2, har switch'da ikki PC (PC0, PC2 — VLAN 10 ko'k; PC1, PC3 — VLAN 20 to'q sariq).
    hl — sariq (sozlanayotgan) qurilmalar; focus — qalin chegara; trunks — {'r-sw1', 'sw1-sw2'};
    pings — [(dan, ga, javob_bormi)]; ipover — {'PC1': ('192.168.10.50', RED)};
    link_note — {'sw1-sw2': ('access · VLAN 1', RED)}. Pastki chegara y qiymatini qaytaradi."""
    P = {"R1": (x + w * 0.225, y + 0.26 * k), "SW1": (x + w * 0.225, y + 0.98 * k),
         "SW2": (x + w * 0.775, y + 0.98 * k),
         "PC0": (x + w * 0.09, y + 1.70 * k), "PC1": (x + w * 0.36, y + 1.70 * k),
         "PC2": (x + w * 0.64, y + 1.70 * k), "PC3": (x + w * 0.91, y + 1.70 * k)}
    links = [("r-sw1", "R1", "SW1"), ("sw1-sw2", "SW1", "SW2"), ("sw1-pc0", "SW1", "PC0"),
             ("sw1-pc1", "SW1", "PC1"), ("sw2-pc2", "SW2", "PC2"), ("sw2-pc3", "SW2", "PC3")]
    for key, a, b in links:
        if key in trunks:
            line(s, *P[a], *P[b], color=NAVY, width=5)
        else:
            line(s, *P[a], *P[b], color=DARK, width=1.5)
    for n in P:
        node(s, *P[n], n, KIND[n], k=k, size=size, hl=n in hl, vlan=VLAN_OF.get(n), focus=n in focus)
    # bog'lanish yozuvlari
    notes = {key: ("trunk", NAVY) for key in trunks}
    notes.update(link_note or {})
    for key, (t, col) in notes.items():
        if key == "r-sw1":
            mx, my = P["R1"][0], (P["R1"][1] + P["SW1"][1]) / 2
            text(s, mx + 0.1, my - 0.17, 2.6, 0.32, [t], size=sub, color=col, bold=True, space=0)
        elif key == "sw1-sw2":
            mx, my = (P["SW1"][0] + P["SW2"][0]) / 2, P["SW1"][1]
            text(s, mx - 1.3, my - 0.32, 2.6, 0.32, [t], size=sub, color=col, bold=True, align="center", space=0)
    if ports:
        g = dict(size=sub - 0.5, color=GRAY, space=0)
        r, s1, s2 = P["R1"], P["SW1"], P["SW2"]
        text(s, r[0] + 0.08, r[1] + 0.2 * k, 0.75, 0.28, ["G0/0"], **g)
        text(s, s1[0] - 0.83, s1[1] - 0.47 * k, 0.75, 0.28, ["G0/1"], align="right", **g)
        text(s, s1[0] + 0.55 * k, s1[1] + 0.0, 0.7, 0.28, ["G0/2"], **g)
        text(s, s2[0] - 1.25 * k, s2[1] + 0.0, 0.7, 0.28, ["G0/1"], align="right", **g)
        for sw, (a, b) in ((s1, ("PC0", "PC1")), (s2, ("PC2", "PC3"))):
            text(s, sw[0] - 0.95 * k, sw[1] + 0.22 * k, 0.6, 0.28, ["Fa0/1"], align="right", **g)
            text(s, sw[0] + 0.35 * k, sw[1] + 0.22 * k, 0.6, 0.28, ["Fa0/2"], **g)
    if leg:
        rows = ([(LIGHT, BLUE, "VLAN 10 · XODIMLAR"), (V20F, ORANGE, "VLAN 20 · TALABALAR")] if leg == "vlan" else
                [(LIGHT, BLUE, "xodimlar · 192.168.10.0/24"), (V20F, ORANGE, "talabalar · 192.168.20.0/24")])
        legend(s, x + w * 0.5, y + 0.0, rows, size=sub)
    bottom = P["PC0"][1] + SIZES["pc"][1] * k / 2
    if ips:
        for n in ("PC0", "PC1", "PC2", "PC3"):
            px, py = P[n]
            t, col = (ipover or {}).get(n, (IP_OF[n], GRAY))
            text(s, px - 0.85, py + 0.19 * k + 0.01, 1.7, 0.28, [t], size=sub, color=col, align="center",
                 space=0, bold=col != GRAY)
        bottom += 0.27
    if floors:
        text(s, P["SW1"][0] - 1.0, bottom + 0.02, 2.0, 0.3, ["1-qavat (SW1)"], size=sub, color=GRAY,
             align="center", space=0)
        text(s, P["SW2"][0] - 1.0, bottom + 0.02, 2.0, 0.3, ["2-qavat (SW2)"], size=sub, color=GRAY,
             align="center", space=0)
        bottom += 0.3
    for i, (a, b, ok) in enumerate(pings):
        col = GREEN if ok else RED
        ya = P[a][1] + SIZES["pc"][1] * k / 2 + (0.29 if ips else 0.05)
        yb = ya + 0.16 + 0.1 * i
        ax, bx = P[a][0], P[b][0]
        line(s, ax, ya, ax, yb, color=col, width=2, dash=not ok)
        line(s, ax, yb, bx, yb, color=col, width=2, dash=not ok)
        line(s, bx, yb, bx, ya, color=col, width=2, dash=not ok, end_arrow=True)
        t = "ping: javob bor" if ok else "ping: javob yo'q"
        text(s, (ax + bx) / 2 - 1.2, yb + 0.01, 2.4, 0.28, [t], size=sub, color=col, bold=True, align="center",
             space=0)
        bottom = max(bottom, yb + 0.3)
    return bottom


# ======================================================================
# Slaydlar
# ======================================================================
SLIDE_OF = {}


def pair(d, title, notes, holat, natija, hint, b_lines, b_notes=None, b_size=13, keys=(), how_min=3.45):
    """A va B slaydlar. holat(s), natija(s) — chizuvchi funksiyalar; natija oxirgi y ni qaytaradi."""
    for k in keys:
        SLIDE_OF[k] = f"{d.n + 1}–{d.n + 2}"
    for st in "AB":
        s = d.slide(title, notes=notes)
        lbl(s, LX, LBL_Y, "1. Holat")
        holat(s)
        lbl(s, RX, LBL_Y, "2. Kerakli natija")
        y = natija(s)
        y = max(y + 0.12, how_min)
        if st == "A":
            ask(s, y, hint)
        else:
            how(s, y, b_lines, notes=b_notes, size=b_size)


def build():
    d = Deck("Kompyuter tarmoqlari · 4-amaliy mashg'ulot")

    # 1 — sarlavha
    s = d.slide(notes="Ekranni ulashing. Talabalarga darrov Packet Tracer'ni ochishni ayting — 2-slaydda tarmoqni "
                      "birga quramiz.")
    text(s, 0.9, 1.55, 7, 0.5, ["Kompyuter tarmoqlari"], size=20, color=BLUE)
    text(s, 0.9, 2.05, 7.2, 0.9, ["4-amaliy mashg'ulot"], size=40, bold=True, color=NAVY)
    text(s, 0.9, 3.0, 6.8, 1.3, ["VLAN: bitta switch — bir nechta tarmoq"], size=28, space=0)
    line(s, 0.95, 4.35, 7.5, 4.35, color=BLUE, width=2)
    text(s, 0.9, 4.5, 6.6, 1.3, ["VLAN, trunk va 802.1Q, VLAN'lar orasida router.",
                                 "3-amaliydagi CLI bilan — endi tarmoqni bo'laklarga ajratamiz."],
         size=18, color=GRAY, space=2)
    y = code(s, 7.9, 1.45, 4.85, out("SW1#show vlan brief", "~" + VLB_HEAD,
                                     VLB(1, "default", "Fa0/3, Fa0/4 ..."),
                                     "*" + VLB(10, "XODIMLAR", "Fa0/1"), "*" + VLB(20, "TALABALAR", "Fa0/2"), "",
                                     "~PC0 (xodim) → PC1 (talaba):", "C:\\>ping 192.168.20.11",
                                     "*Reply from 192.168.20.11: bytes=32 time<1ms TTL=127"), size=13)
    caption(s, 7.9, y + 0.1, 4.85, "Dars oxirida: xodimlar va talabalar tarmog'i ajratilgan, lekin router orqali "
                                   "gaplasha oladi.", h=0.7)

    # 2 — bugungi tarmoq
    s = d.slide("Bugungi tarmoq: fakultet binosi, ikki qavat",
                notes="4-amaliy_boshlash.pkt ni oching: qurilmalar ulangan, PC'larga IP va gateway berilgan, router "
                      "va switch'lar toza. Ikki switch orasidagi kabel — Copper Cross-Over.")
    topo(s, 0.6, 1.5, w=6.3, k=1.12, ports=True, leg="dept", size=13, sub=11.5, floors=True)
    rows = [["Kompyuter", "Bo'lim", "IP manzil", "Gateway"],
            ["PC0 · SW1 Fa0/1", "xodimlar", "192.168.10.10", "192.168.10.1"],
            ["PC1 · SW1 Fa0/2", "talabalar", "192.168.20.11", "192.168.20.1"],
            ["PC2 · SW2 Fa0/1", "xodimlar", "192.168.10.12", "192.168.10.1"],
            ["PC3 · SW2 Fa0/2", "talabalar", "192.168.20.13", "192.168.20.1"]]
    table(s, 7.2, 1.5, 5.55, rows, [1.75, 1.1, 1.4, 1.3], size=13, row_h=0.42, aligns="llll", bold_first_col=True)
    caption(s, 7.2, 3.7, 5.55, ["Maska hammasida 255.255.255.0 (/24). Uchinchi raqam — bo'lim: 10 — xodimlar, "
                                "20 — talabalar.",
                                "Switch'lar orasida — Copper Cross-Over kabel (qora uzuq chiziq)."],
            size=14, color=DARK, h=1.1)
    box(s, 0.6, 5.15, 12.15, 1.5, [
        "**Birga qilamiz:**  2911 router, ikkita 2960 switch, to'rtta PC — rasmdagidek ulang. PC'larga IP va gateway "
        "— jadvaldan.",
        "Gateway hozircha ishlamaydi — u darsning oxirida kerak bo'ladi.",
        "Router va switch'lar toza qolsin — bugun ham hammasi **CLI** orqali."],
        fill=PALE, border=None, size=16, align="left", anchor="middle", margin=0.25, space=6)

    # 3 — broadcast
    s = d.slide("Bitta switch — hamma bitta «zal»da",
                notes="1-amaliyda Simulation rejimida ARP'ni ko'rgan edik: konvert hamma kompyuterga borgan edi. "
                      "Shuni eslating.")
    bt = topo(s, LX, 1.45, leg="dept", ips=False)
    for f in (0.36, 0.64, 0.91):
        px = LX + LW * f
        box(s, px - 0.5, 1.45 + 1.70 + 0.24, 1.0, 0.3, ["eshitdi"], fill=HL, border=ORANGE, size=11, bold=True,
            color=DARK, shape="round")
    px = LX + LW * 0.09
    box(s, px - 0.5, 1.45 + 1.70 + 0.24, 1.0, 0.3, ["e'lon qildi"], fill=WHITE, border=DARK, size=11, bold=True,
        color=DARK, shape="round")
    y = code(s, LX, bt + 0.45, LW, out("~PC0 PC2 ga birinchi marta yozishdan oldin hammaga:",
                                       "*ARP: «192.168.10.12 kimda? MAC manzilini ayting»",
                                       "~Manzil — FFFF.FFFF.FFFF (broadcast: hammaga)"), size=13)
    caption(s, LX, y + 0.08, LW, ["Switch bu xabarni hamma portiga yuboradi: talabalar kompyuterlari ham eshitadi. "
                                  "Bir-biriga ulangan switch'lar — bitta «zal» (broadcast domen)."],
            size=14, color=DARK, h=1.0)
    box(s, RX, 1.5, RW, 1.95, ["**To'yxonada e'lon**",
                               "Mikrofonda: «Oq Malibu egasi, mashinangizni olib qo'ying!» — zaldagi 400 kishi "
                               "eshitadi, kerakli odam bitta.",
                               "Broadcast domen — bitta mikrofon eshitiladigan zal."],
        fill=PALE, border=None, size=16, align="left", anchor="top", margin=0.25, space=6)
    text(s, RX, 3.7, RW, 2.8, [
        "- **Shovqin:** kompyuter ko'paygan sari e'lon ko'payadi — hamma keraksiz xabarni ochib ko'radi.",
        "- **Xavfsizlik:** talaba kompyuteri dekanat bilan bitta zalda — e'lonlarni eshitadi va o'zi ham "
        "to'g'ridan-to'g'ri yoza oladi.",
        "- Zalni bo'lish uchun yo router, yo **VLAN** kerak. Bugun — VLAN."], size=16, space=8)

    # 4 — muammo: IP'ni o'zgartirish
    s = d.slide("Talaba IP manzilini o'zgartirdi — dekanatga yetib bordi",
                notes="PT 1-qadam: PC1 → Desktop → IP Configuration → IPv4 Address: 192.168.10.50 → Command Prompt → "
                      "ping 192.168.10.10 → javob bor. PC1 ni shu holatda qoldiring — 8–9-slaydda yana sinaymiz.")
    bt = topo(s, LX, 1.45, leg="dept", focus=("PC1",), pings=[("PC1", "PC0", True)],
              ipover={"PC1": ("192.168.10.50", RED)})
    y = code(s, LX, bt + 0.1, LW, out("~PC1 (talaba), o'z manzili 192.168.20.11:", "C:\\>ping 192.168.10.10",
                                      "!Request timed out.", "~IP Configuration → IPv4 Address: 192.168.10.50",
                                      "C:\\>ping 192.168.10.10",
                                      "*Reply from 192.168.10.10: bytes=32 time<1ms TTL=128"), size=12)
    text(s, RX, 1.5, RW, 3.2, [
        "- IP manzil — kompyuterda yozilgan raqam, xolos. Uni har kim 10 soniyada o'zgartiradi.",
        "- Switch uchun hamma bitta tarmoqda: talaba kompyuteri dekanat kompyuteri bilan bemalol gaplashadi.",
        "- Dekanatda — baholar, buxgalteriyada — oylik va kontrakt to'lovlari."], size=17, space=10)
    box(s, RX, 4.75, RW, 1.85, ["**Ajratish qayerda bo'lishi kerak?**",
                                "Kompyuterda emas — unga talaba egalik qiladi. Switch portida: «bu rozetka — "
                                "talabalar tarmog'i», talaba IP'ga nima yozmasin."],
        fill=PALE, border=None, size=16, align="left", anchor="middle", margin=0.25, space=6)

    # 5 — VLAN g'oyasi
    s = d.slide("VLAN — bitta switch ichida bir nechta «switch»")
    lbl(s, LX, 1.4, "Tashqaridan — bitta switch")
    box(s, LX, 1.8, 6.0, 1.05, None, fill=NAVY, border=NAVY, shape="rect")
    for i in range(24):
        col, row = i // 2, i % 2
        v = 10 if col < 6 else 20
        box(s, LX + 0.28 + col * 0.38, 1.93 + row * 0.42, 0.3, 0.32, None, fill=VFILL[v], border=VBORD[v],
            shape="rect", bw=1.0)
    caption(s, LX, 2.9, 6.0, "1–12-portlar — VLAN 10, 13–24-portlar — VLAN 20 (masalan).", h=0.35)
    lbl(s, LX, 3.4, "Ichidan — go'yo ikkita alohida switch")
    for j, (v, nm, xx) in enumerate(((10, "VLAN 10 · XODIMLAR", LX), (20, "VLAN 20 · TALABALAR", LX + 3.15))):
        box(s, xx, 3.85, 2.85, 0.5, [nm], fill=VFILL[v], border=VBORD[v], size=14, bold=True, color=VTEXT[v],
            shape="rect", bw=1.5)
        for q in range(2):
            cx = xx + 0.7 + q * 1.45
            line(s, cx, 4.35, cx, 4.85, color=DARK, width=1.5)
            box(s, cx - 0.55, 4.85, 1.1, 0.4, [f"PC"], fill=VFILL[v], border=VBORD[v], size=12, bold=True,
                color=VTEXT[v], shape="round")
    caption(s, LX, 5.4, 6.0, ["Ular orasida sim yo'q: VLAN 10 dagi kadr VLAN 20 ga switch orqali o'tmaydi — "
                              "IP manzil nima bo'lishidan qat'i nazar."], size=14, color=DARK, h=0.9)
    text(s, RX + 0.1, 1.45, RW - 0.1, 3.4, [
        "- **VLAN** (Virtual LAN) — switch portlarini guruhlarga bo'lish. Har guruh — alohida tarmoq.",
        "- Broadcast faqat o'z VLAN'ida tarqaladi: zal ikkiga bo'lindi.",
        "- Raqami 1–4094 (Packet Tracer'da 1–1005). **VLAN 1** — standart: hamma port dastlab shu yerda.",
        "- Har VLAN'ga — o'z IP tarmog'i: VLAN 10 → 192.168.10.0/24, VLAN 20 → 192.168.20.0/24."],
         size=16, space=8)
    box(s, RX, 5.0, RW, 1.6, ["**Telegram guruhlari kabi**",
                              "Telefon bitta, guruhlar ikkita: «Dekanat xodimlari» guruhidagi xabarni «Talabalar» "
                              "guruhi ko'rmaydi."],
        fill=PALE, border=None, size=16, align="left", anchor="middle", margin=0.25, space=5)

    # 6–7 — VLAN yaratish
    def h_vlan(s):
        topo(s, LX, TOP, k=0.92, hl=("SW1",), ips=False)
        y = code(s, LX, 3.85, LW, out("Switch#show vlan brief", "~" + VLB("VLAN", "Name", "Ports", "Status", nw=19),
                                      VLB(1, "default", "Fa0/1, Fa0/2, Fa0/3, Fa0/4", nw=19),
                                      " " * 32 + "... Fa0/24, Gig0/1, Gig0/2",
                                      VLB(1002, "fddi-default", nw=19), VLB(1003, "token-ring-default", nw=19),
                                      "~..."), size=12)
        caption(s, LX, y + 0.05, LW, ["Hamma port — VLAN 1 (default) da. 1002–1005 — eski texnologiyalar uchun "
                                      "zaxira, ularga tegmaymiz."], size=13, color=DARK, h=0.75)

    def n_vlan(s):
        y = code(s, RX, TOP, RW, out("SW1#show vlan brief", "~" + VLB_HEAD,
                                     VLB(1, "default", "Fa0/1, Fa0/2, Fa0/3, Fa0/4"),
                                     "*" + VLB(10, "XODIMLAR"), "*" + VLB(20, "TALABALAR")), size=12)
        caption(s, RX, y + 0.04, RW, "VLAN'lar bor, nomi bilan. Portlar hali VLAN 1 da — bu keyingi qadam.", h=0.4)
        return y + 0.4

    pair(d, "Switch'da hali faqat VLAN 1 bor",
         "SW1 → CLI → Enter. Hammasini o'zingiz yozing, talabalar parallel. Tekshirish: do show vlan brief.",
         h_vlan, n_vlan,
         "VLAN global sozlash rejimida, raqami bilan yaratiladi; nomi — uning ichida beriladi. Inglizcha so'zlar: "
         "«vlan», «name».",
         cl("sw1_vlan"),
         ["`(config-vlan)#` — VLAN ichidamiz. Nomda bo'sh joy bo'lmasin.",
          "VLAN 1 ni o'chirib ham, nomini o'zgartirib ham bo'lmaydi."], b_size=12, keys=("sw1_vlan",))

    # 8–9 — portlar
    def h_ports(s):
        bt = topo(s, LX, TOP, k=0.92, hl=("SW1",), pings=[("PC1", "PC0", True)],
                  ipover={"PC1": ("192.168.10.50", RED)})
        y = code(s, LX, bt + 0.08, LW, out("SW1#show vlan brief", "~" + VLB_HEAD,
                                           VLB(1, "default", "Fa0/1, Fa0/2, Fa0/3, Fa0/4"),
                                           VLB(10, "XODIMLAR"), VLB(20, "TALABALAR")), size=12)
        caption(s, LX, y + 0.05, LW, ["VLAN'lar bor, lekin hech bir port ularga kirmagan — hamma hali VLAN 1 da. "
                                      "Talaba hali ham dekanatga yetadi."], size=13, color=DARK, h=0.75)

    def n_ports(s):
        y = code(s, RX, TOP, RW, out("SW1#show vlan brief", "~" + VLB_HEAD,
                                     VLB(1, "default", "Fa0/3, Fa0/4, Fa0/5, Fa0/6"),
                                     "*" + VLB(10, "XODIMLAR", "Fa0/1"), "*" + VLB(20, "TALABALAR", "Fa0/2"), "",
                                     "~PC1 (hali 192.168.10.50):", "C:\\>ping 192.168.10.10",
                                     "*Request timed out."), size=12)
        caption(s, RX, y + 0.04, RW, "PC1 endi boshqa VLAN'da: IP'ga nima yozmasin, javob yo'q.", h=0.4)
        return y + 0.4

    pair(d, "VLAN'lar bor — talaba hali ham dekanatga yetib boryapti",
         "Keyin PT'da: PC1 dan ping 192.168.10.10 → Request timed out. So'ng PC1 ga o'z manzilini qaytaring: "
         "192.168.20.11, gateway 192.168.20.1.",
         h_ports, n_ports,
         "Portga kiramiz, port turini «access» qilamiz va qaysi VLAN'ga tegishli ekanini aytamiz. 3-amaliyda port "
         "security'dan oldin qaysi buyruq yozilgan edi?",
         cl("sw1_ports"),
         ["`switchport mode access` — port faqat bitta VLAN'niki; `access vlan 10` — qaysi VLAN."],
         b_size=12, keys=("sw1_ports",))

    # 10 — so'rovnoma 1
    poll(d, "So'rovnoma 1", "PC0 — VLAN 10 da, PC1 — VLAN 20 da, ikkalasi bitta switch'da. Talaba PC1 ga "
                            "192.168.10.50 yozib, `ping 192.168.10.10` qildi. Natija?",
         ["A) Javob keladi — manzillar bitta tarmoqda", "B) Javob yo'q — kadr boshqa VLAN'ga o'tmaydi",
          "C) Switch PC1 ning portini o'chiradi", "D) Javob keladi, lekin sekinroq"], HINT,
         notes="Javob: B. A — VLAN'siz shunday edi (4-slayd). C — port security bo'lardi (3-amaliy).")

    # 11 — SW2
    s = d.slide("2-qavat: SW2'da ham xuddi shunday",
                notes="Vaqtni tejash uchun blokni buyruqlar.txt dan nusxalab, SW2 CLI'sida Paste. Keyin PC0 dan "
                      "ping 192.168.10.12 — javob yo'q: bu keyingi slayd.")
    SLIDE_OF["sw2_all"] = str(d.n)
    topo(s, LX, 1.5, hl=("SW2",))
    text(s, LX, 4.35, LW, 2.4, [
        "- VLAN'lar **har switch'da alohida** yaratiladi: SW1 dagi VLAN'lar SW2 ga o'zi o'tmaydi.",
        "- Buyruqlar SW1 dagi bilan bir xil — `buyruqlar.txt` dan nusxalab, **Paste**.",
        "- Tekshirish: `show vlan brief` → Fa0/1 — 10, Fa0/2 — 20."], size=16, space=8)
    code(s, RX, 1.45, RW, cl("sw2_all"), size=13)

    # 12–13 — trunk
    def h_trunk(s):
        bt = topo(s, LX, TOP, k=0.92, hl=("SW1", "SW2"), pings=[("PC0", "PC2", False)],
                  link_note={"sw1-sw2": ("access · faqat VLAN 1", RED)})
        y = code(s, LX, bt + 0.08, LW, out("~PC0:", "C:\\>ping 192.168.10.12", "!Request timed out.",
                                           "!Request timed out."), size=12)
        caption(s, LX, y + 0.05, LW, ["PC0 va PC2 — ikkalasi VLAN 10 da. Lekin switch'lar orasidagi kabel oddiy "
                                      "access port: u faqat bitta VLAN'ni (VLAN 1) tashiydi."], size=13, color=DARK,
                h=0.8)

    def n_trunk(s):
        y = code(s, RX, TOP, RW, out("C:\\>ping 192.168.10.12",
                                     "*Reply from 192.168.10.12: bytes=32 time<1ms TTL=128", "",
                                     "SW1#show interfaces trunk", "~" + TRK("Port", "Mode", "Encapsulation", "Status",
                                                                             "Native vlan"),
                                     "*" + TRK("Gig0/2", "on", "802.1q", "trunking", "1"),
                                     "~" + f"{'Port':<8}Vlans allowed and active in ...", f"{'Gig0/2':<8}1,10,20"),
                 size=12)
        caption(s, RX, y + 0.04, RW, "Bitta kabel — ikkala VLAN. 802.1q — yorliq standarti (keyingi slayd).", h=0.4)
        return y + 0.4

    pair(d, "Ikkala switch'da VLAN bor — xodimlar baribir bir-birini ko'rmayapti",
         "Trunk yoqilganda port bir lahza o'chib-yonishi mumkin (%LINEPROTO-5-UPDOWN ... down / up) — normal. "
         "Uchlar to'q sariq bo'lsa — Fast Forward Time. Keyin PC1 → PC3 (VLAN 20) ham sinang.",
         h_trunk, n_trunk,
         "Kabel bir nechta VLAN'ni tashishi uchun port turi boshqa bo'lishi kerak: «access» emas, … . "
         "Kabelning ikkala uchida ham.",
         cl("sw1_trunk") + [("", DARK)] + cl("sw2_trunk"),
         ["**Trunk** — bitta kabelda ko'p VLAN; har kadrga VLAN yorlig'i qo'shiladi (802.1Q)."],
         b_size=12, keys=("sw1_trunk", "sw2_trunk"))

    # 14 — 802.1Q
    s = d.slide("Trunk: har kadrga VLAN yorlig'i (802.1Q)")
    lbl(s, LX, 1.4, "Trunk'dan o'tayotgan Ethernet kadri")
    parts = [("Qabul qiluvchi\nMAC", 1.3, PALE), ("Jo'natuvchi\nMAC", 1.3, PALE), ("802.1Q\nVLAN 10", 1.15, HL),
             ("Turi", 0.6, PALE), ("Ma'lumot\n(IP paket)", 1.55, PALE), ("FCS", 0.6, PALE)]
    xx = LX
    for t, w_, f in parts:
        box(s, xx, 1.85, w_, 0.8, t.split("\n"), fill=f, border=ORANGE if f == HL else LGRAY, size=12,
            bold=f == HL, color=DARK, shape="rect", bw=1.5 if f == HL else 1.0)
        xx += w_
    text(s, LX, 2.7, 6.5, 0.35, ["↑ 4 bayt: VLAN raqami (12 bit → 4094 ta) va ustuvorlik"], size=13, color=ORANGE,
         align="center", space=0)
    table(s, LX, 3.25, 6.9, [["", "Access port", "Trunk port"],
                             ["Nechta VLAN", "bitta", "bir nechta"],
                             ["Nimaga ulanadi", "kompyuter, printer", "switch, router"],
                             ["Yorliq", "yo'q", "bor (802.1Q)"],
                             ["Buyruq", "`switchport mode access`", "`switchport mode trunk`"]],
          [1.7, 2.6, 2.6], size=14, row_h=0.47, aligns="lll", bold_first_col=True)
    caption(s, LX, 5.75, 6.9, ["Kompyuter VLAN'dan bexabar: yorliqni switch trunk'ga chiqarishda qo'shadi va "
                               "access portga berishda olib tashlaydi."], size=14, color=DARK, h=0.8)
    box(s, 7.85, 1.45, 4.9, 3.0, ["**Aeroportdagi bagaj lentasi**",
                                  "Bitta lentada har xil reys chamadonlari ketadi. Har biriga reys raqami yozilgan "
                                  "yorliq ilingan — yuk tashuvchi chamadonni yorliqqa qarab o'z samolyotiga qo'yadi.",
                                  "Trunk — lenta, 802.1Q — yorliq."],
        fill=PALE, border=None, size=16, align="left", anchor="top", margin=0.25, space=6)
    box(s, 7.85, 4.65, 4.9, 1.95, ["**Native VLAN**",
                                   "Trunk'da yorliqsiz kelgan kadr native VLAN'niki hisoblanadi (standart — VLAN 1). "
                                   "Ikkala uchida bir xil bo'lishi kerak."],
        fill=WHITE, border=LGRAY, size=15, align="left", anchor="top", margin=0.22, space=5)

    # 15 — so'rovnoma 2
    poll(d, "So'rovnoma 2", "Trunk kabelidan VLAN 10 va VLAN 20 kadrlari aralash o'tyapti. Qabul qilgan switch "
                            "kadr qaysi VLAN'niki ekanini qayerdan biladi?",
         ["A) Jo'natuvchining IP manzilidan", "B) Kadr kirgan port raqamidan",
          "C) Kadrdagi 802.1Q yorlig'idan", "D) Jo'natuvchining MAC manzilidan"], HINT,
         notes="Javob: C. B — access portda shunday: port qaysi VLAN'da bo'lsa, kadr o'shaniki. Trunk portda — "
               "yorliq.")

    # 16 — VLAN'lar orasida kim o'tkazadi
    s = d.slide("Ajratdik. Endi VLAN'lar orasida kim o'tkazadi?")
    cols = [("1. Har VLAN'ga alohida port", "Oddiy, lekin 20 VLAN — 20 port va 20 kabel.", "two"),
            ("2. Router-on-a-stick", "Bitta kabel (trunk), port ichida sub-interfeyslar. **Bugun shuni qilamiz.**",
             "stick"),
            ("3. L3 switch", "Switch'ning o'zi marshrutlaydi. Katta tarmoqlarda (Packet Tracer'da 3560).", "l3")]
    for i, (ttl, desc, kind) in enumerate(cols):
        x0 = LX + i * 4.1
        box(s, x0, 1.45, 3.85, 3.35, None, fill=WHITE, border=BLUE if kind == "stick" else LGRAY,
            bw=2.0 if kind == "stick" else 1.0, shape="rect")
        text(s, x0 + 0.15, 1.52, 3.6, 0.4, [ttl], size=16, bold=True, color=NAVY, space=0)
        cx = x0 + 1.92
        if kind in ("two", "stick"):
            box(s, cx - 0.75, 2.05, 1.5, 0.45, ["Router"], fill=NAVY, border=NAVY, size=13, bold=True, color=WHITE,
                shape="oval")
            if kind == "two":
                line(s, cx - 0.35, 2.5, cx - 0.35, 3.2, color=BLUE, width=3)
                line(s, cx + 0.35, 2.5, cx + 0.35, 3.2, color=ORANGE, width=3)
                text(s, cx - 1.8, 2.65, 1.4, 0.3, ["VLAN 10"], size=11, color=BLUE, bold=True, align="right")
                text(s, cx + 0.45, 2.65, 1.4, 0.3, ["VLAN 20"], size=11, color=ORANGE, bold=True)
            else:
                line(s, cx, 2.5, cx, 3.2, color=NAVY, width=5)
                text(s, cx + 0.12, 2.65, 1.6, 0.3, ["trunk"], size=11, color=NAVY, bold=True)
                text(s, cx - 1.85, 2.5, 1.1, 0.5, ["G0/0.10", "G0/0.20"], size=10, color=GRAY, space=0, align="right")
            box(s, cx - 0.75, 3.2, 1.5, 0.42, ["Switch"], fill=NAVY, border=NAVY, size=13, bold=True, color=WHITE)
        else:
            box(s, cx - 1.0, 2.25, 2.0, 0.75, ["L3 switch", ("Vlan10 · Vlan20", {"size": 11})], fill=NAVY,
                border=NAVY, size=13, bold=True, color=WHITE)
            text(s, cx - 1.6, 3.05, 3.2, 0.35, ["`ip routing`"], size=12, color=GRAY, align="center")
        text(s, x0 + 0.15, 3.75, 3.6, 1.0, [desc], size=14, space=0)
    box(s, LX, 5.0, 6.05, 1.65, ["**Nega kerak?** Xodim talabalar sinfidagi printerga chop etadi, talaba dekanat "
                                 "saytiga kiradi. O'tkazishni router qiladi — kimni o'tkazishni ham u hal qiladi "
                                 "(6-amaliyda ACL bilan)."],
        fill=PALE, border=None, size=15, align="left", anchor="middle", margin=0.22)
    box(s, LX + 6.25, 5.0, 5.9, 1.65, ["**Ikki SIM-kartali telefon:** telefon bitta, raqam ikkita. Router porti "
                                       "bitta — sub-interfeys ikkita: G0/0.10 va G0/0.20, har biri o'z VLAN'ining "
                                       "gateway'i."],
        fill=PALE, border=None, size=15, align="left", anchor="middle", margin=0.22)

    # 17–18 — router sub-interfeyslari
    def h_sub(s):
        bt = topo(s, LX, TOP, k=0.92, hl=("R1",), pings=[("PC0", "PC1", False)], trunks=("sw1-sw2",))
        y = code(s, LX, bt + 0.08, LW, out("~PC0:", "C:\\>ping 192.168.20.11", "!Request timed out.",
                                           "!Request timed out."), size=12)
        caption(s, LX, y + 0.05, LW, ["Boshqa tarmoqqa paket gateway'ga (192.168.10.1) beriladi — bunday manzil "
                                      "hali hech kimda yo'q. Routerda port bitta, VLAN'lar esa ikkita."],
                size=13, color=DARK, h=0.8)

    def n_sub(s):
        y = code(s, RX, TOP, RW, out("R1#show ip interface brief",
                                     "~" + BRIEF("Interface", "IP-Address", "Status", "Protocol"),
                                     BRIEF("GigabitEthernet0/0", "unassigned", "up", "up"),
                                     "*" + BRIEF("GigabitEthernet0/0.10", "192.168.10.1", "up", "up"),
                                     "*" + BRIEF("GigabitEthernet0/0.20", "192.168.20.1", "up", "up")), size=12)
        caption(s, RX, y + 0.04, RW, "G0/0 ichida ikki sub-interfeys — har biri o'z VLAN'ining gateway'i.", h=0.4)
        return y + 0.4

    pair(d, "Xodim talabalar kompyuteriga yeta olmayapti",
         "R1 → CLI → [yes/no] savoliga no → enable → configure terminal, keyin blok. Sub-interfeyslar uchun ham "
         "%LINK-5-CHANGED ... up xabarlari chiqadi. OK? va Method ustunlari slaydda qisqartirilgan.",
         h_sub, n_sub,
         "Portni «bo'lamiz»: `interface g0/0.10`. Ichida ikki narsa: qaysi VLAN yorlig'i (`encapsulation …`) va "
         "gateway manzili. Asosiy G0/0 ni yoqish ham kerak.",
         cl("r1_subif"),
         ["Tartib muhim: avval `encapsulation`, keyin `ip address` (aks holda xato chiqadi).",
          "`no shutdown` — faqat G0/0 ga; sub-interfeyslar u bilan birga yonadi."], b_size=12, keys=("r1_subif",))

    # 19–20 — routerga qaragan port
    def h_rtr(s):
        bt = topo(s, LX, TOP, k=0.92, hl=("SW1",), trunks=("sw1-sw2",),
                  link_note={"r-sw1": ("access · VLAN 1", RED)})
        y = code(s, LX, bt + 0.08, LW, out("~PC0:", "C:\\>ping 192.168.10.1", "!Request timed out.",
                                           "!Request timed out."), size=12)
        caption(s, LX, y + 0.05, LW, ["Router yorliqli kadrlar yuboryapti (VLAN 10 va 20). Switch'ning unga "
                                      "qaragan porti esa oddiy access — yorliqli kadrni tashlab yuboradi."],
                size=13, color=DARK, h=0.8)

    def n_rtr(s):
        y = code(s, RX, TOP, RW, out("C:\\>ping 192.168.20.11", "~Request timed out.",
                                     "*Reply from 192.168.20.11: bytes=32 time<1ms TTL=127",
                                     "*Reply from 192.168.20.11: bytes=32 time<1ms TTL=127", "",
                                     "C:\\>tracert 192.168.20.11",
                                     "  1   0 ms      0 ms      0 ms      192.168.10.1",
                                     "  2   0 ms      0 ms      0 ms      192.168.20.11"), size=12)
        caption(s, RX, y + 0.04, RW, "TTL=127 — paket bitta routerdan o'tdi. 1-qadam — gateway (R1).", h=0.4)
        return y + 0.4

    pair(d, "Router sozlandi — baribir ping yo'q",
         "Birinchi ping ARP'ga ketadi — timeout bo'lishi mumkin, yana bir marta ping. Vaqtlar (0 ms) sizda boshqacha "
         "bo'lishi mumkin. Keyin PC0 → PC3 (192.168.20.13) ham sinang.",
         h_rtr, n_rtr,
         "Router bilan switch orasida ham ikki VLAN yuradi. SW1 va SW2 orasidagi kabelda nima qilgan edik?",
         cl("sw1_trunk_r"),
         ["Router DTP'ni bilmaydi (trunk haqida «kelishmaydi») — switch tomonida trunk albatta qo'lda yoziladi.",
          "Endi PC0 → PC3 (2-qavat, talabalar) ham ishlaydi: ikki trunk va router orqali."],
         b_size=13, keys=("sw1_trunk_r",))

    # 21 — paketning yo'li
    s = d.slide("Paketning yo'li: PC0 → PC1 (bitta kabeldan ikki marta)")
    rx, ry = 3.25, 1.5
    box(s, rx - 2.1, ry, 4.2, 1.05, None, fill=NAVY, border=NAVY, shape="rect")
    text(s, rx - 2.0, ry + 0.02, 1.0, 0.35, ["R1"], size=14, bold=True, color=WHITE, space=0)
    box(s, rx - 1.95, ry + 0.4, 1.8, 0.5, ["G0/0.10 · .10.1"], fill=LIGHT, border=BLUE, size=12, bold=True,
        color=NAVY)
    box(s, rx + 0.15, ry + 0.4, 1.8, 0.5, ["G0/0.20 · .20.1"], fill=V20F, border=ORANGE, size=12, bold=True,
        color=V20T)
    sx, sy = 3.25, 3.75
    box(s, sx - 1.0, sy, 2.0, 0.45, ["SW1"], fill=NAVY, border=NAVY, size=14, bold=True, color=WHITE)
    line(s, rx - 1.05, sy, rx - 1.05, ry + 1.05, color=BLUE, width=2.5, end_arrow=True)
    line(s, rx + 1.05, ry + 1.05, rx + 1.05, sy, color=ORANGE, width=2.5, end_arrow=True)
    text(s, 0.3, 2.75, 1.75, 0.7, ["2 · yorliq:", "VLAN 10"], size=13, color=BLUE, bold=True, align="right",
         space=0)
    text(s, rx + 1.2, 2.75, 1.8, 0.7, ["4 · yorliq:", "VLAN 20"], size=13, color=ORANGE, bold=True, space=0)
    text(s, rx - 1.25, 2.7, 2.5, 0.6, ["3 · marshrut", "jadvali"], size=12, color=GRAY, align="center", space=0)
    box(s, 0.9, 5.25, 1.4, 0.45, ["PC0"], fill=LIGHT, border=BLUE, size=13, bold=True, color=NAVY, shape="round")
    box(s, 4.2, 5.25, 1.4, 0.45, ["PC1"], fill=V20F, border=ORANGE, size=13, bold=True, color=V20T, shape="round")
    line(s, 1.6, 5.25, sx - 0.6, sy + 0.45, color=BLUE, width=2.5, end_arrow=True)
    line(s, sx + 0.6, sy + 0.45, 4.9, 5.25, color=ORANGE, width=2.5, end_arrow=True)
    text(s, 0.2, 4.45, 1.5, 0.4, ["1 · yorliqsiz"], size=12, color=BLUE, bold=True, align="right")
    text(s, 4.35, 4.35, 2.2, 0.6, ["5 · yorliqsiz"], size=12, color=ORANGE, bold=True)
    caption(s, 0.6, 5.85, 5.9, ["Kabel bitta, paket undan ikki marta o'tadi: borishda VLAN 10, qaytishda VLAN 20. "
                                "Nomi shundan: «tayoqdagi router»."], size=14, color=DARK, h=0.8)
    y = code(s, 6.85, 1.45, 5.9, out("R1#show ip route", "~...",
                                     "*C   192.168.10.0/24 is directly connected,", "       GigabitEthernet0/0.10",
                                     "*C   192.168.20.0/24 is directly connected,", "       GigabitEthernet0/0.20"),
             size=13)
    caption(s, 6.85, y + 0.05, 5.9, "Qisqartirilgan: L (router o'z manzili) qatorlari olib tashlangan.", h=0.35)
    text(s, 6.85, y + 0.5, 5.9, 2.6, [
        "- Router ikki tarmoqni ham «bevosita ulangan» (C) deb biladi — har biri o'z sub-interfeysida.",
        "- PC0 paketni gateway'ga (192.168.10.1) beradi; router uni 192.168.20.0 tarmog'iga — G0/0.20 orqali "
        "jo'natadi.",
        "- `tracert` dagi 1-qadam — aynan shu gateway."], size=15, space=7)

    # 22 — so'rovnoma 3
    poll(d, "So'rovnoma 3", "PC3 (VLAN 20, 192.168.20.13) da Default Gateway katagi bo'sh qolgan. Nima bo'ladi?",
         ["A) PC1 ga (o'z VLAN'i) ping bor, PC0 ga — yo'q", "B) Hech kimga ping yo'q",
          "C) Hammasi ishlaydi — router baribir topadi", "D) SW2 PC3 ning portini o'chiradi"], HINT,
         notes="Javob: A. Gateway faqat boshqa tarmoqqa chiqish uchun kerak; o'z VLAN'idagi kompyuterga to'g'ridan-"
               "to'g'ri yoziladi.")

    # 23 — xatolar
    s = d.slide("Ko'p uchraydigan xatolar")
    table(s, 0.6, 1.4, 12.15, [["Ekranda yoki belgisi", "Sabab", "Nima qilish"],
                               ["`switchport …` → `% Invalid input detected`", "`(config)#` da yozilgan",
                                "avval `interface fa0/1`"],
                               ["`% Access VLAN does not exist. Creating vlan 30`", "bunday VLAN yaratilmagan",
                                "raqamni tekshiring; `vlan 30` → `name …`"],
                               ["bir switch ichida ping bor, ikki switch orasida yo'q",
                                "oradagi port trunk emas yoki VLAN SW2 da yo'q",
                                "ikkala switch'da `show vlan brief`, `show interfaces trunk`"],
                               ["`Gig0/2` `show vlan brief` da yo'q", "trunk port u yerda ko'rinmaydi — xato emas",
                                "`show interfaces trunk`"],
                               ["`% Configuring IP routing on a LAN subinterface…`",
                                "`ip address` `encapsulation` dan oldin", "avval `encapsulation dot1Q 10`"],
                               ["gateway'ga ping yo'q, sub-interfeyslar `down`", "G0/0 o'chiq",
                                "`interface g0/0` → `no shutdown`"],
                               ["gateway'ga ping yo'q, routerda hammasi `up`", "SW1 G0/1 (routerga) trunk emas",
                                "`switchport mode trunk`"],
                               ["o'z VLAN'iga ping bor, boshqasiga yo'q", "kompyuter gateway'i yo'q yoki xato",
                                "gateway = routerning shu VLAN'dagi manzili"],
                               ["`%Configuration of multiple subinterfaces … same VID`",
                                "ikki sub-interfeysda bir xil VLAN", "`.20` da — `encapsulation dot1Q 20`"]],
          [4.85, 3.6, 3.7], size=12, row_h=0.5, aligns="lll")

    # 24 — buyruqlar bir sahifada
    s = d.slide("Buyruqlar bir sahifada")
    lbl(s, 0.6, 1.36, "Switch (ikkalasida)")
    code(s, 0.6, 1.76, 3.95, out("vlan 10", " name XODIMLAR", "vlan 20", " name TALABALAR", "interface fa0/1",
                                 " switchport mode access", " switchport access vlan 10", "interface fa0/2",
                                 " switchport mode access", " switchport access vlan 20",
                                 "~! switch yoki routerga:", "interface g0/2", " switchport mode trunk"), size=13)
    lbl(s, 4.8, 1.36, "Router")
    y = code(s, 4.8, 1.76, 4.3, out("interface g0/0", " no shutdown", "interface g0/0.10", " encapsulation dot1Q 10",
                                    " ip address 192.168.10.1 255.255.255.0", "interface g0/0.20",
                                    " encapsulation dot1Q 20", " ip address 192.168.20.1 255.255.255.0"), size=13)
    caption(s, 4.8, y + 0.08, 4.3, ["Kompyuterlarda gateway — routerning shu VLAN'dagi manzili: .10.1 va .20.1."],
            size=14, color=DARK, h=0.8)
    lbl(s, 9.35, 1.36, "Tekshirish")
    table(s, 9.35, 1.76, 3.4, [["Buyruq", "Nima ko'rsatadi"],
                               ["`show vlan brief`", "VLAN'lar va portlari"],
                               ["`show interfaces trunk`", "trunk portlar"],
                               ["`show ip interface brief`", "router portlari"],
                               ["`show ip route`", "router biladigan tarmoqlar"],
                               ["`ping`, `tracert`", "kompyuterdan"]],
          [1.85, 1.55], size=12, row_h=0.55, aligns="ll")

    # 25 — so'rovnoma 4
    poll(d, "So'rovnoma 4", "Binoga mehmonlar tarmog'i kerak: VLAN 30, 192.168.30.0/24. Eng to'liq javob?",
         ["A) SW1 da `vlan 30` yaratish yetarli", "B) R1 ga yangi kabel va yangi switch",
          "C) Mehmon kompyuterlariga 192.168.30.x yozish yetarli",
          "D) Switch'larda VLAN 30 va portlar, R1 da yangi `g0/0.30`"], HINT,
         notes="Javob: D. Trunk'larga hech narsa qo'shish shart emas — ular standart holatda hamma VLAN'ni o'tkazadi. "
               "Uy vazifasida aynan shu bor.")

    # 26 — xulosa
    s = d.slide("Xulosa")
    text(s, 0.8, 1.45, 11.9, 3.7, [
        "# VLAN — switch portlarini alohida tarmoqlarga bo'lish. Kadr va broadcast o'z VLAN'idan chiqmaydi; "
        "IP'ni o'zgartirish yordam bermaydi.",
        "# Switch'da: `vlan 10` + `name …`, portga — `switchport mode access` + `switchport access vlan 10`. "
        "Tekshirish: `show vlan brief`.",
        "# Switch'lar va router orasidagi kabel — **trunk**: bir nechta VLAN, har kadrda 802.1Q yorlig'i.",
        "# VLAN'lar orasida — router: bitta port, sub-interfeyslar `g0/0.10` + `encapsulation dot1Q 10` + IP.",
        "# Har VLAN — o'z IP tarmog'i; kompyuter gateway'i — routerning shu VLAN'dagi manzili."], size=18, space=9)
    box(s, 0.8, 5.25, 11.9, 1.4, ["**Uyga:** shu tarmoq + uchinchi VLAN (mehmonlar) — o'z jurnal raqamingiz (N) va "
                                  "familiyangiz bilan. Topshiriq LMS'da, muddat: juma, 18-dekabr, 23:59.",
                                  "**Keyingi dars:** juma, 18-dekabr, 15:20 — 5-amaliy: statik va dinamik "
                                  "marshrutlash."],
        fill=PALE, border=None, size=17, align="left", margin=0.25, space=6)
    return d


# ======================================================================
# buyruqlar.txt
# ======================================================================
TXT_SWAP = {}
TXT_PRE = {
    "sw1_vlan": "! SW1 → CLI → Enter. Blok Switch> dan boshlanadi.",
    "sw1_ports": "! SW1# da bo'lsangiz avval: configure terminal\n"
                 "! Keyin PC1 dan: ping 192.168.10.10 → Request timed out. So'ng PC1 ga o'z manzilini qaytaring.",
    "sw2_all": "! SW2 → CLI → Enter. Blok Switch> dan boshlanadi.",
    "sw1_trunk": "! Blok SW1# dan boshlanadi.",
    "sw2_trunk": "! Blok SW2# dan boshlanadi. Keyin PC0 dan: ping 192.168.10.12 → javob bor.",
    "r1_subif": "! R1 → CLI. \"initial configuration dialog? [yes/no]\" savoliga o'zingiz: no → Enter.\n"
                "! Keyin: enable → configure terminal (o'zingiz yozing), so'ng blokni qo'ying.",
    "sw1_trunk_r": "! Blok SW1# dan boshlanadi. Keyin PC0 dan: ping 192.168.20.11 va tracert 192.168.20.11.",
}


def write_txt(path, slide_of):
    L = ["! ============================================================================",
         "! KT 4-amaliy — namoyish buyruqlari (Packet Tracer CLI)",
         "! Qurilma → CLI → blokni nusxalab, oyna pastidagi Paste tugmasini bosing.",
         "! \"!\" bilan boshlangan qatorlar — izoh, ularni nusxalash shart emas (nusxalanib ketsa va xato chiqsa — e'tibor bermang).",
         "! Har blok qaysi rejimdan boshlanishi sarlavhada yozilgan.",
         "! Manzillar: VLAN 10 XODIMLAR 192.168.10.0/24 (R1 .1, PC0 .10, PC2 .12),",
         "!            VLAN 20 TALABALAR 192.168.20.0/24 (R1 .1, PC1 .11, PC3 .13). Maska 255.255.255.0.",
         "! Kabellar: R1 G0/0 — SW1 G0/1, SW1 G0/2 — SW2 G0/1, PC0/PC1 — SW1 Fa0/1, Fa0/2, PC2/PC3 — SW2 Fa0/1, Fa0/2.",
         "! ============================================================================", ""]
    for key, dev_, host, mode, title, items in DEMO:
        start = host + PROMPT[mode]
        L.append(f"! ---- {dev_}: {title} (sl. {slide_of.get(key, '—')}) — boshlanishi: {start}")
        if key in TXT_PRE:
            L += TXT_PRE[key].split("\n")
        rows, _, _ = cli(host, mode, items)
        for _, _, c, m, _ in rows:
            if not c:
                continue
            c = TXT_SWAP.get(c, c)
            sub = m in ("if", "subif", "vlan", "line") and c.split()[0] not in ("interface", "vlan", "line", "end",
                                                                               "exit")
            L.append((" " if sub else "") + c)
        L.append("")
    L += ["! ---- Oxirida har qurilmada saqlash: (config)# da turgan bo'lsangiz",
          "end", "write memory", "",
          "! ---- Tekshirish buyruqlari (# rejimida; (config)# da bo'lsangiz oldiga do)",
          "show vlan brief", "show interfaces trunk", "show interfaces fa0/1 switchport", "show ip interface brief",
          "show ip route", "show running-config", "",
          "! ---- Kompyuterlarda (Desktop → Command Prompt)",
          "! PC0: ping 192.168.10.12     (VLAN ichida, ikki switch orqali)",
          "! PC0: ping 192.168.20.11     (VLAN'lar orasida, router orqali)",
          "! PC0: tracert 192.168.20.13  (1-qadam — 192.168.10.1)",
          "! PC1 «hiyla» (sl. 4 va 8–9): IP Configuration → 192.168.10.50, keyin ping 192.168.10.10",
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
