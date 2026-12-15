# -*- coding: utf-8 -*-
"""KT 2-amaliy, 2-versiya (kurs 22, o'zbekcha): IP manzil, mask va gateway — oddiydan murakkabga.

1-versiya (make_slides_2amaliy.py) ikkilik sanoqdan boshlangan edi — talabalar tushunmadi.
Bu versiyada ikkilik yo'q: IP = ko'cha + uy, mask = trafaret, "256 − son = quti hajmi",
6 ta daraja (1 router + 2 tarmoq → VLSM). Har misol ikki slaydda: A — savol (? sariq), B — javob.

Ishga tushirish:  python KT/onlayn/make_slides_2amaliy_v2.py [--no-pdf] [--kalit]
Natija: KT/onlayn/2-amaliy/2-versiya/slaydlar.pptx + .pdf
--kalit: topshiriq variantlari kalitini HTML jadval qilib chiqaradi (yoriqnoma.html uchun).
Hamma manzillar ipaddress bilan tekshiriladi (check_* funksiyalar) — xato bo'lsa skript to'xtaydi.
"""
import ipaddress as ipa
import sys
from pathlib import Path

from lxml import etree
from pptx.enum.text import PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches

sys.path.insert(0, str(Path(__file__).parent))
from pptx_kit import (BLUE, DARK, FONT, GRAY, GREEN, LGRAY, LIGHT, NAVY, NO_STYLE_GRID, ORANGE,  # noqa: E402
                      PALE, RED, WHITE, YELLOW, Deck, _cell, _runs, box, code, dev, export_pdf, line, pc,
                      poll, text)

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "KT/onlayn/2-amaliy/2-versiya"
HINT = "Javobni BBB so'rovnomasida belgilang."
HL = "FFE699"      # sariq — topiladigan joylar
PCC = ORANGE       # kompyuter rangi (router — NAVY)
M24, M16 = "255.255.255.0", "255.255.0.0"
M27, M28, M29 = "255.255.255.224", "255.255.255.240", "255.255.255.248"


# ======================================================================
# Tekshirish (ipaddress)
# ======================================================================
def net_of(ip, mask):
    return ipa.ip_interface(f"{ip}/{mask}").network


def same(a, b, mask):
    return net_of(a, mask) == net_of(b, mask)


def host_ok(ip, mask):
    i = ipa.ip_interface(f"{ip}/{mask}")
    return i.ip not in (i.network.network_address, i.network.broadcast_address)


def check_example(lans, mask):
    """lans: [(port, router_ip, [(pc, ip), ...], net_label)] — har PC o'z routeri bilan bitta tarmoqda,
    tarmoqlar bir-biriga tushmaydi."""
    nets = []
    for port, rip, pcs, lbl in lans:
        assert host_ok(rip, mask), (rip, mask)
        for _, ip in pcs:
            assert host_ok(ip, mask), (ip, mask)
            assert same(ip, rip, mask), (ip, rip, mask)
        n = net_of(rip, mask)
        if lbl:
            assert str(n) == lbl, (n, lbl)
        for m in nets:
            assert not n.overlaps(m), (n, m)
        nets.append(n)


# ======================================================================
# Chizish yordamchilari
# ======================================================================
def router(s, cx, cy, label="Router", w=1.5, h=0.55, size=13):
    return box(s, cx - w / 2, cy - h / 2, w, h, [label], fill=NAVY, border=NAVY, size=size, bold=True,
               color=WHITE, shape="oval")


def tag(s, cx, cy, port, ip, w=1.2, size=12):
    q = "?" in ip
    return box(s, cx - w / 2, cy - 0.27, w, 0.54,
               [(port, {"bold": True, "color": BLUE}), (ip, {"color": RED if q else DARK, "bold": q})],
               fill=HL if q else WHITE, border=BLUE, size=size, shape="round", bw=1.0, margin=0.03, space=0)


def topo(s, lans, x0=0.5, x1=6.7, ry=1.78, sy=3.1, py=4.0, rlabel="Router", show_net=True, size=12,
         hide=()):
    """Router tepada, LAN'lar pastda. lans: [(port, router_ip, [(pc, ip)], net_label)].
    hide: yashiriladigan narsalar to'plami: (port, 'ip') yoki (pc, 'ip') → '?'.
    Qaytaradi: {'r': (x, y), 'sw': [(x, y)], 'pc': {nom: (x, y)}}."""
    n = len(lans)
    rx = (x0 + x1) / 2
    span = (x1 - x0) / n
    pos = {"r": (rx, ry), "sw": [], "pc": {}}
    for i, (port, rip, pcs, lbl) in enumerate(lans):
        sx = x0 + (i + 0.5) * span
        if abs(sx - rx) < 0.05:
            ox, oy = 0, 0.275
        else:
            ox, oy = (-0.42 if sx < rx else 0.42), 0.22
        line(s, rx + ox, ry + oy, sx, sy - 0.21, color=DARK, width=1.75)
        t = 0.5 if n < 3 else (0.4 if ox == 0 else 0.64)   # 3 ta LAN'da yorliqlar bir-biriga tegmasin
        mx, my = rx + ox + t * (sx - rx - ox), ry + oy + t * (sy - 0.21 - ry - oy)
        tag(s, mx, my, port, "?" if (port, "ip") in hide else rip, size=size)
        dev(s, sx, sy, f"SW{i + 1}", w=1.2, h=0.42, size=12)
        pos["sw"].append((sx, sy))
        k = len(pcs)
        for j, (nm, ip) in enumerate(pcs):
            cx = sx + (j - (k - 1) / 2) * 1.3
            line(s, sx + (cx - sx) * 0.3, sy + 0.21, cx, py - 0.22, color=DARK, width=1.5)
            shown = "?" if (nm, "ip") in hide else ip
            pc(s, cx, py, nm, shown, w=1.0, h=0.44, size=12, sub_size=12,
               sub_color=RED if shown == "?" else DARK)
            pos["pc"][nm] = (cx, py)
        if show_net and lbl:
            text(s, sx - span / 2, py + 0.55, span, 0.35, [lbl], size=13, bold=True, color=GRAY, align="center")
    router(s, rx, ry, rlabel)
    return pos


def atable(s, x, y, w, rows, widths, size=14, row_h=0.4, hl=(), colors=None, bold=(), aligns=None, head=True):
    """Jadval: hl — sariq kataklar {(r, c)}, '?' — qizil, qalin."""
    colors = colors or {}
    nr, nc = len(rows), len(rows[0])
    gf = s.shapes.add_table(nr, nc, Inches(x), Inches(y), Inches(w), Inches(row_h * nr))
    tbl = gf.table
    tblPr = tbl._tbl.tblPr
    sid = tblPr.find(qn("a:tableStyleId"))
    if sid is None:
        sid = etree.SubElement(tblPr, qn("a:tableStyleId"))
    sid.text = NO_STYLE_GRID
    tbl.first_row = head
    tbl.horz_banding = False
    tot = sum(widths)
    for i, cw in enumerate(widths):
        tbl.columns[i].width = Inches(w * cw / tot)
    for r in range(nr):
        tbl.rows[r].height = Inches(row_h)
        for c in range(nc):
            cell = tbl.cell(r, c)
            v = rows[r][c]
            is_head = head and r == 0
            _cell(cell, LIGHT if is_head else (HL if (r, c) in hl else WHITE))
            p = cell.text_frame.paragraphs[0]
            if aligns:
                p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[aligns[c]]
            q = v == "?"
            col = RED if q else colors.get((r, c), NAVY if is_head else DARK)
            _runs(p, v, size, col, is_head or q or (r, c) in bold, FONT)
    return gf


def ex_rows(lans, mask, hide=(), switches=True):
    """Manzillar jadvali: Qurilma | IP manzil | Mask | Gateway. '?' — yashirilgan."""
    rows = [["Qurilma", "IP manzil", "Mask", "Gateway"]]
    for port, rip, pcs, _ in lans:
        rows.append([f"Router {port}", "?" if (port, "ip") in hide else rip, mask, "—"])
    for port, rip, pcs, _ in lans:
        for nm, ip in pcs:
            rows.append([nm, "?" if (nm, "ip") in hide else ip, mask, "?" if (nm, "gw") in hide else rip])
    if switches:
        sw = ", ".join(f"SW{i + 1}" for i in range(len(lans)))
        rows.append([sw, "kerak emas", "—", "—"])
    return rows


def found_cells(lans, hide):
    """B slaydda sariq bo'ladigan kataklar (A da '?' bo'lganlar)."""
    cells = set()
    r = 1
    for port, *_ in lans:
        if (port, "ip") in hide:
            cells.add((r, 1))
        r += 1
    for port, rip, pcs, _ in lans:
        for nm, _ in pcs:
            if (nm, "ip") in hide:
                cells.add((r, 1))
            if (nm, "gw") in hide:
                cells.add((r, 3))
            r += 1
    return cells


