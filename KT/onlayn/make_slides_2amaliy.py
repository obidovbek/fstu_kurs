# -*- coding: utf-8 -*-
"""KT 2-amaliy slaydlari (kurs 22, o'zbekcha): IP manzillash, subnetting, VLSM, router bilan 2 LAN.

Ishga tushirish:  python KT/onlayn/make_slides_2amaliy.py
Natija: KT/onlayn/2-amaliy/slaydlar.pptx + .pdf
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from pptx_kit import (BLUE, DARK, GRAY, GREEN, LGRAY, LIGHT, NAVY, ORANGE, PALE, RED, WHITE,
                      YELLOW, Deck, box, code, dev, export_pdf, line, pc, poll, table, text)

ROOT = Path(__file__).resolve().parents[2]
HINT = "Javobni BBB so'rovnomasida belgilang."


def router(s, cx, cy, label, w=1.7, h=0.7, size=14):
    return box(s, cx - w / 2, cy - h / 2, w, h, [label], fill=NAVY, border=NAVY, size=size,
               bold=True, color=WHITE, shape="oval")


def lan(s, sx, sy, pcs, sw_label="Switch", sw_w=1.6, pc_y=None, pw=1.05):
    """Switch (sx, sy) va pastdagi kompyuterlar: pcs = [(cx, nom, ip), ...]"""
    dev(s, sx, sy, sw_label, w=sw_w, h=0.5, size=13)
    pc_y = pc_y or sy + 1.35
    n = len(pcs)
    for i, (cx, name, ip) in enumerate(pcs):
        ax = sx - sw_w / 2 + (i + 0.5) * sw_w / n
        line(s, ax, sy + 0.25, cx, pc_y - 0.25, color=DARK, width=1.5)
        pc(s, cx, pc_y, name, ip, w=pw, h=0.5, size=13, sub_size=12)


def build():
    d = Deck("Kompyuter tarmoqlari · 2-amaliy mashg'ulot")

    # 1 — sarlavha
    s = d.slide()
    text(s, 0.9, 1.55, 8, 0.5, ["Kompyuter tarmoqlari"], size=20, color=BLUE)
    text(s, 0.9, 2.05, 8.5, 0.9, ["2-amaliy mashg'ulot"], size=40, bold=True, color=NAVY)
    text(s, 0.9, 3.0, 8.0, 1.3, ["IP manzillash va subnetting:", "tarmoqni bo'lish va router bilan ulash"],
         size=28, space=0)
    line(s, 0.95, 4.5, 7.5, 4.5, color=BLUE, width=2)
    text(s, 0.9, 4.65, 8, 0.5, ["Onlayn dars · 12-dekabr 2026"], size=18, color=GRAY)
    router(s, 10.7, 2.2, "Router", w=1.5, h=0.6, size=13)
    for cx, lbl in [(9.6, ".0/26"), (11.8, ".64/26")]:
        line(s, 10.7 + (cx - 10.7) * 0.35, 2.45, cx, 3.35, color=DARK, width=1.5)
        dev(s, cx, 3.6, "Switch", w=1.4, h=0.45, size=12)
        text(s, cx - 1.0, 3.9, 2.0, 0.4, [lbl], size=14, color=GRAY, align="center")

    # 2 — reja
    s = d.slide("Bugun nima qilamiz")
    text(s, 0.8, 1.55, 11.8, 3.9, [
        "# IP manzil qanday tuzilgan: **ikkilik sanoq**, **maska** va **prefiks**.",
        "# Tarmoqni **qismlarga bo'lamiz**: teng qismlarga va har xil o'lchamda (VLSM).",
        "# Packet Tracer'da ikki tarmoqni **router** bilan ulaymiz, **gateway** nima ekanini ko'ramiz.",
        "# Oxirida har kim **o'z variantini** hisoblaydi."], size=24, space=14)
    text(s, 0.8, 5.55, 11.8, 1.1, ["Daftar va ruchka kerak bo'ladi, kalkulyator shart emas.",
                                   "Dars yozib olinmoqda, keyin LMS'da ko'rish mumkin."],
         size=18, color=GRAY, space=4)

    # 3 — so'rovnoma 0
    poll(d, "So'rovnoma", "Kechagi tarmoq — 192.168.1.0/24. Switch'ga 192.168.2.5 manzilli kompyuter ulandi. Ping ishlaydimi?",
         ["A) Ha, switch hammasini ulaydi", "B) Yo'q, u boshqa tarmoqda", "C) Faqat kross kabel bilan",
          "D) Faqat Simulation rejimida"], HINT,
         notes="Javob: B. Boshqa tarmoqni ulaydigan qurilma — router, darsning oxirida quramiz.")

    # 4 — IPv4 va ikkilik
    s = d.slide("IPv4 manzil — 32 bit")
    text(s, 0.8, 1.4, 11.9, 0.5, ["To'rtta son, har biri **8 bit** — shuning uchun 0 dan 255 gacha. Jami 4 × 8 = **32 bit**."],
         size=20)
    octs = [("192", "11000000"), ("168", "10101000"), ("10", "00001010"), ("25", "00011001")]
    for i, (dec, b) in enumerate(octs):
        x = 0.9 + i * 2.95
        box(s, x, 2.05, 2.4, 0.62, [dec], fill=LIGHT, border=BLUE, size=26, bold=True, color=NAVY, font="Consolas")
        text(s, x, 2.72, 2.4, 0.45, [b], size=19, font="Consolas", align="center", color=DARK)
        if i < 3:
            text(s, x + 2.42, 2.05, 0.5, 0.62, ["."], size=30, bold=True, align="center", anchor="middle")
    rows = [["Katak", "128", "64", "32", "16", "8", "4", "2", "1"],
            ["168", "1", "0", "1", "0", "1", "0", "0", "0"]]
    table(s, 0.9, 3.55, 8.4, rows, [1.6] + [1] * 8, size=18, row_h=0.5, aligns="lcccccccc", bold_first_col=True)
    text(s, 9.5, 3.55, 3.4, 1.0, ["168 = 128 + 32 + 8", "Birlar turgan kataklarni qo'shamiz."],
         size=17, space=4)
    box(s, 0.9, 5.2, 11.9, 1.15, ["**Chatga yozing:**   11100000 = ?     ·     200 ni ikkilikda yozing"],
        fill=PALE, border=None, size=20, align="left", margin=0.25)

    # 5 — maska va prefiks
    s = d.slide("Maska va prefiks")
    text(s, 0.8, 1.4, 11.9, 0.9, ["Maska manzilning qaysi qismi **tarmoq**, qaysi qismi **kompyuter** ekanini ko'rsatadi.",
                                  "Maskadagi **birlar soni** — prefiks."], size=20, space=4)
    code(s, 0.8, 2.35, 11.9, 1.0, [
        "255.255.255.0    =  11111111.11111111.11111111.00000000  =  /24",
        "255.255.255.192  =  11111111.11111111.11111111.11000000  =  /26"], size=19)
    text(s, 0.8, 3.55, 11.9, 0.45, ["Maskaning oxirgi soni faqat shulardan biri bo'ladi:"], size=18)
    table(s, 0.8, 4.05, 11.9, [["Oxirgi son", "0", "128", "192", "224", "240", "248", "252"],
                               ["Prefiks", "/24", "/25", "/26", "/27", "/28", "/29", "/30"]],
          [2.0] + [1] * 7, size=18, row_h=0.5, aligns="lccccccc", bold_first_col=True)
    box(s, 0.8, 5.35, 11.9, 1.05, ["**192.168.10.25/26** — manzil va prefiks birga yoziladi.",
                                   "Packet Tracer'da prefiks emas, maska yoziladi: 255.255.255.192."],
        fill=PALE, border=None, size=18, align="left", margin=0.25, space=4)

    # 6 — klasslar
    s = d.slide("Manzil klasslari va xususiy manzillar")
    table(s, 0.6, 1.5, 7.3, [["Klass", "Birinchi son", "Odatiy maska", "Ishlatilishi"],
                             ["A", "1 – 126", "255.0.0.0  (/8)", "juda katta tarmoqlar"],
                             ["B", "128 – 191", "255.255.0.0  (/16)", "o'rta tarmoqlar"],
                             ["C", "192 – 223", "255.255.255.0  (/24)", "kichik tarmoqlar"],
                             ["D", "224 – 239", "—", "multicast (guruhga)"],
                             ["E", "240 – 255", "—", "tajriba uchun"]],
          [0.9, 1.6, 2.5, 2.4], size=16, row_h=0.55, aligns="lcll")
    box(s, 8.2, 1.5, 4.55, 3.3, ["**Xususiy manzillar**", "uy va ofis ichida, Internetda yo'q:", "",
                                 ("10.0.0.0 – 10.255.255.255", {"font": "Consolas", "size": 15}),
                                 ("172.16.0.0 – 172.31.255.255", {"font": "Consolas", "size": 15}),
                                 ("192.168.0.0 – 192.168.255.255", {"font": "Consolas", "size": 15}), "",
                                 "**127.0.0.1** — kompyuterning o'zi"],
        fill=PALE, border=None, size=16, align="left", anchor="top", margin=0.22, space=2)
    box(s, 0.6, 5.2, 12.15, 1.2, ["Hozir klass emas, **prefiks** ishlatiladi (CIDR): /26, /27 ... Shuning uchun bugun 192.168.10.0 ni ham bo'lamiz.",
                                  "Klasslar va xususiy manzillar yakuniy testda so'raladi."],
        fill=WHITE, border=LGRAY, size=17, align="left", margin=0.25, space=4)

    # 7 — so'rovnoma 1
    poll(d, "So'rovnoma 1", "255.255.255.192 maskasi qaysi prefiksga teng?",
         ["A) /24", "B) /25", "C) /26", "D) /27"], HINT, notes="Javob: C (/26) — 24 + 2 ta bir (128 + 64 = 192).")

    # 8 — uch xil manzil
    s = d.slide("Har tarmoqda uch xil manzil")
    text(s, 0.8, 1.4, 11.9, 0.45, ["Misol: **192.168.10.0/24**"], size=20)
    box(s, 0.8, 2.0, 2.6, 1.15, ["192.168.10.0", ("tarmoq manzili", {"size": 15, "color": GRAY, "bold": False})],
        fill=LIGHT, border=BLUE, size=18, bold=True, color=NAVY)
    box(s, 3.4, 2.0, 6.7, 1.15, ["192.168.10.1  …  192.168.10.254",
                                 ("kompyuterlar va router uchun — 254 ta", {"size": 15, "color": GRAY, "bold": False})],
        fill=WHITE, border=BLUE, size=18, bold=True, color=NAVY)
    box(s, 10.1, 2.0, 2.6, 1.15, ["192.168.10.255", ("broadcast (hammaga)", {"size": 15, "color": GRAY, "bold": False})],
        fill=LIGHT, border=BLUE, size=18, bold=True, color=NAVY)
    text(s, 0.8, 3.55, 7.0, 2.6, [
        "Hostlar soni = **2ⁿ − 2**",
        ("n — kompyuter qismidagi bitlar: n = 32 − prefiks", {"size": 17, "color": GRAY}),
        "/24:  n = 8  →  2⁸ − 2 = **254**",
        "/26:  n = 6  →  2⁶ − 2 = **62**",
        "/30:  n = 2  →  2² − 2 = **2**"], size=21, space=10)
    box(s, 8.1, 3.6, 4.6, 2.4, ["**Nega − 2?**", "",
                                "Birinchi manzil — tarmoqning nomi, oxirgisi — hammaga xabar.",
                                "Ularni kompyuterga berib bo'lmaydi."],
        fill=PALE, border=None, size=17, align="left", anchor="top", margin=0.22, space=2)

    # 9 — jadval (shpargalka)
    s = d.slide("Asosiy jadval — daftarga yozib oling")
    table(s, 0.6, 1.45, 7.9, [["Prefiks", "Maska", "Blok", "Hostlar"],
                              ["/24", "255.255.255.0", "256", "254"],
                              ["/25", "255.255.255.128", "128", "126"],
                              ["/26", "255.255.255.192", "64", "62"],
                              ["/27", "255.255.255.224", "32", "30"],
                              ["/28", "255.255.255.240", "16", "14"],
                              ["/29", "255.255.255.248", "8", "6"],
                              ["/30", "255.255.255.252", "4", "2"]],
          [1.2, 3.0, 1.4, 1.5], size=19, row_h=0.6, aligns="lccc", bold_first_col=True)
    text(s, 8.9, 1.55, 3.9, 4.8, [
        "- **Blok** — bitta qism tarmoqdagi hamma manzillar.",
        "- Blok = 256 − maskaning oxirgi soni.",
        "- Hostlar = blok − 2.",
        "- Qismlar blok qadami bilan boshlanadi: /26 → 0, 64, 128, 192."], size=18, space=12)

    # 10 — 4 ga bo'lish
    s = d.slide("Misol: 192.168.10.0/24 ni 4 ta teng qismga bo'lamiz")
    text(s, 0.8, 1.4, 11.9, 0.5, ["256 : 4 = **64** ta manzil  →  jadvalda 64 — **/26**, maska **255.255.255.192**"], size=20)
    table(s, 0.8, 2.05, 11.9, [["Qism", "Tarmoq manzili", "Kompyuterlar uchun", "Broadcast"],
                               ["1", "192.168.10.0/26", ".1 – .62", "192.168.10.63"],
                               ["2", "192.168.10.64/26", ".65 – .126", "192.168.10.127"],
                               ["3", "192.168.10.128/26", ".129 – .190", "192.168.10.191"],
                               ["4", "192.168.10.192/26", ".193 – .254", "192.168.10.255"]],
          [0.9, 3.5, 3.2, 3.0], size=19, row_h=0.55, aligns="cccc")
    box(s, 0.8, 5.1, 7.6, 1.3, ["**Savol:** 192.168.10.100 qaysi qismda?",
                                "Bloklar 0, 64, 128, 192 dan boshlanadi. 100 qaysi ikkitasi orasida?"],
        fill=PALE, border=None, size=18, align="left", margin=0.25, space=4)
    text(s, 8.7, 5.15, 4.0, 1.3, ["64 ≤ 100 < 128 → 2-qism", "tarmoq .64, broadcast .127"],
         size=16, color=GRAY, space=2)

    # 11 — VLSM
    s = d.slide("VLSM: har bo'limga keragicha")
    text(s, 0.6, 1.4, 6.6, 0.9, ["Firma: **192.168.20.0/24**.",
                                 "A bo'limda 50, B da 25, C da 10 ta kompyuter."], size=19, space=2)
    text(s, 7.4, 1.4, 5.4, 1.4, ["# Kattasidan boshlang.",
                                 "# Jadvaldan blok tanlang: kompyuterlar + 1 (router) sig'sin.",
                                 "# Manzillarni ketma-ket bering."], size=17, space=4)
    table(s, 0.6, 2.95, 12.15, [["Bo'lim", "Kerak", "Blok", "Tarmoq manzili", "Kompyuterlar uchun", "Broadcast"],
                                ["A", "50 + 1", "64  (/26)", "192.168.20.0/26", ".1 – .62", ".63"],
                                ["B", "25 + 1", "32  (/27)", "192.168.20.64/27", ".65 – .94", ".95"],
                                ["C", "10 + 1", "16  (/28)", "192.168.20.96/28", ".97 – .110", ".111"]],
          [1.0, 1.2, 1.6, 3.0, 2.6, 1.5], size=17, row_h=0.5, aligns="cccccc")
    # manzillar chizig'i 0..255
    X0, WW, Y = 0.6, 12.15, 5.35
    u = WW / 256
    segs = [("A  .0–.63", 64, LIGHT), ("B  .64–.95", 32, LIGHT), ("C .96", 16, LIGHT),
            ("bo'sh: .112 – .255 (kelajak uchun)", 144, WHITE)]
    x = X0
    for lbl, n, f in segs:
        box(s, x, Y, n * u, 0.6, [lbl], fill=f, border=BLUE, size=14, color=NAVY, bold=(f == LIGHT))
        x += n * u
    text(s, X0, Y + 0.65, 1.0, 0.35, [".0"], size=12, color=GRAY)
    text(s, X0 + WW - 1.0, Y + 0.65, 1.0, 0.35, [".255"], size=12, color=GRAY, align="right")

    # 12 — so'rovnoma 2
    poll(d, "So'rovnoma 2", "Bo'limda 25 ta kompyuter bor (router bilan 26 ta manzil). Eng tejamkor prefiks qaysi?",
         ["A) /24", "B) /26", "C) /27", "D) /28"], HINT,
         notes="Javob: C. /27 — 30 ta host, 26 sig'adi. /28 — 14 ta, yetmaydi. /26 — 62 ta, isrof.")

    # 13 — router
    s = d.slide("Router — tarmoqlar orasidagi darvoza")
    router(s, 6.65, 1.9, "Router", w=1.8, h=0.7)
    for sx, lbl, port, ip in [(3.0, "192.168.10.0/26", "G0/0", ".1"), (10.3, "192.168.10.64/26", "G0/1", ".65")]:
        line(s, 6.65 + (-0.9 if sx < 6 else 0.9), 1.9, sx + (0.8 if sx < 6 else -0.8), 2.75, color=DARK, width=2)
        text(s, (6.65 + sx) / 2 - 1.0, 1.85, 2.0, 0.4, [f"{port}  {ip}"], size=14, bold=True, color=BLUE,
             align="center")
        lan(s, sx, 3.0, [(sx - 0.75, "PC", None), (sx + 0.75, "PC", None)], sw_w=1.6, pc_y=4.1, pw=0.9)
        text(s, sx - 1.5, 4.45, 3.0, 0.4, [lbl], size=15, color=GRAY, align="center")
    text(s, 0.8, 4.95, 11.9, 1.8, [
        "- Kompyuter avval tekshiradi: qabul qiluvchi **o'z tarmog'imdami?**",
        "- **Ha** — switch orqali to'g'ridan-to'g'ri. **Yo'q** — paketni routerga beradi.",
        "- Routerning shu tarmoqdagi manzili kompyuterda **Default Gateway** deb yoziladi (odatda birinchi host: .1)."],
         size=18, space=6)

    # 14 — namoyish topologiyasi
    s = d.slide("Namoyish: quradigan tarmog'imiz")
    router(s, 3.6, 1.85, "Router0 (2911)", w=2.3, h=0.65, size=13)
    for sx, port, ip, pcs, lbl in [
            (1.85, "Gig0/0", ".1", [(1.15, "PC0", ".2"), (2.55, "PC1", ".3")], "192.168.10.0/26"),
            (5.35, "Gig0/1", ".65", [(4.65, "PC2", ".66"), (6.05, "PC3", ".67")], "192.168.10.64/26")]:
        line(s, 3.6 + (-0.6 if sx < 3.6 else 0.6), 2.15, sx, 2.95, color=DARK, width=1.75)
        text(s, 0.75 if sx < 3.6 else 4.95, 2.25, 1.5, 0.4, [f"{port}  {ip}"], size=13,
             bold=True, color=BLUE, align="right" if sx < 3.6 else "left")
        dev(s, sx, 3.2, "Switch", w=1.4, h=0.45, size=12)
        for cx, nm, ip_ in pcs:
            line(s, sx + (cx - sx) * 0.3, 3.42, cx, 4.15, color=DARK, width=1.5)
            pc(s, cx, 4.4, nm, ip_, w=1.0, h=0.5, size=13, sub_size=13)
        text(s, sx - 1.5, 5.05, 3.0, 0.4, [lbl], size=14, bold=True, color=GRAY, align="center")
    table(s, 7.3, 1.5, 5.5, [["Qurilma", "IP manzil", "Gateway"],
                             ["Router0 Gig0/0", "192.168.10.1", "—"],
                             ["Router0 Gig0/1", "192.168.10.65", "—"],
                             ["PC0", "192.168.10.2", "192.168.10.1"],
                             ["PC1", "192.168.10.3", "192.168.10.1"],
                             ["PC2", "192.168.10.66", "192.168.10.65"],
                             ["PC3", "192.168.10.67", "192.168.10.65"]],
          [2.0, 1.8, 1.8], size=14, row_h=0.46, aligns="lll")
    box(s, 7.3, 4.95, 5.5, 0.7, ["Maska hammasida: **255.255.255.192** (/26)"], fill=PALE, border=None, size=16,
        align="left", margin=0.2)
    text(s, 0.6, 5.8, 12.2, 0.8, ["Router har tarmoqda **birinchi** host manzilini oladi, kompyuterlar — keyingilarini."],
         size=17, color=DARK)

    # 15 — 1-qadam
    s = d.slide("1-qadam: qurilmalar va kabellar", notes="Talabalar parallel bajaradi. Har qadamdan keyin chatga '+'.")
    text(s, 0.8, 1.5, 11.9, 4.6, [
        "# **Network Devices → Routers → 2911**, ish maydonining o'rtasiga.",
        "# **Switches → 2960** — ikkita (chapda va o'ngda). **End Devices → PC** — to'rtta.",
        "# **Connections → Copper Straight-Through** (hamma kabel shu).",
        "# Router **GigabitEthernet0/0** → Switch0 **GigabitEthernet0/1**; Router **GigabitEthernet0/1** → Switch1 **GigabitEthernet0/1**.",
        "# PC0, PC1 → Switch0 **Fa0/1**, **Fa0/2**; PC2, PC3 → Switch1 **Fa0/1**, **Fa0/2**."], size=21, space=12)
    box(s, 0.8, 5.55, 11.9, 0.95, ["Router tomonidagi uchlar **qizil** — bu normal: router portlari o'chiq holda keladi, ularni biz yoqamiz."],
        fill=PALE, border=None, size=18, align="left", margin=0.25)

    # 16 — 2-qadam router
    s = d.slide("2-qadam: router interfeyslari")
    text(s, 0.6, 1.45, 6.4, 5.0, [
        "# Router0 → **Config** → INTERFACE → **GigabitEthernet0/0**.",
        "# **Port Status: On** ga belgi qo'ying.",
        "# IPv4 Address: `192.168.10.1`",
        "# Subnet Mask: `255.255.255.192` — o'zi chiqqan .0 ni o'chirib yozing.",
        "# **GigabitEthernet0/1**: On, `192.168.10.65`, `255.255.255.192`."], size=19, space=10)
    text(s, 7.3, 1.45, 5.5, 0.45, ["Pastdagi **Equivalent IOS Commands** oynasi:"], size=16)
    code(s, 7.3, 1.95, 5.5, 2.0, ["Router(config)#interface GigabitEthernet0/0",
                                  "Router(config-if)#no shutdown",
                                  "Router(config-if)#ip address 192.168.10.1",
                                  "                   255.255.255.192"], size=13)
    text(s, 7.3, 4.1, 5.5, 1.8, ["Biz bosgan narsalarni router o'z buyruqlari bilan yozib boradi.",
                                 "3-amaliyda shu buyruqlarni o'zimiz yozamiz."], size=16, color=GRAY, space=6)

    # 17 — 3-qadam kompyuterlar
    s = d.slide("3-qadam: kompyuterlar")
    text(s, 0.6, 1.45, 7.3, 5.0, [
        "# PC0 → **Desktop → IP Configuration → Static**.",
        "# IP: `192.168.10.2`, maska: `255.255.255.192`.",
        "# **Default Gateway — hozircha bo'sh.** Nima bo'lishini ko'ramiz.",
        "# PC1: `192.168.10.3`, gateway `192.168.10.1`.",
        "# PC2: `192.168.10.66`, PC3: `192.168.10.67`, gateway `192.168.10.65`."], size=19, space=10)
    box(s, 8.3, 1.6, 4.45, 3.2, ["**Maskaga e'tibor bering!**", "",
                                 "Subnet Mask katagini bosganda **255.255.255.0** chiqadi — Packet Tracer eski klass qoidasi bilan qo'yadi.",
                                 "", "O'chirib, **255.255.255.192** yozing."],
        fill=YELLOW, border=ORANGE, size=16, align="left", anchor="top", margin=0.22, space=0)

    # 18 — 4-qadam ping, tracert
    s = d.slide("4-qadam: ping va tracert")
    text(s, 0.6, 1.4, 7.6, 0.45, ["PC0 → Command Prompt → `ping 192.168.10.66`"], size=17)
    code(s, 0.6, 1.88, 7.6, 2.55, [
        r"C:\>ping 192.168.10.66", "",
        "Request timed out.",
        ("Reply from 192.168.10.66: bytes=32 time<1ms TTL=127", GREEN),
        ("Reply from 192.168.10.66: bytes=32 time<1ms TTL=127", GREEN),
        ("Reply from 192.168.10.66: bytes=32 time<1ms TTL=127", GREEN), "",
        "    Packets: Sent = 4, Received = 3, Lost = 1 (25% loss)"], size=12)
    code(s, 0.6, 4.6, 7.6, 1.9, [
        r"C:\>tracert 192.168.10.66", "",
        "  1   0 ms   0 ms   0 ms   192.168.10.1",
        "  2   0 ms   0 ms   0 ms   192.168.10.66", "",
        "Trace complete."], size=12)
    text(s, 8.5, 1.45, 4.3, 5.2, [
        "- Gateway'siz: **Request timed out** — boshqa tarmoqqa yo'l yo'q.",
        "- PC0 da gateway `192.168.10.1` yozilgach — **Reply**.",
        "- Birinchi qator timeout — normal: avval MAC manzil so'raladi.",
        "- **TTL=127**: 128 − 1, paket bitta routerdan o'tdi.",
        "- **tracert**: avval router (.1), keyin PC2."], size=16, space=9)

    # 19 — router nimani biladi
    s = d.slide("Router nimani biladi")
    text(s, 0.6, 1.4, 12.2, 0.45, ["Router0 → **CLI** → savol chiqsa `no` → `enable`"], size=18)
    code(s, 0.6, 1.9, 12.15, 1.7, [
        "Router#show ip interface brief",
        "Interface              IP-Address      OK? Method Status                Protocol",
        "GigabitEthernet0/0     192.168.10.1    YES manual up                    up",
        "GigabitEthernet0/1     192.168.10.65   YES manual up                    up",
        "GigabitEthernet0/2     unassigned      YES unset  administratively down down"], size=13)
    code(s, 0.6, 3.8, 12.15, 1.95, [
        "Router#show ip route",
        "     192.168.10.0/24 is variably subnetted, 4 subnets, 2 masks",
        ("C       192.168.10.0/26 is directly connected, GigabitEthernet0/0", NAVY),
        "L       192.168.10.1/32 is directly connected, GigabitEthernet0/0",
        ("C       192.168.10.64/26 is directly connected, GigabitEthernet0/1", NAVY),
        "L       192.168.10.65/32 is directly connected, GigabitEthernet0/1"], size=13)
    box(s, 0.6, 5.95, 12.15, 0.75, ["**C** — router o'ziga ulangan tarmoqlarni o'zi biladi. Uzoqdagi tarmoqlarni o'rgatish — 5-amaliyda."],
        fill=PALE, border=None, size=17, align="left", margin=0.22)

    # 20 — so'rovnoma 3
    poll(d, "So'rovnoma 3", "Kompyuter o'z tarmog'idagilarga ping qiladi, boshqa tarmoqdagiga — yo'q. Eng ehtimolli sabab?",
         ["A) Kabel turi noto'g'ri", "B) Default Gateway yozilmagan", "C) MAC manzil noto'g'ri", "D) Switch o'chiq"],
         HINT, notes="Javob: B. Kabel yoki switch bo'lsa, o'z tarmog'iga ham ping bo'lmasdi.")

    # 21 — variant
    s = d.slide("Mustaqil ish: variantingiz")
    vr = [["Oxirgi raqam", "LAN-A", "LAN-B", "LAN-C"]] + [
        [str(k), *map(str, v)] for k, v in enumerate(
            [(100, 50, 20), (60, 25, 12), (45, 12, 5), (100, 55, 40), (55, 28, 5),
             (90, 50, 12), (25, 20, 10), (70, 26, 13), (50, 40, 20), (120, 10, 5)])]
    table(s, 0.6, 1.4, 5.6, vr, [1.7, 1.3, 1.3, 1.3], size=15, row_h=0.44, aligns="cccc")
    text(s, 6.6, 1.45, 6.2, 3.3, [
        "- **N** — jurnaldagi raqamingiz.",
        "- Tarmoq: `192.168.N.0/24`.",
        "- Kompyuterlar soni — N ning **oxirgi raqami** bo'yicha: N = 17 → 7-qator.",
        "- Kattasidan boshlang: A, keyin B, keyin C."], size=18, space=10)
    box(s, 6.6, 4.55, 6.2, 1.75, ["**Hozir 5 daqiqa:** uchala LAN'ning prefiksi va tarmoq manzilini chatga yozing.",
                                  ("Namuna: N = 17 → A 192.168.17.0/25 · B 192.168.17.128/27 · C 192.168.17.160/28",
                                   {"size": 14, "color": GRAY})],
        fill=PALE, border=None, size=17, align="left", margin=0.22, space=6)

    # 22 — topshiriq
    s = d.slide("Topshiriq va baholash")
    text(s, 0.6, 1.45, 6.8, 5.3, [
        ("**Topshiriladi (LMS):**", {"space": 4}),
        "# Hisob jadvali (rasm, PDF yoki Excel)",
        "# `Familiya_2-amaliy.pkt`: router, 3 switch, 6 PC",
        "# Skrinshot: topologiya, nomlar ko'rinsin",
        "# Skrinshot: Familiya-1 dan `ping` va `tracert` Familiya-6 ga",
        "# Skrinshot: routerda `show ip interface brief`",
        ("**Muddat:** dushanba, 14-dekabr, 23:59", {"space": 10}),
        ("Ko'chirilgan ishlar va AI yozgan hisobotlar baholanmaydi.", {"color": RED})], size=17, space=5)
    table(s, 7.6, 1.55, 5.15, [["Mezon", "Ball"], ["Prefiks va maskalar", "15"],
                               ["Tarmoq, router, broadcast manzillari", "15"],
                               ["Topologiya, kabellar, familiya", "15"], ["Router interfeyslari", "20"],
                               ["Kompyuterlar: IP, maska, gateway", "15"], ["Ping va tracert boshqa LAN'ga", "20"],
                               ["**Jami**", "**100**"]], [4.0, 1.0], size=15, row_h=0.55, aligns="lc")

    # 23 — test savoli
    poll(d, "Test savoli", "/26 prefiksli tarmoqda kompyuterlarga nechta manzil berish mumkin?",
         ["A) 64", "B) 62", "C) 30", "D) 126"], HINT, notes="Javob: B. 2⁶ − 2 = 62.")

    # 24 — xulosa
    s = d.slide("Xulosa")
    text(s, 0.8, 1.55, 11.9, 3.3, [
        "# /26 = 255.255.255.192 → blok 64 → **62 ta** kompyuter. Hammasi bitta jadvaldan.",
        "# Tarmoqni bo'lish — blok hajmi bilan qadam tashlash. VLSM — **kattasidan boshlab**, har bo'limga keragicha.",
        "# Boshqa tarmoqqa paket **router** orqali o'tadi. Kompyuterda router manzili — **Default Gateway**."],
         size=22, space=14)
    box(s, 0.8, 4.95, 11.9, 1.6, ["**Keyingi dars:** seshanba, 15-dekabr, 15:20 — 3-amaliy: switch va routerni buyruqlar bilan sozlash, parollar, SSH.",
                                  "Topshiriq muddati: dushanba, 14-dekabr, 23:59."],
        fill=PALE, border=None, size=18, align="left", margin=0.25, space=6)
    return d


if __name__ == "__main__":
    out = ROOT / "KT/onlayn/2-amaliy/slaydlar.pptx"
    d = build()
    p = d.save(out)
    export_pdf(p, p.with_suffix(".pdf"))
    print("ok", p, d.n, "slayd")
