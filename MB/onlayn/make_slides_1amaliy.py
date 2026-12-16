# -*- coding: utf-8 -*-
"""MB 1-amaliy slaydlari (kurs 19, o'zbekcha): PostgreSQL, birinchi so'rov, ER-diagramma, LeetCode sxemalari.

Ishga tushirish:  python MB/onlayn/make_slides_1amaliy.py
Natija: MB/onlayn/1-amaliy/slaydlar.pptx + .pdf
Uslub va vositalar: KT/onlayn/pptx_kit.py (oq fon, Calibri, bitta ko'k rang).
SQL (LeetCode 595, 183, 1280, 181, 1729, 1527) PGlite'da (PostgreSQL 19) tekshirilgan.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "KT" / "onlayn"))
from pptx.util import Inches, Pt
from pptx_kit import (BLUE, DARK, GRAY, NAVY, PALE, WHITE, Deck, _bullet, _runs, box, code, export_pdf, line,
                      poll, table, text)

HINT = "Javobni BBB so'rovnomasida belgilang."
HEAD = 0.42   # mohiyat sarlavhasi balandligi
ROW = 0.3     # bitta atribut qatori


# ---------- ER-diagramma elementlari ----------
def entity(s, x, y, w, name, cols, size=13, kw=0.62):
    """Mohiyat (draw.io'dagi Table shakliga o'xshash). cols: ("PK", "talaba_id") yoki "nomi"."""
    box(s, x, y, w, HEAD, [name], fill=NAVY, border=NAVY, size=15, bold=True, color=WHITE)
    h = ROW * len(cols) + 0.12
    box(s, x, y + HEAD, w, h, None, fill=WHITE, border=BLUE)
    has_key = any(isinstance(c, tuple) and c[0] for c in cols)
    for i, c in enumerate(cols):
        key, nm = c if isinstance(c, tuple) else ("", c)
        yy = y + HEAD + 0.06 + ROW * i
        if key:
            text(s, x + 0.06, yy, kw, ROW, [key], size=size - 2, bold=True, color=BLUE, anchor="middle",
                 space=0, wrap=False)
        dx = kw if has_key else 0.0
        text(s, x + 0.08 + dx, yy, w - 0.14 - dx, ROW, [nm], size=size, anchor="middle", space=0,
             wrap=False)
    return y + HEAD + h


def ry(y, i):
    """Mohiyatning i-qatori markazining y koordinatasi (i = -1 — sarlavha)."""
    if i < 0:
        return y + HEAD / 2
    return y + HEAD + 0.06 + ROW * i + ROW / 2


def _end(s, x, y, ux, uy, kind, color, w):
    px, py = -uy, ux
    if kind == "one":
        for d in (0.12, 0.21):
            cx, cy = x + ux * d, y + uy * d
            line(s, cx - px * 0.12, cy - py * 0.12, cx + px * 0.12, cy + py * 0.12, color=color, width=w)
    elif kind == "many":
        ax, ay = x + ux * 0.3, y + uy * 0.3
        for o in (-0.14, 0.0, 0.14):
            line(s, ax, ay, x + px * o, y + py * o, color=color, width=w)


def rel(s, x1, y1, x2, y2, a="one", b="many", color=DARK, w=1.5, label=None, lpos="above"):
    """To'g'ri (gorizontal yoki vertikal) aloqa chizig'i: a — 1-uchi, b — 2-uchi (one / many)."""
    line(s, x1, y1, x2, y2, color=color, width=w)
    dx, dy = x2 - x1, y2 - y1
    ln = (dx * dx + dy * dy) ** 0.5
    ux, uy = dx / ln, dy / ln
    _end(s, x1, y1, ux, uy, a, color, w)
    _end(s, x2, y2, -ux, -uy, b, color, w)
    if label:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        if lpos == "above":
            text(s, mx - 0.6, my - 0.4, 1.2, 0.3, [label], size=11, color=GRAY, align="center", space=0)
        else:
            text(s, mx + 0.12, my - 0.16, 1.2, 0.3, [label], size=11, color=GRAY, space=0)


def numlist(s, x, y, w, h, items, start=1, size=24, space=16):
    """Raqamli ro'yxat, raqam `start` dan boshlanadi (text() dagi '# ' bilan bir xil ko'rinishda)."""
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    for k, item in enumerate(items):
        p = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
        p.space_after = Pt(space)
        p.line_spacing = 1.05
        _bullet(p, "none", 0, size)
        _runs(p, f"{start + k}.\t", size, DARK, False, "Calibri")
        _runs(p, item, size, DARK, False, "Calibri")
    return tb


def nbsp(prs):
    """'1 : N', 'M : N', '1 : 1' satr oxirida bo'linib ketmasin — oddiy bo'shliq o'rniga NBSP."""
    pairs = [(f"{a} : {b}", f"{a}\u00a0:\u00a0{b}") for a, b in (("1", "N"), ("M", "N"), ("1", "1"))]

    def fix(tf):
        for para in tf.paragraphs:
            for r in para.runs:
                for a, b in pairs:
                    if a in r.text:
                        r.text = r.text.replace(a, b)

    for sl in prs.slides:
        for sh in sl.shapes:
            if sh.has_text_frame:
                fix(sh.text_frame)
            elif sh.has_table:
                for row in sh.table.rows:
                    for cell in row.cells:
                        fix(cell.text_frame)