def addr_table(s, lans, mask, hide=(), answer=False, x=6.95, y=1.55, w=5.8, size=14, row_h=0.42, mask_hl=False):
    rows = ex_rows(lans, mask, () if answer else hide)
    hl = found_cells(lans, hide)
    if mask_hl:
        hl |= {(r, 2) for r in range(1, len(rows) - 1)}
    return atable(s, x, y, w, rows, [1.55, 1.45, 1.6, 1.3], size=size, row_h=row_h, hl=hl,
                  bold={c for c in hl} if answer else set(), aligns="llll")


def ask_box(s, x, y, w, h, paras, size=16):
    """A slayd: 'Qanday topamiz?' — punktir ramka."""
    return box(s, x, y, w, h, paras, fill=WHITE, border=BLUE, size=size, align="left", anchor="top",
               dash=True, margin=0.22, space=4)


def note_box(s, x, y, w, h, paras, size=16, fill=PALE):
    return box(s, x, y, w, h, paras, fill=fill, border=None, size=size, align="left", anchor="top",
               margin=0.22, space=4)


def strip(s, x, y, w, g, groups, marks=None, h=0.5, size=13, caps=None, free=()):
    """Qutilar. g — quti hajmi; groups — chiziladigan qutilar (0 dan); orasida bo'shliq bo'lsa '…'.
    marks: {son: (yorliq, rang)}. caps: {quti: izoh}. free: 'bo'sh' deb ko'rsatiladigan qutilar."""
    marks = marks or {}
    caps = caps or {}
    items, prev = [], None
    for k in groups:
        if prev is not None and k - prev > 1:
            items.append(None)
        items.append(k)
        prev = k
    ng = sum(1 for i in items if i is not None)
    gapw, sep, pad = 0.4, 0.12, 0.05
    nsep = len(items) - 1
    avail = w - (len(items) - ng) * gapw - nsep * sep
    if g <= 8:
        cw = min(0.52, (avail - ng * 2 * pad) / (ng * g))
        bw = g * cw + 2 * pad
    else:
        bw = avail / ng
    cx = x
    for it in items:
        if it is None:
            text(s, cx, y, gapw, h, ["…"], size=18, bold=True, color=GRAY, align="center", anchor="middle")
            cx += gapw + sep
            continue
        start = it * g
        if g <= 8:
            box(s, cx, y, bw, h, None, fill=WHITE, border=GRAY, bw=1.25, shape="round")
            for j in range(g):
                n = start + j
                lab = marks.get(n)
                box(s, cx + pad + j * cw + 0.015, y + 0.07, cw - 0.03, h - 0.14, [str(n)],
                    fill=lab[1] if lab else PALE, border=None, size=size, bold=bool(lab),
                    color=WHITE if lab else DARK, margin=0.0)
        else:
            isfree = it in free
            box(s, cx, y, bw, h, None, fill=WHITE if isfree else PALE, border=GRAY, bw=1.25, shape="round",
                dash=isfree)
            inside = sorted(n for n in marks if start <= n < start + g)
            text(s, cx, y + 0.02, bw, 0.32, [f"{start} … {start + g - 1}"], size=size, bold=True, color=NAVY,
                 align="center")
            if isfree:
                text(s, cx, y + 0.3, bw, 0.3, ["bo'sh"], size=size - 1, color=GRAY, align="center")
            if inside:
                chw = min(1.1, (bw - 0.1) / len(inside))
                x0 = cx + (bw - chw * len(inside)) / 2
                for k_, n in enumerate(inside):
                    lab, colr = marks[n]
                    box(s, x0 + k_ * chw + 0.03, y + h - 0.36, chw - 0.06, 0.3, [f"{lab} .{n}"], fill=colr,
                        border=None, size=size - 2, bold=True, color=WHITE, margin=0.0)
        cap = caps.get(it, f"{it + 1}-quti")
        text(s, cx, y + h + 0.02, bw, 0.3, [cap], size=12, color=GRAY, align="center")
        cx += bw + sep
    return cx


def vbar(s, x, y, w, segs, h=0.55, size=13):
    """0..255 manzillar chizig'i: segs = [(yorliq, hajm, bo'shmi)]."""
    u = w / 256
    cx = x
    for lbl, n, free in segs:
        box(s, cx, y, n * u, h, [lbl], fill=WHITE if free else LIGHT, border=BLUE, size=size,
            color=GRAY if free else NAVY, bold=not free, dash=free, margin=0.02)
        cx += n * u
    text(s, x, y + h + 0.02, 1.0, 0.3, [".0"], size=12, color=GRAY)
    text(s, x + w - 1.0, y + h + 0.02, 1.0, 0.3, [".255"], size=12, color=GRAY, align="right")


def circle(s, cx, cy, n, d=0.4, fill=ORANGE):
    return box(s, cx - d / 2, cy - d / 2, d, d, [str(n)], fill=fill, border=None, size=14, bold=True,
               color=WHITE, shape="oval", margin=0.0)


def card(s, x, y, w, h, title, lines, symptom, answer=None, code_size=12):
    box(s, x, y, w, h, None, fill=WHITE, border=LGRAY, bw=1.0)
    text(s, x + 0.15, y + 0.08, w - 0.3, 0.35, [title], size=16, bold=True, color=NAVY)
    ch = 0.12 + 0.205 * len(lines)
    code(s, x + 0.15, y + 0.45, w - 0.3, ch, lines, size=code_size)
    yy = y + 0.5 + ch
    text(s, x + 0.15, yy, w - 0.3, 0.5, [symptom], size=13, color=DARK)
    if answer:
        box(s, x + 0.15, y + h - 0.78, w - 0.3, 0.7, answer, fill="E8F5E9", border=None, size=13,
            align="left", anchor="middle", margin=0.12, space=0)


# ======================================================================
# Misollar (hammasi tekshiriladi)
# ======================================================================
EX1 = [("G0/0", "192.168.1.1", [("PC1", "192.168.1.10")], "192.168.1.0/24"),
       ("G0/1", "192.168.2.1", [("PC2", "192.168.2.10")], "192.168.2.0/24")]
EX2 = [("G0/0", "192.168.1.1", [("PC1", "192.168.1.10"), ("PC2", "192.168.1.11")], "192.168.1.0/24"),
       ("G0/1", "192.168.2.1", [("PC3", "192.168.2.10"), ("PC4", "192.168.2.11")], "192.168.2.0/24")]
EX3 = [("G0/0", "192.168.1.1", [("PC1", "192.168.1.10")], "192.168.1.0/24"),
       ("G0/1", "192.168.2.1", [("PC2", "192.168.2.10")], "192.168.2.0/24"),
       ("G0/2", "192.168.3.1", [("PC3", "192.168.3.10")], "192.168.3.0/24")]
EX5 = [("G0/0", "192.168.1.1", [("PC1", "192.168.1.10")], "192.168.1.0/28"),
       ("G0/1", "192.168.1.17", [("PC2", "192.168.1.20")], "192.168.1.16/28")]
EX6 = [("G0/0", "192.168.5.1", [("PC1", "192.168.5.30")], "192.168.5.0/27"),
       ("G0/1", "192.168.5.33", [("PC2", "192.168.5.62")], "192.168.5.32/27"),
       ("G0/2", "192.168.5.65", [("PC3", "192.168.5.94")], "192.168.5.64/27")]
check_example(EX1, M24)
check_example(EX2, M24)
check_example(EX3, M24)
check_example(EX5, M28)
check_example(EX6, M27)
# 6-misol qoidasi: router — birinchi bo'sh, PC — oxirgi bo'sh
for _, rip, pcs, lbl in EX6:
    n = ipa.ip_network(lbl)
    assert ipa.ip_address(rip) == n.network_address + 1 and ipa.ip_address(pcs[0][1]) == n.broadcast_address - 1
# 3-daraja teaser: mask 248 bilan router .1 va PC .10 har xil, .5 bitta tarmoqda
assert not same("192.168.1.1", "192.168.1.10", M29) and same("192.168.1.1", "192.168.1.5", M29)
assert not same("192.168.1.1", "192.168.1.8", M29) and not host_ok("192.168.1.7", M29)
# mask 254: [0 1] bitta, .1 va .10 har xil; mask 255.255.0.0: 1.1 va 2.1 bitta tarmoq (overlaps)
M31 = "255.255.255.254"
assert same("192.168.1.0", "192.168.1.1", M31) and same("193.5.7.0", "193.5.7.1", M31)
assert not same("192.168.1.1", "192.168.1.10", M31) and not same("192.168.1.0", "192.168.2.1", M31)
assert same("192.168.1.1", "192.168.2.1", M16) and str(net_of("192.168.2.1", M16)) == "192.168.0.0/16"
# 5-misol: max qurilma
_n28 = ipa.ip_network("192.168.1.0/28")
assert _n28.num_addresses - 2 - 1 == 13 and str(_n28.broadcast_address) == "192.168.1.15"
# 7-misol VLSM: 192.168.20.0/24 — 50, 25, 10
VLSM7 = [("Kompyuter sinfi", 50), ("Kafedra", 25), ("Dekanat", 10)]


def quti(n_pc):
    need = n_pc + 3
    g = 4
    while g < need:
        g *= 2
    return need, g


def vlsm(base, items):
    """items — kattasidan kichigiga: [(nom, pc)] → [(nom, pc, kerak, quti, prefiks, mask, tarmoq, router, bc)]"""
    net = ipa.ip_network(base)
    cur = int(net.network_address)
    out = []
    for nom, k in items:
        need, g = quti(k)
        p = 32 - (g.bit_length() - 1)
        n = ipa.ip_network(f"{ipa.ip_address(cur)}/{p}")   # strict: noto'g'ri boshlansa ValueError
        assert n.subnet_of(net)
        out.append((nom, k, need, g, p, str(n.netmask), n.network_address, n.network_address + 1,
                    n.broadcast_address))
        cur += g
    assert cur <= int(net.broadcast_address) + 1
    return out


V7 = vlsm("192.168.20.0/24", VLSM7)
assert [str(r[6]) for r in V7] == ["192.168.20.0", "192.168.20.64", "192.168.20.96"]
# VLSM xatosi: dekanatdan boshlab, kafedra /27 ni .16 dan — ustma-ust
assert ipa.ip_interface("192.168.20.17/27").network.overlaps(ipa.ip_network("192.168.20.0/28"))
assert str(ipa.ip_interface("192.168.20.17/27").network) == "192.168.20.0/27"
# 5-daraja misollari
for k, g in [(25, 32), (10, 16), (5, 8), (6, 16), (14, 32)]:
    assert quti(k)[1] == g, (k, quti(k))

# Topshiriq variantlari
V2 = {0: 26, 1: 27, 2: 28, 3: 29, 4: 27, 5: 28, 6: 26, 7: 29, 8: 28, 9: 27}
V3 = {0: (100, 50, 20), 1: (60, 25, 12), 2: (45, 12, 5), 3: (100, 55, 40), 4: (55, 28, 5),
      5: (90, 50, 12), 6: (25, 20, 10), 7: (70, 26, 13), 8: (50, 40, 20), 9: (120, 10, 5)}


def key2(p, N=0):
    """2-qism: 192.168.N.0, prefiks p, ikki tarmoq (1- va 2-quti). Oxirgi son bo'yicha."""
    g = 2 ** (32 - p)
    rows = []
    for k in range(2):
        n = ipa.ip_network(f"192.168.{N}.{k * g}/{p}")
        hosts = list(n.hosts())
        rows.append((str(n.network_address).split(".")[-1], str(hosts[0]).split(".")[-1],
                     str(hosts[1]).split(".")[-1], str(hosts[-1]).split(".")[-1],
                     str(n.broadcast_address).split(".")[-1]))
    return g, str(ipa.ip_network(f"0.0.0.0/{p}").netmask), rows


for d_, p_ in V2.items():
    g_, m_, r_ = key2(p_)
    assert int(r_[1][0]) == g_


def key3(row, N=0):
    return vlsm(f"172.16.{N}.0/24", [("A", row[0]), ("B", row[1]), ("C", row[2])])


for d_, r_ in V3.items():
    assert list(r_) == sorted(r_, reverse=True)
    key3(r_)


# ======================================================================
# Slaydlar
# ======================================================================
def ex_pair(d, title_a, title_b, lans, mask, hide, ask, explain, notes_a=None, notes_b=None, extra_b=None,
            topo_kw=None, table_kw=None, mask_hl=False, net_a=True):
    topo_kw = topo_kw or {}
    table_kw = table_kw or {}
    s = d.slide(title_a, notes=notes_a)
    topo(s, lans, hide=hide, show_net=net_a, **topo_kw)   # net_a=False: tarmoq nomi ham javobning bir qismi
    addr_table(s, lans, mask, hide, answer=False, mask_hl=mask_hl, **table_kw)
    ask(s)
    sa = s
    s = d.slide(title_b, notes=notes_b)
    topo(s, lans, **topo_kw)
    addr_table(s, lans, mask, hide, answer=True, mask_hl=mask_hl, **table_kw)
    explain(s)
    if extra_b:
        extra_b(s)
    return sa, s