def build():
    d = Deck("Ma'lumotlar bazasi · 1-amaliy mashg'ulot")

    # 1 — sarlavha
    s = d.slide()
    text(s, 0.9, 1.55, 7, 0.5, ["Ma'lumotlar bazasi"], size=20, color=BLUE)
    text(s, 0.9, 2.05, 7.2, 0.9, ["1-amaliy mashg'ulot"], size=40, bold=True, color=NAVY)
    text(s, 0.9, 3.0, 7.0, 1.3, ["PostgreSQL va ER-diagramma"], size=28, space=0)
    line(s, 0.95, 4.0, 7.5, 4.0, color=BLUE, width=2)
    text(s, 0.9, 4.15, 7.2, 0.9, ["Birinchi baza, birinchi so'rov", "va bazaning chizmasi"], size=18, color=GRAY,
         space=0)
    entity(s, 8.35, 2.0, 1.95, "guruh", [("PK", "guruh_id"), "nomi", "kurs"])
    entity(s, 11.0, 2.0, 1.95, "talaba", [("PK", "talaba_id"), "familiya", "ism", ("FK", "guruh_id")])
    rel(s, 10.3, ry(2.0, -1), 11.0, ry(2.0, -1))
    text(s, 8.35, 4.25, 4.6, 0.6, ["Bitta guruhda ko'p talaba — 1 : N"], size=13, color=GRAY, align="center")

    # 2 — baza har kuni
    s = d.slide("Baza har kuni siz bilan",
                notes="Ilmoq. 2-3 talabadan so'rang: bugun qaysi ilovani ochdingiz? Har biri ortida baza bor.")
    table(s, 0.6, 1.45, 12.15, [["Siz nima qildingiz", "Qayerda", "Bazada nima bo'ldi"],
                                ["Do'stingizga xabar yozdingiz", "Telegram", "xabarlar jadvaliga yangi qator qo'shildi"],
                                ["Telefoningizga pul tashladingiz", "Click, Payme", "kartadan ayirildi, telefon hisobiga qo'shildi"],
                                ["Savatchaga krossovka qo'shdingiz", "Uzum Market", "savatcha jadvalida yangi qator paydo bo'ldi"],
                                ["Taksi chaqirdingiz", "Yandex Go", "yaqin atrofdagi bo'sh haydovchilar qidirildi"],
                                ["Bahoyingizni ko'rdingiz", "HEMIS, LMS", "baholar jadvalidan sizning qatoringiz o'qildi"]],
          [4.0, 2.2, 5.95], size=18, row_h=0.6, aligns="lll")
    box(s, 0.6, 5.45, 12.15, 1.05, ["Shu LMS (Moodle) ichida 400 dan ortiq jadval bor. Sizning shu fandan bahoyingiz — "
                                    "`mdl_grade_grades` jadvalidagi bitta qator."],
        fill=PALE, border=None, size=19, align="left", margin=0.25)

    # 3 — reja
    s = d.slide("Bugun nima qilamiz")
    text(s, 0.8, 1.6, 11.8, 3.4, [
        "# PostgreSQL'da **birinchi bazani** ochamiz va birinchi so'rovni yozamiz — LeetCode masalasi bilan.",
        "# Bazani qurishdan oldin uni **chizamiz**: ER-diagramma. Misollar — Telegram, Uzum, Afrosiyob, universitet.",
        "# **LeetCode** masalalaridagi jadvallarni o'qiymiz va chizamiz."], size=24, space=16)
    text(s, 0.8, 5.2, 11.8, 1.3, ["Uyga: o'z variantingiz bo'yicha ER-diagramma. Keyingi amaliyotda undan haqiqiy jadvallar yasaymiz.",
                                  "Dars yozib olinmoqda, keyin LMS'da ko'rish mumkin."], size=18, color=GRAY, space=6)

    # 4 — MBBT va Excel
    s = d.slide("MBBT nima va nega Excel emas?")
    text(s, 0.6, 1.4, 12.15, 0.8, ["**MBBT** (ma'lumotlar bazasini boshqarish tizimi) — ma'lumotni saqlaydigan, himoya "
                                   "qiladigan va SQL so'rovlariga javob beradigan dastur."], size=19)
    table(s, 0.6, 2.4, 6.2, [["MBBT", "Qayerda ishlatiladi"],
                             ["PostgreSQL", "bepul, kuchli — bizning darslarda"],
                             ["MySQL", "bepul, saytlarda ko'p — ishlatsangiz bo'ladi"],
                             ["SQLite", "telefoningizdagi deyarli har bir ilovada"],
                             ["Oracle, MS SQL Server", "pullik — banklar, yirik korxonalar"]],
          [2.4, 3.8], size=16, row_h=0.62, aligns="ll", bold_first_col=True)
    box(s, 7.1, 2.4, 5.65, 4.15, ["**Nega Excel yetmaydi?**", "",
                                  "- Excel varag'ida ko'pi bilan **1 048 576** qator. Uzum'da buyurtmalar millionlab.",
                                  "- Bitta faylga 1000 kishi **bir vaqtda** yozolmaydi. Bazaga — bemalol.",
                                  "- Excel 120 ballni ham, sana o'rniga \"ertaga\"ni ham yozib qo'yaveradi. Baza — **yo'q**.",
                                  "- To'lov o'rtasida tok o'chsa, baza yo hammasini yozadi, yo hech narsani."],
        fill=PALE, border=None, size=17, align="left", anchor="top", margin=0.25, space=8)

    # 5 — server va mijoz
    s = d.slide("Server va mijoz")
    box(s, 0.9, 1.75, 3.7, 1.75, ["**Mijoz**", "pgAdmin, DBeaver, psql", ("siz SQL yozadigan oyna", {"color": GRAY})],
        fill=PALE, border=BLUE, size=18, bw=1.5)
    box(s, 8.75, 1.75, 3.7, 1.75, ["**Server**", "PostgreSQL", ("fonda ishlaydi, 5432-port", {"color": WHITE})],
        fill=NAVY, border=NAVY, size=18, color=WHITE)
    line(s, 4.6, 2.3, 8.75, 2.3, color=BLUE, width=2, end_arrow=True)
    text(s, 4.7, 1.85, 4.0, 0.4, ["SQL so'rov: SELECT …"], size=15, color=DARK, align="center")
    line(s, 8.75, 3.0, 4.6, 3.0, color=BLUE, width=2, end_arrow=True)
    text(s, 4.7, 3.05, 4.0, 0.4, ["natija: jadval"], size=15, color=DARK, align="center")
    text(s, 0.6, 4.0, 12.15, 2.6, [
        "- Telegram ilovasi — mijoz, Telegram serverlari — server. Bugun ikkalasi sizning kompyuteringizda.",
        "- pgAdmin — televizorning pulti. Pultni qo'yib qo'ysangiz ham televizor ishlayveradi: pgAdmin'ni yopsangiz ham "
        "PostgreSQL ishlab turadi.",
        "- Bitta serverda bir nechta baza bo'ladi: `postgres`, `karimov_db`, …"], size=19, space=12)

    # 6 — o'rnatish
    s = d.slide("PostgreSQL o'rnatish — 5 qadam")
    table(s, 0.6, 1.45, 12.15, [["№", "Qadam", "Diqqat"],
                                ["1", "postgresql.org/download → Windows → **Download the installer**", "so'nggi versiya, Windows x86-64"],
                                ["2", "Komponentlar: **Server, pgAdmin 4, Command Line Tools**", "Stack Builder kerak emas"],
                                ["3", "Parol — `postgres` foydalanuvchisi uchun", "**yozib qo'ying!** Unutsangiz — qayta o'rnatasiz"],
                                ["4", "Port **5432**, Locale — Default", "o'zgartirmang"],
                                ["5", "Pusk → **pgAdmin 4** → Servers → PostgreSQL → parol", "birinchi ochilishi 1–2 daqiqa"]],
          [0.55, 6.9, 4.7], size=17, row_h=0.66, aligns="cll")
    text(s, 0.6, 5.65, 12.15, 0.9, ["MySQL tanlaganlar: MySQL Installer → Server + Workbench, port 3306.",
                                    "O'rnata olmadingizmi? **onecompiler.com/postgresql** — brauzerda, ro'yxatdan o'tmasdan, telefonda ham."],
         size=16, color=GRAY, space=4)

    # 7 — birinchi baza
    s = d.slide("Birinchi baza")
    text(s, 0.6, 1.5, 5.6, 4.0, [
        "# Servers → PostgreSQL → parol",
        "# Databases → o'ng tugma → **Create → Database**",
        "# Nomi: `familiya_db` — kichik harf, lotin, bo'sh joysiz",
        "# Bazani tanlang → **Tools → Query Tool**",
        "# So'rovni yozing → **F5**"], size=18, space=12)
    code(s, 6.6, 1.5, 6.15, 1.15, ["SELECT current_database(),", "       current_user,", "       now();"], size=16)
    text(s, 6.6, 2.85, 6.15, 0.35, ["Natija:"], size=15, color=GRAY)
    table(s, 6.6, 3.2, 6.15, [["current_database", "current_user", "now"],
                              ["karimov_db", "postgres", "2026-12-14 15:31:07+05"]],
          [2.0, 1.6, 2.55], size=14, row_h=0.45, aligns="lll")
    text(s, 6.6, 4.25, 6.15, 0.8, ["pgAdmin oynasi orqada aynan `CREATE DATABASE karimov_db;` buyrug'ini yuboradi."],
         size=14, color=GRAY)
    box(s, 0.6, 5.55, 12.15, 0.95, ["Shu ekran — uy vazifasining 1-skrinshoti: chapda baza nomi, o'ngda natija, pastda soat."],
        fill=PALE, border=None, size=18, align="left", margin=0.25)

    # 8 — LeetCode 595
    s = d.slide("Birinchi so'rov — LeetCode 595 \"Big Countries\"",
                notes="Kodni chatga ham tashlang. Avval CREATE va INSERT ni bajaring, keyin so'rovnoma, keyin SELECT.")
    text(s, 0.6, 1.45, 5.0, 3.5, [
        "**Shart:** davlat **katta**, agar",
        "- maydoni kamida **3 mln km²**, yoki",
        "- aholisi kamida **25 mln** bo'lsa.",
        ("Katta davlatlarning nomi, aholisi va maydonini chiqaring.", {"space": 16}),
        ("LeetCode'dagi jadvalda dunyo davlatlari bor. Biz qo'shnilarimizni yozdik, raqamlar taxminiy.",
         {"color": GRAY, "size": 16})], size=19, space=8)
    box(s, 0.6, 5.05, 5.0, 1.45, ["Hozircha ko'chirib bajaring. Har bir so'zni keyingi amaliyotlarda o'rganamiz."],
        fill=PALE, border=None, size=17, align="left", margin=0.22)
    code(s, 5.9, 1.45, 6.85, 5.05, [
        "CREATE TABLE world (",
        "    name        VARCHAR(50) PRIMARY KEY,",
        "    area        INT,        -- km²",
        "    population  INT",
        ");", "",
        "INSERT INTO world VALUES",
        "    ('Uzbekistan',     448978,  37000000),",
        "    ('Kazakhstan',    2724900,  20000000),",
        "    ('Kyrgyzstan',     199951,   7000000),",
        "    ('Tajikistan',     143100,  10000000),",
        "    ('Turkmenistan',   491210,   7000000),",
        "    ('Russia',       17098246, 146000000);", "",
        ("SELECT name, population, area", NAVY),
        ("FROM world", NAVY),
        ("WHERE area >= 3000000 OR population >= 25000000;", NAVY)], size=14)

    # 9 — so'rovnoma 1
    poll(d, "So'rovnoma 1", "F5 bosishdan oldin taxmin qiling: qaysi biri \"katta davlat\" bo'lib chiqadi?",
         ["A) Qozog'iston", "B) O'zbekiston", "C) Ikkalasi ham", "D) Hech biri"], HINT,
         notes="Javob: B. O'zbekiston — aholisi 37 mln (25 mln dan ko'p). Qozog'iston: 2,72 mln km² < 3 mln, aholisi ~20 mln.")

    # 10 — natija
    s = d.slide("Natija: Qozog'iston \"katta\" emas")
    table(s, 0.6, 1.6, 5.6, [["name", "population", "area"], ["Uzbekistan", "37000000", "448978"],
                             ["Russia", "146000000", "17098246"]],
          [2.0, 1.9, 1.7], size=19, row_h=0.65, aligns="lrr")
    text(s, 0.6, 3.85, 5.6, 1.2, ["Xohlasangiz, `OR` ni `AND` ga almashtirib ko'ring — nima o'zgaradi?"],
         size=17, color=GRAY)
    text(s, 6.6, 1.55, 6.15, 3.6, [
        "- **O'zbekiston:** maydoni 449 ming km², lekin aholisi 37 mln — **25 mln dan ko'p**.",
        "- **Qozog'iston:** maydoni bo'yicha dunyoda 9-o'rin, lekin 2,72 mln km² < 3 mln, aholisi ~20 mln < 25 mln.",
        "- Kompyuter \"taxminan katta\" degan narsani bilmaydi: shart aniq yoziladi va aniq bajariladi."],
         size=20, space=14)
    box(s, 0.6, 5.35, 12.15, 1.15, ["LeetCode'da bu masala **Easy**. Siz hozirgina birinchi masalangizni yechdingiz."],
        fill=PALE, border=None, size=19, align="left", margin=0.25)

    # 11 — ER = chizma
    s = d.slide("ER-diagramma — bazaning chizmasi")
    text(s, 0.6, 1.5, 5.0, 3.4, [
        "Uy qurishdan oldin chizma chiziladi. Baza ham shunday: avval qog'ozda —",
        "- **nimalar** saqlanadi,",
        ("- ular qanday **bog'langan**.", {"space": 18}),
        "**ER** (Entity–Relationship) —",
        "**mohiyat–aloqa** diagrammasi."], size=20, space=8)
    text(s, 5.85, 1.45, 2.75, 0.35, ["chizmada"], size=14, color=GRAY, align="center")
    entity(s, 5.85, 1.85, 2.75, "talaba", [("PK", "talaba_id"), "familiya", "ism", ("FK", "guruh_id")], size=15)
    line(s, 8.75, 2.85, 9.25, 2.85, color=BLUE, width=2, end_arrow=True)
    text(s, 9.35, 1.45, 3.4, 0.35, ["bazada"], size=14, color=GRAY, align="center")
    table(s, 9.35, 1.85, 3.4, [["talaba_id", "familiya", "guruh_id"], ["1", "Karimov", "1"], ["2", "Rahimova", "1"],
                               ["3", "Toshmatov", "2"]],
          [1.05, 1.35, 1.0], size=14, row_h=0.42, aligns="lll")
    box(s, 0.6, 4.55, 12.15, 1.4, ["mohiyat → **jadval**     atribut → **ustun**     bitta yozuv → **qator**     "
                                  "aloqa → **tashqi kalit (FK)**"],
        fill=PALE, border=None, size=20, align="center", margin=0.25)

    # 12 — mohiyatni topish
    s = d.slide("Mohiyatlarni qanday topamiz: gapdagi otlar")
    table(s, 0.6, 1.45, 12.15, [["Gap", "Mohiyatlar"],
                                ["**Talaba** **guruh**da o'qiydi va **fan**lardan **baho** oladi.", "Talaba, Guruh, Fan, Baho"],
                                ["**Mijoz** Uzum'da **mahsulot**larga **buyurtma** beradi, **kuryer** olib keladi.",
                                 "Mijoz, Mahsulot, Buyurtma, Kuryer"],
                                ["**Yo'lovchi** Afrosiyobning Toshkent–Samarqand **reys**iga **chipta** oladi: 5-vagon, 12-o'rin.",
                                 "Yo'lovchi, Reys, Chipta"]],
          [8.3, 3.85], size=17, row_h=0.75, aligns="ll")
    box(s, 0.6, 4.65, 12.15, 1.85, ["**Ot** → mohiyat (jadval).   **Fe'l** → aloqa.   **Xususiyat** (narx, sana, vagon, o'rin) → atribut.",
                                    "Har mohiyatda **kalit** (PK) bo'ladi — pasport raqami kabi, takrorlanmaydi. Familiya kalit "
                                    "bo'lolmaydi: guruhda ikki Karimov bo'lishi mumkin."],
        fill=PALE, border=None, size=18, align="left", margin=0.25, space=10)

    # 13 — aloqa turlari
    s = d.slide("Aloqa turlari: 1 : 1, 1 : N, M : N")
    table(s, 0.6, 1.45, 12.15, [["Tur", "Ma'nosi", "Hayotdan misollar"],
                                ["1 : 1", "bittaga bitta", "Fuqaro — ID-karta · Avtomobil — davlat raqami · Talaba — talabalik guvohnomasi"],
                                ["1 : N", "bittaga ko'p", "Viloyat — tumanlar · Guruh — talabalar · Telegram kanal — postlar · Mijoz — buyurtmalar"],
                                ["M : N", "ko'pga ko'p", "Talaba — fanlar · Telegram: odam — guruhlar · Aktyor — filmlar · Buyurtma — mahsulotlar"]],
          [1.2, 2.0, 8.95], size=17, row_h=0.85, aligns="cll", bold_first_col=True)
    box(s, 0.6, 5.05, 12.15, 1.45, ["Ikki savol bering: **bitta A'da nechta B?** va **bitta B nechta A'da?**",
                                    "Ikkalasiga \"ko'p\" — M : N. Biriga \"bitta\" — 1 : N. Ikkalasiga \"bitta\" — 1 : 1."],
        fill=PALE, border=None, size=18, align="left", margin=0.25, space=8)

    # 14 — tez o'yin
    s = d.slide("Tez o'yin: 1 : 1, 1 : N yoki M : N?",
                notes="Javoblar: 1) 1:N 2) M:N 3) 1:N 4) 1:1 5) M:N 6) M:N 7) 1:N 8) M:N. 2 daqiqa.")
    numlist(s, 0.8, 1.6, 5.6, 3.4, ["Ona — bola", "Shifokor — bemor", "Futbol klubi — o'yinchi",
                                    "Mamlakat — poytaxt"], start=1)
    numlist(s, 6.9, 1.6, 5.9, 3.4, ["Muallif — kitob", "Instagram: odam — odam (obuna)",
                                    "Telegram kanal — post", "Yo'lovchi — reys"], start=5)
    box(s, 0.6, 5.2, 12.15, 1.3, ["Chatga yozing: **1 – 1:N, 2 – …** — 2 daqiqa.",
                                  ("Birinchi bo'lib sakkiztasini to'g'ri yozganni ismi bilan aytamiz.", {"color": GRAY, "size": 17})],
        fill=PALE, border=None, size=20, align="left", margin=0.25, space=6)

    # 15 — javoblar
    s = d.slide("Javoblar")
    table(s, 0.6, 1.4, 12.15, [["Juftlik", "Javob", "Nega"],
                               ["Ona — bola", "1 : N", "bolaning onasi bitta. \"Ota-ona — bola\" esa M : N"],
                               ["Shifokor — bemor", "M : N", "oraliq jadval: Qabul (sana, tashxis)"],
                               ["Futbol klubi — o'yinchi", "1 : N", "o'yinchi bir paytda bitta klubda o'ynaydi"],
                               ["Mamlakat — poytaxt", "1 : 1", "odatda bitta (JAR'da — uchta)"],
                               ["Muallif — kitob", "M : N", "darslikning uchta muallifi bo'lishi mumkin"],
                               ["Instagram obuna", "M : N", "odam — odam: jadval o'zi bilan o'zi bog'lanadi"],
                               ["Telegram kanal — post", "1 : N", "post bitta kanalga tegishli"],
                               ["Yo'lovchi — reys", "M : N", "oraliq jadval: Chipta (vagon, o'rin, narx)"]],
          [3.3, 1.35, 7.5], size=16, row_h=0.56, aligns="lcl")

    # 16 — crow's foot
    s = d.slide("Chizmadagi belgilar: \"qarg'a oyog'i\"")
    line(s, 0.9, 2.05, 2.6, 2.05, color=DARK, width=1.5)
    _end(s, 2.6, 2.05, -1, 0, "one", DARK, 1.5)
    text(s, 2.85, 1.8, 3.0, 0.5, ["**bitta**"], size=20, anchor="middle")
    line(s, 0.9, 3.0, 2.6, 3.0, color=DARK, width=1.5)
    _end(s, 2.6, 3.0, -1, 0, "many", DARK, 1.5)
    text(s, 2.85, 2.75, 3.2, 0.5, ["**ko'p** (qarg'a oyog'i)"], size=20, anchor="middle")
    entity(s, 6.3, 1.6, 2.2, "guruh", [("PK", "guruh_id"), "nomi", "kurs"])
    entity(s, 9.9, 1.6, 2.85, "talaba", [("PK", "talaba_id"), "familiya", "ism", ("FK", "guruh_id")])
    rel(s, 8.5, ry(1.6, -1), 9.9, ry(1.6, -1))
    text(s, 6.3, 3.95, 6.45, 0.5, ["Bitta guruhda ko'p talaba. Har talaba bitta guruhda."], size=16, color=GRAY)
    box(s, 0.6, 4.65, 12.15, 1.15, ["Qarg'a oyog'i **\"ko'p\"** tomonda turadi. Tashqi kalit (FK) ham shu jadvalda: "
                                    "talaba jadvalida `guruh_id`."],
        fill=PALE, border=None, size=19, align="left", margin=0.25)
    text(s, 0.6, 5.95, 12.15, 0.5, ["LMS'dagi PDF'da Chen usuli (to'rtburchak, oval, romb) — u ham qabul qilinadi."],
         size=15, color=GRAY)

    # 17 — draw.io
    s = d.slide("draw.io'ni tayyorlaymiz")
    table(s, 0.6, 1.45, 12.15, [["№", "Qadam"],
                                ["1", "Brauzerda **app.diagrams.net** → saqlash joyi: **Device**"],
                                ["2", "**Create New Diagram** → Blank Diagram"],
                                ["3", "Chap panel pastida **+ More Shapes** → **Entity Relation** ni belgilang → Apply"],
                                ["4", "**Table** shaklini torting: sarlavha — mohiyat nomi, birinchi qator — PK, keyin atributlar"],
                                ["5", "Aloqa: **1 to Many** chizig'i — \"1\" jadvaldan \"ko'p\" jadvalga"],
                                ["6", "**File → Save as** `familiya_er.drawio`, keyin **File → Export as → PNG**"]],
          [0.55, 11.6], size=18, row_h=0.6, aligns="cl")
    text(s, 0.6, 5.85, 12.15, 0.7, ["Chiziq nomi ko'rinmasa — sichqonchani shakl ustiga olib boring. Faqat PNG saqlasangiz, keyin "
                                    "tahrirlay olmaysiz: .drawio faylni ham saqlang."], size=15, color=GRAY)

    # 18 — Universitet
    s = d.slide("Misol: \"Universitet\" ER-diagrammasi",
                notes="Jonli chizing: fakultet → guruh → talaba, keyin fan va baho. Har chiziqda: 'bitta guruhda nechta talaba? "
                      "bitta talaba nechta guruhda?'")
    y1, y2 = 1.55, 4.55
    entity(s, 0.6, y1, 2.4, "fakultet", [("PK", "fakultet_id"), "nomi", "dekan"])
    entity(s, 3.75, y1, 2.5, "guruh", [("PK", "guruh_id"), "nomi", "kurs", ("FK", "fakultet_id")])
    tb = entity(s, 7.0, y1, 2.9, "talaba", [("PK", "talaba_id"), "familiya", "ism", "tugilgan_sana", "telefon",
                                            ("FK", "guruh_id")])
    entity(s, 7.0, y2, 2.9, "baho", [("PK,FK", "talaba_id"), ("PK,FK", "fan_id"), "ball", "sana"], kw=0.72)
    entity(s, 10.55, y2, 2.2, "fan", [("PK", "fan_id"), "nomi", "kredit"])
    rel(s, 3.0, ry(y1, -1), 3.75, ry(y1, -1), label="1 : N")
    rel(s, 6.25, ry(y1, -1), 7.0, ry(y1, -1), label="1 : N")
    rel(s, 8.45, tb, 8.45, y2, label="1 : N", lpos="right")
    rel(s, 10.55, ry(y2, -1), 9.9, ry(y2, -1), label="1 : N")
    box(s, 0.6, 4.55, 5.9, 1.95, ["**Qanday o'qiladi**",
                                  "- Fakultetda ko'p guruh, guruhda ko'p talaba.",
                                  "- Talaba ko'p fan o'qiydi, fanni ko'p talaba o'qiydi → o'rtada **baho**.",
                                  "- PK — birlamchi kalit, FK — tashqi kalit."],
        fill=PALE, border=None, size=16, align="left", anchor="top", margin=0.22, space=4)

    # 19 — M:N
    s = d.slide("M : N → oraliq jadval")
    text(s, 0.6, 1.4, 5.7, 2.6, [
        "Talaba ko'p fan o'qiydi, fanni ko'p talaba o'qiydi. FK'ni qayerga yozamiz?",
        "- talabaga `fan_id` — talaba bitta fan o'qiydimi?",
        "- fanga `talaba_id` — fanni bitta talaba o'qiydimi?",
        "**Yechim:** o'rtaga **baho** — ikkala FK shu yerda."], size=17, space=7)
    table(s, 0.6, 4.05, 5.7, [["talaba_id", "fan_id", "ball"], ["1 (Karimov)", "10 (MB)", "86"],
                              ["1 (Karimov)", "11 (KT)", "72"], ["2 (Rahimova)", "10 (MB)", "91"]],
          [2.2, 2.0, 1.5], size=15, row_h=0.45, aligns="llc")
    text(s, 6.65, 1.4, 6.1, 0.4, ["Hayotdagi oraliq jadvallar"], size=17, bold=True, color=NAVY)
    table(s, 6.65, 1.85, 6.1, [["M : N", "Oraliq jadval", "O'z ustunlari"],
                               ["Talaba — Fan", "Baho", "ball, sana"],
                               ["Yo'lovchi — Reys", "Chipta", "vagon, o'rin, narx"],
                               ["Buyurtma — Mahsulot", "Buyurtma_tarkibi", "miqdor, narx"],
                               ["Odam — Telegram guruh", "A'zolik", "qo'shilgan sana, admin"],
                               ["Shifokor — Bemor", "Qabul", "sana, tashxis"]],
          [2.4, 1.9, 1.8], size=14, row_h=0.5, aligns="lll")
    box(s, 0.6, 6.0, 12.15, 0.6, ["**M : N = ikkita 1 : N.** Oraliq jadvalning ko'pincha o'z ma'lumoti bo'ladi: chiptada — o'rin, "
                                  "bahoda — ball."],
        fill=PALE, border=None, size=16, align="left", margin=0.22)

    # 20 — so'rovnoma 2
    poll(d, "So'rovnoma 2", "1 : N aloqada tashqi kalit (FK) qaysi jadvalga yoziladi?",
         ["A) \"1\" tomondagi jadvalga", "B) \"Ko'p\" tomondagi jadvalga", "C) Ikkalasiga",
          "D) Hech qayerga"], HINT, notes="Javob: B. guruh_id — talaba jadvalida.")

    # 21 — LeetCode
    s = d.slide("LeetCode nima?")
    text(s, 0.6, 1.4, 6.2, 2.9, [
        "- **leetcode.com** — dasturchilar masala yechib mashq qiladigan sayt. Katta IT kompaniyalar ishga olishda shunday "
        "masalalar beradi.",
        "- **Database** bo'limida yuzlab SQL masala bor. Boshlash uchun: **Study Plan → SQL 50** (bepul).",
        "- Har masala jadvallar tavsifidan boshlanadi. Bu — bizning diagramma, faqat matn bilan yozilgan."],
         size=17, space=9)
    code(s, 7.1, 1.45, 5.65, 2.55, ["Table: Customers", "+-------------+---------+", "| Column Name | Type    |",
                                    "+-------------+---------+", "| id          | int     |",
                                    "| name        | varchar |", "+-------------+---------+",
                                    "id is the primary key for this table."], size=13)
    table(s, 0.6, 4.3, 12.15, [["LeetCode'da yoziladi", "Ma'nosi"],
                               ["id is the primary key", "id — birlamchi kalit (PK)"],
                               ["customerId is a foreign key … from the Customers table", "customerId — tashqi kalit, Customers'ga ishora"],
                               ["There is no primary key … It may contain duplicates", "kalit yo'q, qatorlar takrorlanishi mumkin"],
                               ["(user_id, follower_id) is the primary key", "kalit ikki ustundan iborat"]],
          [6.6, 5.55], size=14, row_h=0.44, aligns="ll")

    # 22 — LeetCode 183
    s = d.slide("LeetCode 183: hech narsa sotib olmagan mijozlar")
    code(s, 0.6, 1.45, 6.2, 1.05, ["Customers (id, name)        -- id: PK",
                                  "Orders    (id, customerId)  -- id: PK,",
                                  "          customerId: foreign key → Customers"], size=13)
    entity(s, 0.6, 3.0, 2.3, "Customers", [("PK", "id"), "name"])
    entity(s, 4.1, 3.0, 2.7, "Orders", [("PK", "id"), ("FK", "customerId")])
    rel(s, 2.9, ry(3.0, -1), 4.1, ry(3.0, -1), label="1 : N")
    text(s, 0.6, 4.35, 6.2, 0.5, ["Bitta mijozda ko'p buyurtma — yoki birorta ham yo'q."], size=15, color=GRAY)
    text(s, 7.2, 1.4, 2.6, 0.35, ["Customers"], size=14, bold=True, color=NAVY)
    table(s, 7.2, 1.75, 2.6, [["id", "name"], ["1", "Joe"], ["2", "Henry"], ["3", "Sam"], ["4", "Max"]],
          [0.8, 1.8], size=14, row_h=0.4, aligns="cl")
    text(s, 10.15, 1.4, 2.6, 0.35, ["Orders"], size=14, bold=True, color=NAVY)
    table(s, 10.15, 1.75, 2.6, [["id", "customerId"], ["1", "3"], ["2", "1"]],
          [0.8, 1.8], size=14, row_h=0.4, aligns="cc")
    text(s, 10.15, 3.1, 2.6, 1.1, ["Hech narsa olmaganlar:", "**Henry, Max**"], size=16, space=2)
    box(s, 0.6, 5.1, 12.15, 1.4, ["Hayotda: Uzum'da ro'yxatdan o'tib, hali hech narsa olmaganlar. Marketing bo'limi aynan shu "
                                  "ro'yxatga promokod yuboradi."],
        fill=PALE, border=None, size=19, align="left", margin=0.25)

    # 23 — o'zingiz
    s = d.slide("Endi o'zingiz: 3 ta LeetCode jadvali",
                notes="Maslahat (kerak bo'lsa): B va C da bitta jadvalning o'zi ikki marta qatnashadi. Javoblar keyingi slaydda.")
    cols = [("A)  1280. Students and Examinations",
             ["Students:", "  student_id (PK),", "  student_name", "Subjects:", "  subject_name (PK)", "Examinations:",
              "  student_id, subject_name", "-- no primary key,", "-- may contain duplicates"]),
            ("B)  181. Employees Earning More Than Their Managers",
             ["Employee:", "  id (PK), name, salary,", "  managerId", "", "-- managerId: the ID", "-- of their manager"]),
            ("C)  1729. Find Followers Count",
             ["Followers:", "  user_id, follower_id", "", "-- PK: (user_id, follower_id)", "-- follower_id follows", "-- user_id"])]
    for i, (hdr, lines_) in enumerate(cols):
        x = 0.6 + i * 4.15
        text(s, x, 1.4, 3.85, 0.85, [hdr], size=16, bold=True, color=NAVY, space=0)
        code(s, x, 2.3, 3.85, 2.65, lines_, size=14)
    box(s, 0.6, 5.2, 12.15, 1.3, ["Har biriga: **qaysi mohiyatlar? qanday aloqa? oraliq jadval bormi?**",
                                  ("Chatga: A – …, B – …, C – …  (3 daqiqa)", {"color": GRAY, "size": 17})],
        fill=PALE, border=None, size=19, align="left", margin=0.25, space=6)

    # 24 — javoblar
    s = d.slide("Javoblar")
    ya = 1.4
    entity(s, 0.6, ya, 2.25, "Students", [("PK", "student_id"), "student_name"])
    entity(s, 3.55, ya, 2.65, "Examinations", [("FK", "student_id"), ("FK", "subject_name")])
    entity(s, 6.9, ya, 2.1, "Subjects", [("PK", "subject_name")])
    rel(s, 2.85, ry(ya, -1), 3.55, ry(ya, -1))
    rel(s, 6.9, ry(ya, -1), 6.2, ry(ya, -1))
    text(s, 9.35, ya, 3.4, 1.3, ["**A) M : N.** Oraliq jadval — Examinations. Alice matematikani 3 marta topshirgan, "
                                 "shuning uchun kalit yo'q."], size=14, space=0)
    yb = 2.95
    entity(s, 0.6, yb, 2.6, "Employee", [("PK", "id"), "name", "salary", ("FK", "managerId")])
    xr, xo = 3.2, 3.85
    line(s, xr, ry(yb, 3), xo, ry(yb, 3), color=DARK, width=1.5)
    line(s, xo, ry(yb, 3), xo, ry(yb, 0), color=DARK, width=1.5)
    line(s, xo, ry(yb, 0), xr, ry(yb, 0), color=DARK, width=1.5)
    _end(s, xr, ry(yb, 3), 1, 0, "many", DARK, 1.5)
    _end(s, xr, ry(yb, 0), 1, 0, "one", DARK, 1.5)
    text(s, 4.05, ry(yb, 1) - 0.05, 3.5, 0.6, ["managerId → id", "(o'zi bilan o'zi)"], size=12, color=GRAY, space=0)
    text(s, 9.35, yb, 3.4, 1.75, ["**B) 1 : N, o'zi bilan o'zi.** Rahbar ham xodim: managerId shu jadvalning id'siga "
                                  "ishora qiladi. Joe (70 000) rahbari Sam'dan (60 000) ko'p oladi."], size=14, space=0)
    yc = 5.05
    entity(s, 0.6, yc, 2.25, "Users", [("PK", "user_id"), "name"])
    entity(s, 3.55, yc, 2.95, "Followers", [("PK,FK", "user_id"), ("PK,FK", "follower_id")], kw=0.72)
    rel(s, 2.85, ry(yc, 0), 3.55, ry(yc, 0))
    rel(s, 2.85, ry(yc, 1), 3.55, ry(yc, 1))
    text(s, 6.8, ry(yc, 0) - 0.15, 2.4, 0.6, ["Users jadvalini", "o'zimiz qo'shdik"], size=12, color=GRAY, space=0)
    text(s, 9.35, yc, 3.4, 1.4, ["**C) M : N, o'zi bilan o'zi.** Instagram obunasi: ikkala ustun ham foydalanuvchi. "
                                 "Kalit ikki ustundan — ikki marta obuna bo'lib bo'lmaydi."], size=14, space=0)
    line(s, 0.6, 2.75, 12.75, 2.75, color="D9D9D9", width=0.75)
    line(s, 0.6, 4.85, 12.75, 4.85, color="D9D9D9", width=0.75)

    # 25 — LeetCode 1527
    s = d.slide("Yomon loyiha: LeetCode 1527 \"Patients With a Condition\"")
    table(s, 0.6, 1.45, 6.3, [["patient_id", "patient_name", "conditions"], ["1", "Daniel", "YFEV COUGH"],
                              ["2", "Alice", ""], ["3", "Bob", "DIAB100 MYOP"], ["4", "George", "ACNE DIAB100"],
                              ["5", "Alain", "DIAB201"]],
          [1.6, 2.0, 2.7], size=15, row_h=0.42, aligns="cll")
    text(s, 0.6, 4.1, 6.3, 0.75, ["Bitta katakda bir nechta kasallik. 1-tur diabetni (DIAB1…) topish uchun hiyla kerak:"],
         size=15)
    code(s, 0.6, 4.85, 6.3, 0.72, ["WHERE conditions LIKE 'DIAB1%'", "   OR conditions LIKE '% DIAB1%'"], size=13)
    text(s, 0.6, 5.65, 6.3, 0.85, ["'%DIAB1%' yozsangiz, 'SADIAB100' kabi boshqa kod ham topilib qoladi."],
         size=14, color=GRAY)
    text(s, 7.4, 1.4, 5.35, 0.4, ["To'g'ri loyiha: bitta katak — bitta qiymat"], size=16, bold=True, color=NAVY)
    yb1, yb2, yb3 = 1.9, 3.65, 5.4
    b1 = entity(s, 8.3, yb1, 3.4, "bemor", [("PK", "bemor_id"), "ism"])
    b2 = entity(s, 8.3, yb2, 3.4, "bemor_kasallik", [("PK,FK", "bemor_id"), ("PK,FK", "kasallik_kodi")], kw=0.72)
    entity(s, 8.3, yb3, 3.4, "kasallik", [("PK", "kasallik_kodi"), "nomi"])
    rel(s, 10.0, b1, 10.0, yb2)
    rel(s, 10.0, yb3, 10.0, b2)

    # 26 — tipik xatolar
    s = d.slide("Tipik xatolar")
    table(s, 0.6, 1.45, 12.15, [["Xato", "To'g'risi"],
                                ["Kalit yo'q yoki familiya kalit (ikki Karimov-chi?)", "sun'iy kalit: `talaba_id`"],
                                ["Guruh jadvalida `talaba_id`", "FK \"ko'p\" tomonda: talaba jadvalida `guruh_id`"],
                                ["M : N oraliq jadvalsiz", "oraliq jadval: baho, chipta, buyurtma_tarkibi"],
                                ["Bitta katakda bir nechta qiymat (ikkita telefon, LeetCode 1527)", "bitta katak — bitta qiymat; kerak bo'lsa alohida jadval"],
                                ["`yoshi` atributi", "`tugilgan_sana` — yosh har yili o'zgaradi"],
                                ["Mohiyat — fe'l: \"Ro'yxatdan o'tkazish\"", "ot: Ro'yxat, Qabul, Buyurtma"]],
          [6.3, 5.85], size=17, row_h=0.66, aligns="ll")

    # 27 — so'rovnoma 3
    poll(d, "So'rovnoma 3 · test uslubida", "M : N aloqa relyatsion bazada qanday ifodalanadi?",
         ["A) Bitta ustun bilan", "B) Oraliq jadval bilan", "C) Bitta jadvalda ikkita PK bilan",
          "D) Ifodalab bo'lmaydi"], HINT, notes="Javob: B.")

    # 28 — xulosa va uyga
    s = d.slide("Xulosa va uyga vazifa")
    text(s, 0.6, 1.5, 5.9, 4.0, [
        "# MBBT = **server** (PostgreSQL) + **mijoz** (pgAdmin).",
        "# Mohiyat → jadval, atribut → ustun, **PK** — takrorlanmaydigan kalit.",
        "# **1 : N** — FK \"ko'p\" tomonda. **M : N** — oraliq jadval.",
        "# LeetCode masalasi = jadvallar tavsifi + savol. Tavsifni o'qib, chiza olasiz."], size=18, space=12)
    box(s, 6.8, 1.5, 5.95, 4.0, ["**Uyga**", "",
                                 "1. pgAdmin skrinshoti: chapda `familiya_db`, o'ngda LeetCode 595 natijasi.", "",
                                 "2. O'z variantingiz (jurnal raqami, ro'yxat LMS'da) bo'yicha ER-diagramma: kamida 5 mohiyat, "
                                 "PK, bitta 1 : N va bitta M : N. `familiya_er.drawio` + PNG.", "",
                                 "3. Xohlasangiz: leetcode.com'da 595 va 1757 ni yechib ko'ring."],
        fill=PALE, border=None, size=17, align="left", anchor="top", margin=0.25, space=0)
    box(s, 0.6, 5.75, 12.15, 0.8, ["**Keyingi amaliyot:** shu diagrammadan `CREATE TABLE` bilan haqiqiy jadvallar yasaymiz. "
                                   "Diagrammasiz kelsangiz, ishlay olmaysiz."],
        fill=WHITE, border=BLUE, size=17, align="left", margin=0.25)
    return d


if __name__ == "__main__":
    out = ROOT / "MB/onlayn/1-amaliy/slaydlar.pptx"
    d = build()
    nbsp(d.prs)
    p = d.save(out)
    if "--no-pdf" not in sys.argv:
        export_pdf(p, p.with_suffix(".pdf"))
    print("ok", p, d.n, "slayd")