def build():
    d = Deck("Kompyuter tarmoqlari · 2-amaliy mashg'ulot (2-versiya)")

    # 1 — sarlavha
    s = d.slide()
    text(s, 0.9, 1.45, 7, 0.5, ["Kompyuter tarmoqlari"], size=20, color=BLUE)
    text(s, 0.9, 1.95, 7.2, 0.9, ["2-amaliy mashg'ulot"], size=40, bold=True, color=NAVY)
    text(s, 0.9, 2.9, 6.6, 1.3, ["IP manzil, mask va gateway:", "oddiydan murakkabga"], size=28, space=0)
    line(s, 0.95, 4.4, 6.9, 4.4, color=BLUE, width=2)
    text(s, 0.9, 4.55, 6.5, 0.9, ["Onlayn dars · 16-dekabr 2026", "Packet Tracer va daftar kerak bo'ladi"],
         size=18, color=GRAY, space=2)
    topo(s, EX1, x0=7.3, x1=12.7, ry=1.9, sy=3.2, py=4.1)

    # 2 — ipconfig
    s = d.slide("Kompyuteringizda shu uch qator bor",
                notes="Chatga mask va gateway'larini yozdiring. Ko'pchilikda 255.255.255.0 va 192.168.x.1 chiqadi. "
                      "'Bugun shu uch qatorning ma'nosini bilib olamiz.'")
    code(s, 0.6, 1.5, 7.1, 3.05, [
        r"C:\Users\Talaba>ipconfig", "",
        "Windows IP Configuration", "",
        "Wireless LAN adapter Wi-Fi:", "",
        ("   IPv4 Address. . . . . . . . . . . : 192.168.1.105", NAVY),
        ("   Subnet Mask . . . . . . . . . . . : 255.255.255.0", NAVY),
        ("   Default Gateway . . . . . . . . . : 192.168.1.1", NAVY)], size=14)
    text(s, 0.6, 4.6, 7.1, 0.35, ["Namuna. Sizda raqamlar boshqacha bo'lishi mumkin."], size=13, color=GRAY)
    text(s, 8.0, 1.5, 4.8, 2.2, [
        "# **Win + R** → `cmd` → Enter",
        "# `ipconfig` → Enter",
        "# **Subnet Mask** va **Default Gateway** qatorlarini chatga yozing"], size=19, space=10)
    note_box(s, 8.0, 3.75, 4.75, 1.2, ["Telefondan kirganlar: Wi-Fi sozlamalari → ulangan tarmoq → batafsil."],
             size=15)
    box(s, 0.6, 5.2, 12.15, 1.5, [
        "Bugun shu uch qatorni o'qishni o'rganamiz:",
        "**IP** — kompyuterning manzili  ·  **Mask** — manzilning qaysi qismi tarmoq  ·  "
        "**Gateway** — tarmoqdan chiqish eshigi"],
        fill=PALE, border=None, size=19, align="left", margin=0.25, space=6)

    # 3 — darajalar
    s = d.slide("Bugungi yo'l: 6 ta daraja")
    text(s, 0.6, 1.4, 12.1, 0.9, [
        "Har darajada avval **savol**: jadvalda **?** turgan joylarni o'zingiz topasiz, chatga yozasiz.",
        "Keyingi slaydda — **javob**. Oldingi daraja tushunarli bo'lsa, keyingisi oson."], size=18, space=4)
    steps = [("1-daraja", "1 router, 2 tarmoq, mask /24 · Packet Tracer"), ("2-daraja", "Ko'proq kompyuter, 3-tarmoq"),
             ("3-daraja", "Boshqa mask: qutilar"), ("4-daraja", "Jadvalni o'zingiz to'ldirasiz"),
             ("5-daraja", "Mask'ni o'zingiz tanlaysiz"), ("6-daraja", "Har xil o'lchamli tarmoqlar (VLSM)")]
    for i, (h_, t_) in enumerate(steps):
        bh = 1.15 + i * 0.5
        x = 0.6 + i * 2.04
        box(s, x, 6.55 - bh, 1.94, bh, [h_, (t_, {"bold": False, "size": 15, "color": DARK})],
            fill=LIGHT if i < 2 else PALE, border=BLUE, size=17, bold=True, color=NAVY, anchor="top",
            align="left", margin=0.12, space=3)

    # 4 — IP = ko'cha + uy
    s = d.slide("IP manzil — uy manzili kabi")
    for i, v in enumerate(["192", "168", "1"]):
        box(s, 0.8 + i * 1.75, 1.6, 1.45, 0.75, [v], fill=LIGHT, border=BLUE, size=30, bold=True, color=NAVY)
        text(s, 0.8 + i * 1.75 + 1.45, 1.6, 0.3, 0.75, ["."], size=30, bold=True, align="center", anchor="middle")
    box(s, 0.8 + 3 * 1.75, 1.6, 1.45, 0.75, ["10"], fill="FBE5D6", border=PCC, size=30, bold=True, color=PCC)
    line(s, 0.85, 2.55, 5.0, 2.55, color=BLUE, width=2.5)
    text(s, 0.8, 2.6, 4.3, 0.75, ["ko'cha = **tarmoq**"], size=20, color=NAVY, align="center")
    line(s, 6.1, 2.55, 7.5, 2.55, color=PCC, width=2.5)
    text(s, 5.75, 2.6, 2.1, 0.75, ["uy = **qurilma**"], size=20, color=PCC, align="center")
    note_box(s, 8.4, 1.55, 4.35, 2.0, [
        "To'rtta son, har biri **0 dan 255 gacha**.",
        "Pochtachi avval **ko'chani** topadi, keyin **uyni**. Kompyuter ham shunday."], size=17)
    atable(s, 0.8, 3.65, 11.95, [
        ["Birinchi qurilma", "Ikkinchi qurilma", "Birinchi 3 son", "Natija"],
        ["192.168.1.10", "192.168.1.11", "bir xil: 192.168.1", "bitta tarmoq — qo'shnilar ✓"],
        ["192.168.1.10", "192.168.1.250", "bir xil: 192.168.1", "bitta tarmoq ✓"],
        ["192.168.1.10", "192.168.2.10", "har xil: 1 va 2", "boshqa tarmoq — router kerak ✗"]],
        [2.3, 2.3, 2.6, 4.0], size=17, row_h=0.5, aligns="llll",
        colors={(1, 3): GREEN, (2, 3): GREEN, (3, 3): RED})
    text(s, 0.8, 5.85, 11.9, 0.6, ["Hozircha qoida shu: mask **255.255.255.0** bo'lsa, birinchi 3 son tarmoqni bildiradi. "
                                   "Boshqa mask — 3-darajada."], size=16, color=GRAY)

    # 5 — mask = trafaret
    s = d.slide("Mask — trafaret: qaysi sonlar bir xil bo'lishi kerak",
                notes="Mask raqam tanlamaydi. U faqat ikki IP'ni solishtirish qoidasini beradi.")
    xs = [2.2 + i * 2.0 for i in range(4)]
    text(s, 0.5, 1.6, 1.6, 0.6, ["IP"], size=20, bold=True, color=NAVY, anchor="middle")
    text(s, 0.5, 2.35, 1.6, 0.6, ["Mask"], size=20, bold=True, color=NAVY, anchor="middle")
    for i, (a, m) in enumerate(zip(["192", "168", "1", "10"], ["255", "255", "255", "0"])):
        box(s, xs[i], 1.6, 1.6, 0.6, [a], fill=LIGHT if i < 3 else "FBE5D6", border=BLUE if i < 3 else PCC,
            size=24, bold=True, color=NAVY if i < 3 else PCC)
        box(s, xs[i], 2.35, 1.6, 0.6, [m], fill=PALE, border=GRAY, dash=True, size=24, bold=True, color=DARK)
        text(s, xs[i] - 0.2, 3.0, 2.0, 0.7, ["bir xil bo'lsin" if i < 3 else "qaralmaydi"], size=16,
             bold=True, color=BLUE if i < 3 else GRAY, align="center")
    note_box(s, 10.45, 1.6, 2.3, 2.0, ["**255** — bu son ikkala qurilmada bir xil bo'lsin.",
                                       "**0** — bu songa qaralmaydi."], size=15)
    text(s, 0.6, 3.85, 12.1, 0.5, ["255.255.255.0 → birinchi 3 son bir xil bo'lsa — **bitta tarmoq**. "
                                   "Bitta tarmoq ichida manzillar uch xil:"], size=18)
    box(s, 0.6, 4.5, 2.7, 1.15, ["192.168.1.0", ("tarmoqning nomi", {"size": 14, "color": GRAY, "bold": False})],
        fill=LIGHT, border=BLUE, size=18, bold=True, color=NAVY)
    box(s, 3.3, 4.5, 6.75, 1.15, ["192.168.1.1  …  192.168.1.254",
                                  ("qurilmalar uchun — 254 ta", {"size": 14, "color": GRAY, "bold": False})],
        fill=WHITE, border=BLUE, size=18, bold=True, color=NAVY)
    box(s, 10.05, 4.5, 2.7, 1.15, ["192.168.1.255", ("hammaga xabar (broadcast)", {"size": 14, "color": GRAY,
                                                                                 "bold": False})],
        fill=LIGHT, border=BLUE, size=18, bold=True, color=NAVY)
    text(s, 0.6, 5.85, 12.1, 0.6, ["Birinchi va oxirgi manzil qurilmaga **berilmaydi**."], size=16, color=GRAY)

    # 6 — router, switch, gateway
    s = d.slide("Router, switch va gateway")
    topo(s, EX1, x0=0.5, x1=6.7)
    text(s, 7.1, 1.5, 5.7, 3.6, [
        "- **Switch** — bitta tarmoq ichidagi qurilmalarni ulaydi. IP kerak emas.",
        "- **Router** — tarmoqlarni bir-biriga ulaydi. Har bir porti — **alohida tarmoq**.",
        "- **Gateway** — routerning **kompyuter bilan bitta tarmoqdagi** porti. PC1 uchun — 192.168.1.1."],
         size=18, space=12)
    box(s, 0.6, 5.2, 12.15, 1.35, [
        "Mahalla misolida: switch — mahalla ichidagi ko'cha, router — mahallalar orasidagi chorraha, "
        "gateway — mahalladan chiqish **darvozasi**. Boshqa mahallaga faqat darvoza orqali chiqiladi."],
        fill=PALE, border=None, size=18, align="left", margin=0.25)

    # 7 — so'rovnoma 1
    poll(d, "So'rovnoma 1", "Kompyuter: 192.168.1.10, mask 255.255.255.0. Qaysi qurilma u bilan bitta tarmoqda?",
         ["A) 192.168.2.10", "B) 192.168.1.200", "C) 193.168.1.10", "D) 10.168.1.10"], HINT,
         notes="Javob: B. Birinchi 3 son bir xil: 192.168.1. C da 1-son boshqa (193), D da 1-son boshqa.")

    # 8–9 — 1-misol
    hide1 = {("PC1", "ip"), ("PC1", "gw"), ("PC2", "ip"), ("PC2", "gw")}

    def ask1(s):
        ask_box(s, 0.6, 5.05, 12.15, 1.6, [
            "**Qanday topamiz?**",
            "PC'ning IP manzili: birinchi 3 son — routerning shu tomondagi portidek, oxirgisi — istalgan bo'sh son (masalan 10).",
            "Gateway: routerning **qaysi porti** PC bilan bitta tarmoqda?"], size=16)

    def expl1(s):
        note_box(s, 0.6, 5.05, 12.15, 1.6, [
            "- PC1 → **192.168.1.10**: birinchi 3 son G0/0 dagidek. PC2 → **192.168.2.10**: G0/1 dagidek.",
            "- Gateway = routerning shu tarmoqdagi IP'si: PC1 → **192.168.1.1**, PC2 → **192.168.2.1**.",
            "- Router jadvalidagi IP → kompyuterning gateway'i. Switch'larga IP kerak emas."], size=16)

    ex_pair(d, "1-daraja · 1-misol: ikki tarmoq, bitta router", "1-misol: javob", EX1, M24, hide1, ask1, expl1,
            notes_a="Chatga: PC1 va PC2 ning IP va gateway'i. 30–40 soniya kuting.",
            notes_b="Bu — Packet Tracer'da quradigan tarmog'imiz (11-slayd).")

    # 10 — paket yo'li
    s = d.slide("PC1 → PC2: paket qanday boradi")
    pos = topo(s, EX1, x0=0.5, x1=6.7)
    (p1x, p1y), (p2x, p2y) = pos["pc"]["PC1"], pos["pc"]["PC2"]
    rx, ry = pos["r"]
    (s1x, s1y), (s2x, s2y) = pos["sw"]
    circle(s, p1x - 0.75, p1y - 0.05, 1)
    circle(s, (rx + s1x) / 2 - 0.85, (ry + s1y) / 2, 2)
    circle(s, rx + 1.0, ry - 0.05, 3)
    circle(s, p2x + 0.75, p2y - 0.05, 4)
    text(s, 7.0, 1.5, 5.8, 4.6, [
        "# PC1 solishtiradi: 192.168.**2**.10 — men 192.168.**1** dagiman. **Boshqa tarmoq.**",
        "# Demak paketni o'zi yubormaydi — **gateway'ga** (192.168.1.1) beradi. SW1 routerga yetkazadi.",
        "# Router: \"192.168.2.0 tarmog'i — G0/1 portimda\". Paketni o'sha portdan chiqaradi.",
        "# SW2 paketni PC2 ga yetkazadi. Javob xuddi shu yo'l bilan qaytadi."], size=17, space=10)
    box(s, 0.6, 5.3, 12.15, 1.2, ["Ikkala kompyuter **bitta tarmoqda** bo'lsa, paket routerga bormaydi — "
                                  "switch o'zi yetkazadi."], fill=PALE, border=None, size=18, align="left",
        margin=0.25)

    # 11 — Packet Tracer'da quramiz
    s = d.slide("Packet Tracer'da: 1-misolni quramiz",
                notes="Ekranni ulashing. Har qadamdan keyin: 'Kim bajardi — chatga +'.")
    text(s, 0.6, 1.45, 6.3, 4.0, [
        "# **Routers → 2911**, **Switches → 2960** × 2, **End Devices → PC** × 2.",
        "# Kabel — **Copper Straight-Through**: Router G0/0 → SW1 G0/1, Router G0/1 → SW2 G0/1, PC → switch Fa0/1.",
        "# Router → **CLI** → savol chiqsa `no` → o'ngdagi buyruqlar.",
        "# PC → **Desktop → IP Configuration**: IP, Subnet Mask, Default Gateway — 1-misol jadvalidan."],
         size=17, space=10)
    code(s, 7.2, 1.45, 5.55, 3.55, [
        "enable",
        "configure terminal",
        "interface g0/0",
        " ip address 192.168.1.1 255.255.255.0",
        " no shutdown",
        "interface g0/1",
        " ip address 192.168.2.1 255.255.255.0",
        " no shutdown",
        "end"], size=15)
    note_box(s, 0.6, 5.4, 12.15, 1.15, [
        "Router portlari **o'chiq** holda keladi — shuning uchun `no shutdown`. Uni unutsangiz, port qizil qoladi.",
        "CLI o'rniga Config oynasi ham bo'ladi: interfeys → **Port Status: On**, IP va mask."], size=16)

    # 12 — tekshiramiz
    s = d.slide("Tekshiramiz: ping")
    text(s, 0.6, 1.4, 7.0, 0.45, ["PC1 → Desktop → **Command Prompt**"], size=17)
    code(s, 0.6, 1.9, 7.3, 3.9, [
        r"C:\>ping 192.168.2.10", "",
        "Pinging 192.168.2.10 with 32 bytes of data:", "",
        "Request timed out.",
        ("Reply from 192.168.2.10: bytes=32 time<1ms TTL=127", GREEN),
        ("Reply from 192.168.2.10: bytes=32 time<1ms TTL=127", GREEN),
        ("Reply from 192.168.2.10: bytes=32 time<1ms TTL=127", GREEN), "",
        "Ping statistics for 192.168.2.10:",
        "    Packets: Sent = 4, Received = 3, Lost = 1 (25% loss),"], size=13)
    text(s, 8.2, 1.45, 4.6, 4.6, [
        "- Avval o'z gateway'iga: `ping 192.168.1.1`.",
        "- Keyin boshqa tarmoqqa: `ping 192.168.2.10`.",
        "- **Reply** — paket borib, javob qaytdi.",
        "- Birinchi qator **Request timed out** — normal: kompyuter avval qo'shnisining MAC manzilini so'raydi.",
        "- **TTL=127**: paket bitta routerdan o'tdi (128 − 1)."], size=16, space=9)

    # 13–14 — xatoni toping
    cards = [
        ("1-holat · PC1", ["IP Address ....... 192.168.1.10", "Subnet Mask ...... 255.255.255.0",
                            "Default Gateway .. (bo'sh)"],
         "ping 192.168.1.1 — Reply, ping 192.168.2.10 — Request timed out",
         ["**Gateway yo'q** — boshqa tarmoqqa yo'l yo'q. Tuzatish: Gateway 192.168.1.1."]),
        ("2-holat · PC1", ["IP Address ....... 192.168.1.10", "Subnet Mask ...... 255.255.255.0",
                            "Default Gateway .. 192.168.2.1"],
         "ping 192.168.2.10 — Request timed out",
         ["**Gateway boshqa tarmoqdan** — PC unga yeta olmaydi. Gateway — o'z tarmog'idagi port: 192.168.1.1."]),
        ("3-holat · Router", ["Router#show ip interface brief", "Interface   IP-Address   Status",
                               "Gig0/0      192.168.1.1  administratively down"],
         "PC1 hech kimga ping qila olmaydi, router yonida qizil nuqta",
         ["**Port o'chiq.** Tuzatish: `interface g0/0` → `no shutdown` (yoki Port Status: On)."]),
        ("4-holat · Router", ["G0/0: ip address 192.168.1.1 255.255.0.0",
                               "G0/1: ip address 192.168.2.1 255.255.0.0",
                               "% 192.168.0.0 overlaps with GigabitEthernet0/0"],
         "Router G0/1 ga manzil bermadi",
         ["255.255.0.0 da faqat **2 ta son** tarmoq: ikkala port bitta tarmoqqa tushdi. Mask: 255.255.255.0."]),
    ]
    for ans in (False, True):
        s = d.slide("Xatoni toping: ping o'tmayapti" + (" — javob" if ans else ""),
                    notes=None if ans else "Har holatni o'qing, chatga 'nima xato?' deb so'rang. 1 daqiqa.")
        for i, (t_, ln_, sym, a_) in enumerate(cards):
            x = 0.6 + (i % 2) * 6.2
            y = 1.45 + (i // 2) * 2.75
            card(s, x, y, 5.95, 2.6, t_, ln_, sym, a_ if ans else None)

    # 15–16 — 2-misol
    hide2 = {("PC2", "ip"), ("PC2", "gw"), ("PC4", "ip"), ("PC4", "gw")}

    def ask2(s):
        ask_box(s, 0.6, 5.05, 12.15, 1.6, [
            "**Qanday topamiz?**  PC2 va PC4 ning IP va gateway'i.",
            "**Savol:** PC1 → PC2 ga ping routerdan o'tadimi? PC1 → PC4 ga-chi?"], size=16)

    def expl2(s):
        note_box(s, 0.6, 5.05, 12.15, 1.6, [
            "- Bitta tarmoqdagilar: IP'ning **faqat oxirgi soni** farq qiladi, **gateway bir xil**.",
            "- PC1 → PC2: routerga bormaydi, faqat **SW1** orqali (bitta tarmoq).",
            "- PC1 → PC4: **router orqali** (boshqa tarmoq)."], size=16)

    ex_pair(d, "2-daraja · 2-misol: har tarmoqda ikkitadan kompyuter", "2-misol: javob", EX2, M24, hide2, ask2,
            expl2, table_kw={"row_h": 0.4})

    # 17–18 — 3-misol
    hide3 = {("G0/0", "ip"), ("G0/1", "ip"), ("G0/2", "ip"), ("PC1", "ip"), ("PC1", "gw"), ("PC2", "ip"),
             ("PC2", "gw"), ("PC3", "ip"), ("PC3", "gw")}

    def ask3(s):
        ask_box(s, 0.6, 5.05, 12.15, 1.6, [
            "**Qanday topamiz?**  Tarmoqlar sxemada yozilgan. Router — har tarmoqda **.1**, PC — **.10**.",
            "Gateway — routerning o'sha tarmoqdagi porti. Router 2911 da uchinchi port bor: **G0/2**."], size=16)

    def expl3(s):
        code(s, 0.6, 5.05, 4.6, 1.15, ["interface g0/2", " ip address 192.168.3.1 255.255.255.0",
                                       " no shutdown"], size=13)
        note_box(s, 5.45, 5.05, 7.3, 1.6, [
            "- Uchinchi tarmoq — routerning uchinchi porti.",
            "- **Savol:** PC4 ni SW3 ga ulasak? IP: 192.168.3.11, gateway: 192.168.3.1."], size=16)

    ex_pair(d, "2-daraja · 3-misol: uchta tarmoq", "3-misol: javob", EX3, M24, hide3, ask3, expl3)

    # 19 — 193 ham bo'ladimi?
    s = d.slide("192.168 o'rniga 193.168 yozsa bo'ladimi?")
    text(s, 0.6, 1.4, 12.1, 0.5, ["Packet Tracer'da — **ha**. Mask raqamni tanlamaydi, faqat solishtiradi:"],
         size=19)
    atable(s, 0.6, 1.95, 7.2, [["Router G0/0", "PC1", "Mask", "Gateway"],
                               ["192.168.1.1", "192.168.1.10", M24, "192.168.1.1"],
                               ["193.168.1.1", "193.168.1.10", M24, "193.168.1.1"],
                               ["10.5.7.1", "10.5.7.10", M24, "10.5.7.1"],
                               ["50.60.70.1", "50.60.70.10", M24, "50.60.70.1"]],
           [1.7, 1.75, 1.95, 1.7], size=15, row_h=0.45, aligns="llll")
    text(s, 0.6, 4.3, 7.2, 0.6, ["Hammasi ishlaydi: router va PC da birinchi 3 son bir xil."], size=16,
         color=GREEN)
    note_box(s, 8.1, 1.95, 4.65, 3.05, [
        "**Haqiqiy tarmoqda — faqat shulardan:**",
        ("10.x.x.x", {"font": "Consolas", "size": 16}),
        ("172.16.x.x – 172.31.x.x", {"font": "Consolas", "size": 16}),
        ("192.168.x.x", {"font": "Consolas", "size": 16}),
        "Bular **xususiy** manzillar: uy, ofis, universitet ichida. Internetda yo'q."], size=16)
    box(s, 0.6, 5.25, 12.15, 1.3, [
        "193.168.x.x — Internetdagi kimningdir manzili. Uni ichki tarmoqda ishlatsangiz, o'sha saytlarga chiqolmay "
        "qolasiz: kompyuter ularni \"qo'shnim\" deb o'ylaydi. Uyingizdagi 192.168.1.105 — xususiy manzil."],
        fill=WHITE, border=LGRAY, size=16, align="left", margin=0.25)

    # 20 — 3-daraja: mask boshqa bo'lsa (savol)
    s = d.slide("3-daraja: mask 255.255.255.0 bo'lmasa-chi?",
                notes="Javobni aytmang: chatga 'ha' yoki 'yo'q'. Keyingi 2 slayd — qoida va javob.")
    lan_one = [("G0/0", "192.168.1.1", [("PC1", "192.168.1.10")], None)]
    topo(s, lan_one, x0=0.5, x1=6.7, show_net=False)
    atable(s, 6.95, 1.55, 5.8, [["Qurilma", "IP manzil", "Mask", "Gateway"],
                                ["Router G0/0", "192.168.1.1", M29, "—"],
                                ["PC1", "192.168.1.10", M29, "192.168.1.1"]],
           [1.55, 1.45, 1.6, 1.3], size=14, row_h=0.42, hl={(1, 2), (2, 2)}, aligns="llll")
    text(s, 6.95, 2.95, 5.8, 1.2, ["IP manzillar — 1-misoldagi. Faqat mask boshqa: **255.255.255.248**."],
         size=16)
    ask_box(s, 0.6, 5.05, 12.15, 1.6, [
        "**Savol:** PC1 o'z gateway'iga (192.168.1.1) yeta oladimi?",
        "Birinchi 3 son bir xil... lekin mask'ning oxirgi soni endi 0 emas. Chatga: **ha** yoki **yo'q**."], size=17)

    # 21 — qoida: 256 − son
    s = d.slide("Qoida: 256 − mask'ning oxirgi soni = quti hajmi")
    text(s, 0.6, 1.45, 6.7, 3.2, [
        "Oxirgi son 0 dan 255 gacha — **256 ta xonadonli uy** deb tasavvur qiling.",
        "Mask aytadi: **har podyezdda nechta xonadon**.",
        "Xonadonlar 0 dan boshlab tartib bilan podyezdlarga bo'linadi.",
        "**Bitta podyezddagilar — qo'shni** (bitta tarmoq). Boshqa podyezdga — faqat router orqali."],
         size=18, space=10)
    atable(s, 7.6, 1.45, 5.15, [["Mask", "256 − son", "Quti hajmi"],
                                ["255.255.255.0", "256 − 0", "256"],
                                ["255.255.255.240", "256 − 240", "16"],
                                ["255.255.255.248", "256 − 248", "8"],
                                ["255.255.255.254", "256 − 254", "2"]],
           [2.1, 1.5, 1.4], size=15, row_h=0.45, hl={(3, 2)}, bold={(3, 2)}, aligns="lcc")
    text(s, 0.6, 4.6, 12.1, 0.45, ["Mask 248: har qutida **8 ta** son."], size=18, bold=True, color=NAVY)
    strip(s, 0.6, 5.15, 12.15, 8, [0, 1, 2], size=14)

    # 22 — javob: mask 248
    s = d.slide("Javob: yo'q — router va PC har xil qutida",
                notes="Chatdagi savol javoblari: .5 — ha (1-quti); .8 — yo'q (2-quti); "
                      ".7 — qutida, lekin broadcast, qurilmaga berilmaydi.")
    strip(s, 0.6, 1.55, 12.15, 8, [0, 1, 2], marks={1: ("R", NAVY), 10: ("PC1", PCC)}, size=14)
    text(s, 0.6, 2.45, 12.1, 0.4, ["ko'k — router (.1), to'q sariq — PC1 (.10)"], size=13, color=GRAY)
    text(s, 0.6, 2.95, 7.4, 3.0, [
        "- Router **.1** — 1-qutida (0 … 7). PC1 **.10** — 2-qutida (8 … 15).",
        "- Har xil quti → har xil tarmoq → PC1 gateway'ga yeta olmaydi. **Ping o'tmaydi.**",
        "- **Tuzatish:** PC1 ga 1-qutidan manzil bering: .2 … .6.",
        "- Qutining birinchisi (.0) — tarmoq nomi, oxirgisi (.7) — broadcast. Ular berilmaydi."],
         size=17, space=9)
    note_box(s, 8.3, 2.95, 4.45, 2.9, [
        "**Chatga:** router .1 bilan bitta tarmoqdami?",
        "**.5** ?   **.8** ?   **.7** ?"], size=17)

    # 23 — mask raqam tanlamaydi
    s = d.slide("Mask raqam tanlamaydi — faqat solishtiradi",
                notes="Vaqt bo'lsa brauzerda mask_animatsiya.html ni ulashing: 'mask 254' misollarini qadamma-qadam.")
    text(s, 0.6, 1.4, 12.1, 0.5, ["Mask **255.255.255.254**: 256 − 254 = **2** → qutilar: [0 1] [2 3] [4 5] … "
                                  "[10 11] …"], size=18)
    atable(s, 0.6, 2.0, 12.15, [
        ["Birinchi", "Ikkinchi", "Birinchi 3 son bir xilmi?", "Oxirgi son bitta qutidami?", "Natija"],
        ["192.168.1.0", "192.168.1.1", "ha", "ha: [0 1]", "bitta tarmoq ✓"],
        ["193.5.7.0", "193.5.7.1", "ha", "ha: [0 1]", "bitta tarmoq ✓"],
        ["192.168.1.1", "192.168.1.10", "ha", "yo'q: [0 1] va [10 11]", "har xil ✗"],
        ["192.168.1.0", "192.168.2.1", "yo'q", "—", "har xil ✗"]],
        [1.9, 1.9, 2.6, 3.0, 2.2], size=16, row_h=0.48, aligns="lllll",
        colors={(1, 4): GREEN, (2, 4): GREEN, (3, 4): RED, (4, 4): RED})
    box(s, 0.6, 4.75, 12.15, 1.7, [
        "**IP manzil** — \"men qayerdaman\". Raqamlarni biz yozamiz: 192 ham, 193 ham.",
        "**Mask** — \"qo'shnimni qanday aniqlayman\": qaysi sonlar bir xil bo'lsin, oxirgi son qanday qutilarga bo'linsin."],
        fill=PALE, border=None, size=18, align="left", margin=0.25, space=6)

    # 24 — mask sonlari
    s = d.slide("Mask'ning oxirgi soni — faqat shulardan biri")
    atable(s, 0.6, 1.5, 12.15, [
        ["Oxirgi son", "255", "254", "252", "248", "240", "224", "192", "128", "0"],
        ["Quti hajmi", "1", "2", "4", "8", "16", "32", "64", "128", "256"],
        ["Qurilmalarga (− 2)", "—", "—", "2", "6", "14", "30", "62", "126", "254"]],
        [2.4] + [1] * 9, size=17, row_h=0.55, aligns="lccccccccc", bold={(1, 0), (2, 0)})
    text(s, 0.6, 3.35, 12.1, 2.0, [
        "- Har qadamda quti **2 marta** kattalashadi: 2, 4, 8, 16, 32 …",
        "- Qurilmalarga: quti − 2 (tarmoq nomi va broadcast). Router ham qurilma — unga ham bitta manzil kerak.",
        "- 253, 250, 100 — mask'da **bo'lmaydi**."], size=18, space=10)
    box(s, 0.6, 5.35, 12.15, 1.15, ["254 va 252 kompyuterlar tarmog'iga yaramaydi: joy juda kam. "
                                     "252 — ikki router orasidagi kabel uchun (2 ta manzil)."],
        fill=PALE, border=None, size=17, align="left", margin=0.25)

    # 25 — prefiks
    s = d.slide("Prefiks — mask'ning qisqa yozilishi")
    code(s, 0.6, 1.45, 7.0, 0.95, ["192.168.1.10   255.255.255.240   ← uzun",
                                   "192.168.1.10/28                   ← qisqa, ma'nosi bir xil"], size=15)
    text(s, 0.6, 2.6, 7.0, 0.45, ["**Qayerdan 28?** Shu sonlardan boshidan yig'amiz:  128, 64, 32, 16, 8, 4, 2, 1"],
         size=16)
    atable(s, 0.6, 3.1, 7.0, [["Oxirgi son", "Yig'indi", "Nechta son"],
                              ["128", "128", "1"], ["192", "128 + 64", "2"], ["224", "128 + 64 + 32", "3"],
                              ["240", "128 + 64 + 32 + 16", "4"], ["248", "… + 8", "5"], ["255", "hammasi", "8"]],
           [1.6, 3.4, 1.6], size=15, row_h=0.42, hl={(4, 0), (4, 1), (4, 2)}, aligns="lll")
    box(s, 7.9, 1.45, 4.85, 2.05, ["**255.255.255.240**", "8 + 8 + 8 + 4 = **/28**",
                                   ("har bir 255 — 8", {"size": 15, "color": GRAY, "bold": False})],
        fill=LIGHT, border=BLUE, size=24, color=NAVY, space=4)
    atable(s, 7.9, 3.75, 4.85, [["Mask", "Prefiks", "Quti"],
                                ["255.255.255.0", "/24", "256"], ["255.255.255.224", "/27", "32"],
                                ["255.255.255.240", "/28", "16"], ["255.255.255.248", "/29", "8"],
                                ["255.255.255.252", "/30", "4"]],
           [2.3, 1.2, 1.1], size=14, row_h=0.4, aligns="lcc")
    text(s, 0.6, 6.15, 7.0, 0.5, ["Packet Tracer'da mask uzun yoziladi, topshiriqda — /28."], size=14, color=GRAY)

    # 26 — so'rovnoma 2
    poll(d, "So'rovnoma 2", "255.255.255.248 qaysi prefiksga teng?", ["A) /27", "B) /28", "C) /29", "D) /30"],
         HINT, notes="Javob: C. 128+64+32+16+8 = 248 — 5 ta son → 24 + 5 = /29.")

    # 27–28 — 5-misol (/28)
    hide5 = {("G0/1", "ip"), ("PC1", "gw"), ("PC2", "ip"), ("PC2", "gw")}

    def ask5(s):
        ask_box(s, 0.6, 5.05, 12.15, 1.6, [
            "**Qanday topamiz?**  256 − 240 = **?** → 1-quti: 0 … ?, 2-quti: ? … ?",
            "Chap tarmoq — 1-quti, o'ng tarmoq — 2-quti. Router — qutining **birinchi bo'sh** manzili.",
            "PC2 — 2-qutidan istalgan bo'sh manzil (masalan .20)."], size=16)

    def expl5(s):
        strip(s, 0.6, 5.0, 7.2, 16, [0, 1], marks={1: ("R", NAVY), 10: ("PC1", PCC), 17: ("R", NAVY),
                                                   20: ("PC2", PCC)}, h=0.85, size=15)
        note_box(s, 8.05, 4.95, 4.7, 1.75, [
            "Hammasida **192.168.1** — lekin tarmoq **ikkita**: ularni 4-son ajratadi.",
            "Router G0/1 = 2-qutining birinchisi: **.17** (.16 — nomi)."], size=15)

    ex_pair(d, "3-daraja · 5-misol: bitta 192.168.1 da ikki tarmoq (/28)", "5-misol: javob", EX5, M28, hide5,
            ask5, expl5, mask_hl=True, net_a=False,
            notes_a="Chatga: quti hajmi (16), G0/1 (.17), PC2 IP va gateway.")

    # 29 — eng ko'pi bilan nechta kompyuter
    s = d.slide("/28 tarmoqqa eng ko'pi bilan nechta kompyuter sig'adi?",
                notes="Javoblar: .15 — 1-tarmoqning broadcast'i, qurilmaga berilmaydi. "
                      ".32 — 3-quti (32 … 47), boshqa tarmoq: router u yerga yo'l bilmaydi.")
    text(s, 0.6, 1.4, 12.1, 0.5, ["16 (quti) − 2 (nomi va broadcast) − 1 (router) = **13 ta kompyuter**. "
                                  "Ikki tarmoqda — 26 ta."], size=19)
    for k, (base, gw, nm) in enumerate([(0, ".1", "1-tarmoq · SW1"), (16, ".17", "2-tarmoq · SW2")]):
        x = 0.6 + k * 6.2
        f = k * 13
        atable(s, x, 2.05, 5.95, [[nm, "IP (oxirgi son)", "Gateway"],
                                  ["tarmoq nomi", f".{base}", "—"],
                                  ["Router", f".{base + 1}", "—"],
                                  [f"PC{f + 1}", f".{base + 2}", gw],
                                  ["…", "…", "…"],
                                  [f"PC{f + 13}", f".{base + 14}", gw],
                                  ["broadcast", f".{base + 15}", "—"]],
               [2.2, 2.0, 1.75], size=15, row_h=0.42, aligns="lll",
               colors={(1, 0): GRAY, (1, 1): GRAY, (6, 0): GRAY, (6, 1): GRAY})
    note_box(s, 0.6, 5.2, 12.15, 1.35, [
        "**Chatga:** 14-kompyuterni 1-tarmoqqa **.15** bilan qo'shsak? 2-tarmoqqa **.32** bilan-chi?"], size=17)

    # 30–31 — 6-misol (/27, o'zingiz)
    hide6 = {(p, "ip") for p, *_ in EX6} | {(nm, k_) for _, _, pcs, _ in EX6 for nm, _ in pcs
                                            for k_ in ("ip", "gw")}

    def ask6(s):
        ask_box(s, 0.6, 5.05, 12.15, 1.6, [
            "**5 daqiqa, chatga.**  256 − 224 = ? → qutilar: [0 … ?] [? … ?] [? … ?]",
            "Router — qutining **birinchi** bo'sh manzili. PC — qutining **oxirgi** bo'sh manzili.",
            "Gateway — o'z qutisidagi router."], size=16)

    def expl6(s):
        strip(s, 0.6, 5.0, 12.15, 32, [0, 1, 2, 3],
              marks={1: ("R", NAVY), 30: ("PC1", PCC), 33: ("R", NAVY), 62: ("PC2", PCC), 65: ("R", NAVY),
                     94: ("PC3", PCC)}, h=0.85, size=15, free=(3,), caps={3: "4-quti — zaxira"})
        text(s, 0.6, 6.2, 12.1, 0.4, ["Qutining birinchisi (.0, .32, .64) — nomi, oxirgisi (.31, .63, .95) — "
                                      "broadcast."], size=14, color=GRAY)

    topo3 = {"x0": 0.5, "x1": 6.7}
    ex_pair(d, "4-daraja · 6-misol: jadvalni o'zingiz to'ldiring (/27)", "6-misol: javob", EX6, M27, hide6, ask6,
            expl6, topo_kw=topo3, mask_hl=True, net_a=False,
            notes_a="Kuting, chatdagi javoblarni o'qing. Birinchi to'g'ri javob egasini ismi bilan ayting.")

    # 32 — 5-daraja: mask tanlash
    s = d.slide("5-daraja: mask'ni o'zingiz tanlaysiz")
    box(s, 0.6, 1.45, 12.15, 0.8, ["Kerak = **kompyuterlar + 1 (router) + 2 (nomi va broadcast)**  →  "
                                   "jadvaldan **eng kichik** mos quti"], fill=LIGHT, border=BLUE, size=20,
        color=NAVY, align="left", margin=0.25)
    rows = [["Xona", "Kompyuter", "Kerak", "Quti", "Mask", "Prefiks"]]
    for nm, k in [("Kompyuter sinfi", 25), ("Kafedra", 10), ("Dekanat", 5), ("Rektor qabulxonasi", 6)]:
        need, g = quti(k)
        p = 32 - (g.bit_length() - 1)
        rows.append([nm, str(k), f"{k} + 3 = {need}", str(g), str(ipa.ip_network(f"0.0.0.0/{p}").netmask),
                     f"/{p}"])
    atable(s, 0.6, 2.5, 12.15, rows, [2.8, 1.5, 2.0, 1.2, 2.6, 1.4], size=17, row_h=0.5, aligns="lcccll",
           hl={(4, 2), (4, 3)})
    note_box(s, 0.6, 5.2, 12.15, 1.35, [
        "**Tuzoq:** 6 ta kompyuter — 8 lik quti yetmaydi: 6 + 3 = 9. Keyingi quti — **16**.",
        "Kattaroq olsa ham ishlaydi, lekin manzillar isrof bo'ladi."], size=17)

    # 33 — so'rovnoma 3
    poll(d, "So'rovnoma 3", "Kafedrada 14 ta kompyuter. Router bilan bitta tarmoq. Qaysi mask yetadi va eng tejamkor?",
         ["A) 255.255.255.240 (/28)", "B) 255.255.255.224 (/27)", "C) 255.255.255.192 (/26)",
          "D) 255.255.255.248 (/29)"], HINT,
         notes="Javob: B. 14 + 3 = 17 > 16, shuning uchun /28 yetmaydi. /27 — 32, yetadi. /26 — isrof.")

    # 34–35 — 7-misol VLSM
    def vlsm_rows(answer):
        rows = [["Xona", "Kompyuter", "Kerak", "Quti", "Mask", "Tarmoq nomi", "Router (gateway)", "Broadcast"]]
        for nom, k, need, g, p, m, n, r, bc in V7:
            vals = [str(need), str(g), f"{m}  (/{p})", str(n), str(r), str(bc)]
            rows.append([nom, str(k)] + (vals if answer else ["?"] * 6))
        return rows

    for ans in (False, True):
        s = d.slide("6-daraja · 7-misol: fakultet binosi" if not ans else "7-misol: javob",
                    notes=None if ans else "Avval chatga faqat 'Quti' ustunini so'rang, keyin tarmoq manzillarini.")
        text(s, 0.6, 1.4, 12.1, 0.5, ["Fakultetga **192.168.20.0/24** berildi. Router 2911: G0/0, G0/1, G0/2."],
             size=18)
        hl = {(r, c) for r in range(1, 4) for c in range(2, 8)}
        atable(s, 0.6, 2.0, 12.15, vlsm_rows(ans), [2.0, 1.2, 1.0, 0.8, 2.5, 1.8, 1.9, 1.75], size=14,
               row_h=0.5, hl=hl, bold=hl if ans else set(), aligns="lcccllll")
        if not ans:
            ask_box(s, 0.6, 4.25, 12.15, 2.3, [
                "**Uch qoida:**",
                "1) **Kattasidan** boshlang: avval kompyuter sinfi.",
                "2) Kerak = kompyuterlar + 3 → eng kichik mos quti.",
                "3) **Ketma-ket** bering: keyingi xona oldingisi tugagan joydan boshlanadi."], size=17)
        else:
            vbar(s, 0.6, 4.3, 12.15, [("Sinf .0 – .63", 64, False), ("Kafedra .64 – .95", 32, False),
                                      ("Dek. .96", 16, False), ("bo'sh: .112 – .255 (kelajak uchun)", 144, True)])
            note_box(s, 0.6, 5.35, 12.15, 1.2, [
                "Router: G0/0 — **.1**, G0/1 — **.65**, G0/2 — **.97**. Har xonadagi kompyuterlarning gateway'i — "
                "o'sha port.", "Hammasiga 64 tadan bersak, 4 xona sig'ardi; VLSM bilan yarmi bo'sh qoldi."],
                size=16)

    # 36 — VLSM xatosi
    s = d.slide("Xatoni toping: kichigidan boshlagan talaba")
    atable(s, 0.6, 1.5, 7.0, [["Xona", "Talaba bergan tarmoq", "Router porti"],
                              ["Dekanat (10)", "192.168.20.0/28", "G0/2  192.168.20.1"],
                              ["Kafedra (25)", "192.168.20.16/27", "G0/1  192.168.20.17"]],
           [1.8, 2.6, 2.6], size=15, row_h=0.48, aligns="lll", colors={(2, 1): RED})
    code(s, 0.6, 3.15, 7.0, 0.95, ["Router(config-if)#ip address 192.168.20.17 255.255.255.224",
                                   ("% 192.168.20.0 overlaps with GigabitEthernet0/2", RED)], size=13)
    text(s, 7.9, 1.5, 4.85, 3.0, [
        "- /27 — quti **32**: qutilar faqat **0, 32, 64, 96 …** dan boshlanadi.",
        "- .17 qaysi qutida? **[0 … 31]** — dekanat ham shu yerda. Ustma-ust!",
        "- Router ikki portiga bitta tarmoqni bermaydi."], size=17, space=9)
    strip(s, 0.6, 4.55, 7.0, 32, [0, 1], marks={1: ("Dek.", NAVY), 17: ("Kaf.", RED)}, h=0.85, size=14)
    box(s, 7.9, 4.55, 4.85, 1.9, ["**Tuzatish:** kattasidan boshlang (7-misol).",
                                  "Kafedra .64/27, dekanat .96/28 — hammasi o'z qutisida."],
        fill="E8F5E9", border=None, size=16, align="left", anchor="top", margin=0.22, space=4)

    # 37 — uy vazifasi
    s = d.slide("Uy vazifasi: uchta qism — uchta daraja")
    atable(s, 0.6, 1.5, 12.15, [
        ["Qism", "Nima qilasiz", "Manzillar (N — jurnaldagi raqamingiz)", "Ball"],
        ["1-qism · 1–2-daraja", "Packet Tracer: router, 2 switch, 4 PC, ping", "10.N.1.0/24 va 10.N.2.0/24", "30"],
        ["2-qism · 3–4-daraja", "Jadval + Packet Tracer: ikki tarmoq, mask variantdan", "192.168.N.0, mask — N ning "
                                                                                          "oxirgi raqamidan", "40"],
        ["3-qism · 5–6-daraja", "Faqat jadval: uch xona (VLSM)", "172.16.N.0/24, kompyuterlar — variantdan", "30"]],
        [2.3, 4.4, 4.4, 0.9], size=15, row_h=0.62, aligns="lllc")
    text(s, 0.6, 4.25, 12.1, 1.3, [
        "- Topshiriladi: `Familiya_2-amaliy_1.pkt` va `_2.pkt`, uchta jadval (rasm yoki Excel), 2 ta ping skrinshoti.",
        "- Variant jadvallari va batafsil — LMS'dagi topshiriqda."], size=17, space=8)
    box(s, 0.6, 5.55, 12.15, 0.95, ["**Muddat:** dushanba, 21-dekabr, 23:59"], fill=PALE, border=None, size=19,
        align="left", margin=0.25)

    # 38 — test savoli
    poll(d, "Test savoli", "/27 tarmoqda (mask 255.255.255.224) nechta qurilmaga IP berish mumkin (router ham)?",
         ["A) 32", "B) 30", "C) 29", "D) 16"], HINT, notes="Javob: B. 32 − 2 = 30 (router + 29 kompyuter).")

    # 39 — xulosa
    s = d.slide("Bugun nimani o'rgandik")
    text(s, 0.8, 1.5, 11.9, 3.4, [
        "# **Router porti = alohida tarmoq.** Switch — bitta tarmoq ichida, IP kerak emas.",
        "# **Mask** — trafaret: qaysi sonlar bir xil bo'lsin. Oxirgi son: **256 − son = quti hajmi**.",
        "# **Gateway** — routerning kompyuter bilan bitta tarmoqdagi (bitta qutidagi) porti.",
        "# Mask tanlash: kompyuterlar + 3 → eng kichik quti. VLSM — kattasidan boshlab."], size=21, space=14)
    box(s, 0.8, 5.0, 11.9, 1.5, ["Kompyuteringizdagi `ipconfig` ni yana bir marta oching: endi uchala qatorni "
                                 "o'qiy olasiz.", "Keyingi dars: VLAN — bitta switch'da bir nechta tarmoq."],
        fill=PALE, border=None, size=18, align="left", margin=0.25, space=6)
    return d


def kalit_html():
    """Topshiriq kaliti: 2-qism (oxirgi son bo'yicha) va 3-qism (VLSM)."""
    out = ["<table class=\"key\"><tr><th>Oxirgi raqam</th><th>Mask · quti</th><th>1-tarmoq: nomi · R · PC-1 · PC-2 · "
           "bc</th><th>2-tarmoq: nomi · R · PC-1 · PC-2 · bc</th></tr>"]
    for dgt in range(10):
        p = V2[dgt]
        g, m, rows = key2(p)
        cells = ["<td>" + " · ".join("." + v for v in r) + "</td>" for r in rows]
        out.append(f"<tr><td class=\"c\">{dgt}</td><td>{m} (/{p}) · {g}</td>{''.join(cells)}</tr>")
    out.append("</table>")
    out.append("<table class=\"key\"><tr><th>Oxirgi raqam</th><th>A</th><th>B</th><th>C</th></tr>")
    for dgt in range(10):
        r = key3(V3[dgt])
        cells = []
        for nom, k, need, g, p, m, n, rr, bc in r:
            cells.append(f"<td>{k} → {g} · .{str(n).split('.')[-1]}/{p} · R .{str(rr).split('.')[-1]} · "
                         f"bc .{str(bc).split('.')[-1]}</td>")
        out.append(f"<tr><td class=\"c\">{dgt}</td>{''.join(cells)}</tr>")
    out.append("</table>")
    return "\n".join(out)


if __name__ == "__main__":
    if "--kalit" in sys.argv:
        print(kalit_html())
        sys.exit(0)
    d = build()
    p = d.save(OUT / "slaydlar.pptx")
    if "--no-pdf" not in sys.argv:
        export_pdf(p, p.with_suffix(".pdf"))
    print("ok", p, d.n, "slayd")
