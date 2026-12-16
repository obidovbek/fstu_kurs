# -*- coding: utf-8 -*-
"""MB 3-amaliy slaydlari (kurs 19, o'zbekcha): SELECT, WHERE, ORDER BY, agregat, GROUP BY, HAVING, LeetCode.

Ishga tushirish:  python MB/onlayn/make_slides_3amaliy.py
Natija: MB/onlayn/3-amaliy/slaydlar.pptx + .pdf
Uslub va vositalar: KT/onlayn/pptx_kit.py (oq fon, Calibri, bitta ko'k rang).
So'rovlar va natijalar — MB/onlayn/3-amaliy/namoyish.sql dan, PGlite (PostgreSQL 19.0) da tekshirilgan.
LeetCode 1757, 584, 620, 1729, 596, 2356: shart va misol ma'lumotlari doocs/leetcode mirror'idan olingan.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "KT" / "onlayn"))
from pptx_kit import (BLUE, DARK, GRAY, NAVY, ORANGE, PALE, RED, WHITE, YELLOW, Deck, box, code, export_pdf,
                      line, poll, table, text)

HINT = "Javobni BBB so'rovnomasida belgilang."
NB = " "


def f(n):
    """2650000 -> '2 650 000' (satr oxirida bo'linmasin — NBSP bilan)."""
    return f"{n:,}".replace(",", NB)


def code_poll(d, label, question, options, sql=None, notes=None, opt_size=17):
    """So'rovnoma: variantlarida SQL bo'lsa (backtick ichida) — Consolas, kichikroq shrift."""
    s = d.slide(label, notes=notes)
    text(s, 0.8, 1.5, 11.8, 1.2, [question], size=26, bold=True)
    y, step = 2.7, 0.8
    if sql:
        code(s, 0.8, 2.55, 11.8, 0.62, [sql], size=19)
        y, step = 3.45, 0.7
    for o in options:
        letter, rest = o.split(")", 1)
        rest = rest.strip()
        text(s, 1.0, y, 0.6, 0.6, [f"**{letter})**"], size=24, anchor="middle")
        text(s, 1.6, y, 11.1, 0.6, [rest], size=opt_size if rest.startswith("`") else 24, anchor="middle")
        y += step
    text(s, 0.8, 6.45, 11.8, 0.4, [HINT], size=14, color=GRAY)
    return s


def caption(s, x, y, w, t, size=14, color=GRAY):
    return text(s, x, y, w, 0.4, [t], size=size, color=color, space=0)


def build():
    d = Deck("Ma'lumotlar bazasi · 3-amaliy mashg'ulot")

    # 1 — sarlavha
    s = d.slide()
    text(s, 0.9, 1.55, 7, 0.5, ["Ma'lumotlar bazasi"], size=20, color=BLUE)
    text(s, 0.9, 2.05, 7.2, 0.9, ["3-amaliy mashg'ulot"], size=40, bold=True, color=NAVY)
    text(s, 0.9, 3.0, 7.0, 0.8, ["SELECT: bazaga savol beramiz"], size=28, space=0)
    line(s, 0.95, 3.95, 7.5, 3.95, color=BLUE, width=2)
    text(s, 0.9, 4.1, 7.2, 0.9, ["WHERE, ORDER BY, GROUP BY, HAVING", "va LeetCode masalalari"], size=18, color=GRAY,
         space=0)
    code(s, 8.3, 1.7, 4.45, 1.2, ["SELECT tolov, COUNT(*)", "FROM buyurtma", "GROUP BY tolov;"], size=15)
    table(s, 8.3, 3.1, 4.45, [["tolov", "count"], ["Click", "11"], ["Payme", "11"], ["Naqd", "8"]],
          [2.6, 1.85], size=15, row_h=0.4, aligns="lr")
    text(s, 8.3, 4.8, 4.45, 0.7, ["Click mi, Payme mi? Bugun shunga o'xshash savollarga javob topamiz."],
         size=13, color=GRAY)

    # 2 — filtr = SQL
    s = d.slide("Uzum'dagi filtr — aslida SQL so'rov",
                notes="Ilmoq. Talabalardan so'rang: oxirgi marta qaysi filtrni bosdingiz? Har biri — WHERE'dagi shart.")
    table(s, 0.6, 1.45, 12.15, [["Saytda nima qilasiz", "Bazaga qanday so'rov boradi"],
                                ["Qidiruvga \"samsung\" deb yozasiz", "`WHERE nomi ILIKE '%samsung%'`"],
                                ["Narx: 1 000 000 dan 3 000 000 gacha", "`WHERE narx BETWEEN 1000000 AND 3000000`"],
                                ["Brend: Samsung, Xiaomi", "`WHERE brend IN ('Samsung', 'Xiaomi')`"],
                                ["\"Avval arzonlari\" tugmasi", "`ORDER BY narx`"],
                                ["Sahifada 20 ta mahsulot", "`LIMIT 20`"],
                                ["\"Topildi: 1 245 ta mahsulot\"", "`SELECT COUNT(*) ...`"]],
          [5.2, 6.95], size=18, row_h=0.58, aligns="ll")
    box(s, 0.6, 5.65, 12.15, 0.75, ["Siz tugma bosasiz — sayt shuni so'rovga aylantirib, bazaga yuboradi. "
                                    "Bugun tugmasiz, so'rovni o'zimiz yozamiz."],
        fill=PALE, border=None, size=18, align="left", margin=0.25)
    caption(s, 0.6, 6.5, 12.15, "Katta saytlarda qidiruv uchun alohida tizim ishlaydi, lekin mantiq xuddi shu.", size=12)

    # 3 — reja
    s = d.slide("Bugun nima qilamiz")
    text(s, 0.8, 1.6, 11.8, 3.5, [
        "# Onlayn do'kon bazasiga **hayotiy savollar** beramiz: kim, qayerdan, nima oldi, qancha to'ladi.",
        "# Ma'lumotni **guruhlab hisobot** chiqaramiz: Click mi, Payme mi? Qaysi shahar ko'p xarid qiladi? "
        "Kimga keshbek beramiz?",
        "# **LeetCode**'dagi 6 ta masalani yechamiz — ishga kirish suhbatlarida beriladigan turdagi masalalar."],
         size=24, space=16)
    text(s, 0.8, 5.25, 11.8, 1.2, ["Uyga: o'z bazangizga (2-amaliydagi jadvallaringiz) 10 ta savol.",
                                   "Dars yozib olinmoqda, keyin LMS'da ko'rish mumkin."], size=18, color=GRAY, space=6)

    # 4 — savolning qismlari
    s = d.slide("SELECT — savolning qismlari")
    box(s, 0.6, 1.4, 12.15, 0.7, ["Savol: **Toshkentdan kelgan buyurtmalardan eng qimmat 3 tasining nomi va narxi**"],
        fill=PALE, border=None, size=19, align="left", margin=0.25)
    table(s, 0.6, 2.3, 7.3, [["Band", "Nimani so'raydi", "Misol"],
                             ["SELECT", "nimani ko'rsatay?", "`mahsulot, narx`"],
                             ["FROM", "qaysi jadvaldan?", "`buyurtma`"],
                             ["WHERE", "qaysi qatorlarni?", "`shahar = 'Toshkent'`"],
                             ["GROUP BY", "nima bo'yicha guruhlay?", "darsning oxirida"],
                             ["HAVING", "qaysi guruhlarni?", "darsning oxirida"],
                             ["ORDER BY", "qanday tartibda?", "`narx DESC`"],
                             ["LIMIT", "nechtasini?", "`3`"]],
          [1.45, 2.75, 3.1], size=16, row_h=0.47, aligns="lll", bold_first_col=True)
    code(s, 8.25, 2.3, 4.5, 2.1, ["SELECT mahsulot, narx", "FROM buyurtma", "WHERE shahar = 'Toshkent'",
                                  "ORDER BY narx DESC", "LIMIT 3;"], size=16)
    text(s, 8.25, 4.6, 4.5, 1.6, ["Yozish tartibi shu — almashtirib bo'lmaydi.",
                                  "Majburiysi faqat **SELECT** va **FROM**, qolgani kerak bo'lsa yoziladi."],
         size=16, space=8)

    # 5 — bugungi baza
    s = d.slide("Bugungi baza: onlayn do'kon buyurtmalari",
                notes="1-blokni chatga tashlang (3 987 belgi). Chat qabul qilmasa — BBB'dagi Umumiy qaydlar (Shared notes).")
    table(s, 0.6, 1.4, 7.25, [["Ustun", "Nima", "Misol"],
                              ["`buyurtma_id`", "buyurtma raqami (PK)", "1 … 30"],
                              ["`mijoz`", "kim buyurtma berdi", "Aziz K."],
                              ["`shahar`", "qayerga", "Toshkent, Farg'ona"],
                              ["`mahsulot`, `kategoriya`", "nima oldi", "iPhone 15, Telefon"],
                              ["`narx`, `soni`", "bittasining narxi (so'm), nechta", f"{f(11900000)}, 1"],
                              ["`tolov`", "qanday to'ladi", "Click, Payme, Naqd"],
                              ["`holat`", "buyurtma qayerda", "yetkazildi, kutilmoqda, bekor"],
                              ["`sana`", "qachon", "2026-11-11"],
                              ["`promokod`", "chegirma kodi, ko'pincha bo'sh", "YANGI10, SALE11, NULL"]],
          [2.35, 2.55, 2.35], size=14, row_h=0.47, aligns="lll")
    box(s, 8.15, 1.4, 4.6, 3.6, ["**Birga qilamiz**",
                                 "1. pgAdmin → Databases → Create → `familiya_dokon`",
                                 "2. Tools → **Query Tool**",
                                 "3. Chatdagi 1-blokni joylang → **F5**",
                                 "4. Pastda: `INSERT 0 30`",
                                 "5. `SELECT * FROM buyurtma;` → 30 qator"],
        fill=PALE, border=None, size=16, align="left", anchor="top", margin=0.22, space=7)
    text(s, 8.15, 5.15, 4.6, 1.4, ["Alohida baza — uy vazifasidagi jadvallaringizga tegmaydi.",
                                   "onecompiler'da: 1-blok tepada, so'rov pastida, Run.",
                                   "Ismlar o'ylab topilgan, narxlar taxminiy."], size=13, color=GRAY, space=3)

    # 6 — SELECT va FROM
    s = d.slide("Birinchi savollar: SELECT va FROM")
    code(s, 0.6, 1.45, 5.2, 0.5, ["SELECT * FROM buyurtma;"], size=15)
    text(s, 6.1, 1.45, 6.65, 0.5, ["30 qator, 11 ustun. `*` — hamma ustun."], size=17, anchor="middle")
    code(s, 0.6, 2.2, 5.2, 1.0, ["SELECT mahsulot, narx, soni,", "       narx * soni AS summa", "FROM buyurtma;"],
         size=15)
    table(s, 6.1, 2.2, 6.65, [["mahsulot", "narx", "soni", "summa"],
                              ["Redmi Note 13", f(2650000), "1", f(2650000)],
                              ["Sariq devni minib", f(55000), "1", f(55000)],
                              ["Qishki kurtka", f(690000), "1", f(690000)],
                              ["Philips dazmol", f(500000), "1", f(500000)],
                              ["Guruch Lazer 5 kg", f(95000), "2", f(190000)]],
          [2.6, 1.45, 0.85, 1.75], size=14, row_h=0.36, aligns="lrrr")
    caption(s, 6.1, 4.4, 6.65, "… jami 30 qator. `summa` bazada saqlanmaydi — har safar hisoblanadi.")
    code(s, 0.6, 4.95, 5.2, 0.75, ["SELECT DISTINCT shahar", "FROM buyurtma;"], size=15)
    text(s, 6.1, 4.95, 6.65, 0.8, ["6 qator: Toshkent, Samarqand, Farg'ona, Andijon, Namangan, Buxoro — "
                                   "30 ta qatordan, takrorlarsiz."], size=16)
    box(s, 0.6, 5.95, 12.15, 0.6, ["`AS` — natijadagi ustunga nom beradi.   `DISTINCT` — bir xil qatorlarni bittaga "
                                   "qisqartiradi."], fill=PALE, border=None, size=16, align="left", margin=0.22)

    # 7 — WHERE
    s = d.slide("WHERE — qaysi qatorlar?")
    code(s, 0.6, 1.45, 6.0, 1.0, ["SELECT buyurtma_id, mijoz, mahsulot, narx", "FROM buyurtma",
                                  ("WHERE shahar = 'Samarqand';", NAVY)], size=15)
    table(s, 0.6, 2.6, 6.0, [["id", "mijoz", "mahsulot", "narx"],
                             ["2", "Jasur T.", "Sariq devni minib", f(55000)],
                             ["10", "Shahzoda A.", "Samsung Galaxy A15", f(2190000)],
                             ["13", "Jasur T.", "Lenovo noutbuk", f(7400000)],
                             ["22", "Jasur T.", "Logitech sichqoncha", f(120000)],
                             ["29", "Shahzoda A.", "Shapka", f(79000)]],
          [0.55, 1.5, 2.45, 1.5], size=14, row_h=0.37, aligns="cllr")
    table(s, 7.0, 1.45, 5.75, [["Belgi", "Ma'nosi"], ["`=`", "teng"], ["`<>` yoki `!=`", "teng emas"],
                               ["`>`   `<`", "katta, kichik"], ["`>=`   `<=`", "katta yoki teng, kichik yoki teng"]],
          [1.75, 4.0], size=15, row_h=0.4, aligns="ll")
    code(s, 7.0, 3.6, 5.75, 0.45, ["WHERE narx >= 5000000"], size=15)
    caption(s, 7.0, 4.08, 5.75, "5 ta: iPhone 15, Galaxy S24, noutbuk, kir yuvish mashinasi, muzlatkich", size=13,
            color=DARK)
    code(s, 7.0, 4.55, 5.75, 0.45, ["WHERE sana = '2026-11-11'"], size=15)
    caption(s, 7.0, 5.03, 5.75, "5 ta — 11.11 chegirmalar kuni, hammasida SALE11", size=13, color=DARK)
    box(s, 0.6, 5.6, 12.15, 0.9, ["Matn va sana — 'bittalik qo'shtirnoqda', son — qo'shtirnoqsiz. "
                                  "Apostrof ikki marta yoziladi: `'Farg''ona'`."],
        fill=PALE, border=None, size=17, align="left", margin=0.25)

    # 8 — AND, OR, NOT
    s = d.slide("AND, OR, NOT")
    table(s, 0.6, 1.45, 12.15, [["", "Ma'nosi", "Misol", "Natija"],
                                ["AND", "ikkala shart ham", "`shahar = 'Toshkent' AND tolov = 'Click'`", "5 ta"],
                                ["OR", "kamida bittasi", "`kategoriya = 'Kitob' OR kategoriya = 'Telefon'`", "11 ta"],
                                ["NOT", "teskarisi", "`NOT holat = 'bekor'`  (yoki  `holat <> 'bekor'`)", "27 ta"]],
          [0.9, 2.1, 7.85, 1.3], size=16, row_h=0.6, aligns="lllr", bold_first_col=True)
    text(s, 0.6, 4.05, 12.15, 0.45, ["Hayotdan: kuryer kechikkan buyurtmalar — operator ularga qo'ng'iroq qiladi"],
         size=17, bold=True, color=NAVY)
    code(s, 0.6, 4.5, 6.9, 1.0, ["SELECT buyurtma_id, mijoz, mahsulot, sana", "FROM buyurtma",
                                 ("WHERE holat = 'kutilmoqda' AND sana <= '2026-12-08';", NAVY)], size=14)
    table(s, 7.8, 4.5, 4.95, [["id", "mijoz", "sana"], ["24", "Dilnoza R.", "2026-12-06"],
                              ["25", "Otabek M.", "2026-12-07"], ["26", "Malika N.", "2026-12-08"]],
          [0.7, 2.05, 2.2], size=14, row_h=0.36, aligns="cll")
    caption(s, 0.6, 6.0, 12.15, "Kundalik gapda ham shunday: \"arzon VA sifatli\" — ikkalasi ham, "
                                "\"Click YOKI Payme\" — qaysi biri bo'lsa ham.", size=15)

    # 9 — LeetCode 1757
    s = d.slide("LeetCode 1757: birinchi masalani birga yechamiz",
                notes="Javob: SELECT product_id FROM products WHERE low_fats = 'Y' AND recyclable = 'Y'; → 1, 3. "
                      "Bir talabaning javobini pgAdmin'da bajaring (L-blok jadvallari oldindan yaratilgan).")
    text(s, 0.6, 1.45, 6.0, 2.9, [
        "**Products** jadvali:",
        "- `product_id` — mahsulot (PK)",
        "- `low_fats` — kam yog'limi: 'Y' ha, 'N' yo'q",
        "- `recyclable` — qayta ishlanadimi: 'Y' / 'N'",
        ("**Topish:** ham kam yog'li, ham qayta ishlanadigan mahsulotlarning id'si.", {"space": 14})],
         size=18, space=6)
    table(s, 7.0, 1.45, 5.75, [["product_id", "low_fats", "recyclable"], ["0", "Y", "N"], ["1", "Y", "Y"],
                               ["2", "N", "Y"], ["3", "Y", "Y"], ["4", "N", "N"]],
          [2.0, 1.85, 1.9], size=15, row_h=0.4, aligns="ccc")
    text(s, 7.0, 4.0, 5.75, 0.45, ["Kutilgan natija: **1** va **3**"], size=17)
    box(s, 0.6, 4.7, 12.15, 0.85, ["Chatga yozing: `SELECT … FROM products WHERE …;`  — 1 daqiqa"],
        fill=PALE, border=None, size=19, align="left", margin=0.25)
    text(s, 0.6, 5.75, 12.15, 0.8, ["leetcode.com → Study Plan → **SQL 50**. Birinchi bo'lim \"Select\": "
                                    "1757, 584, 595 (1-amaliyda yechganmiz), 1148, 1683."], size=15, color=GRAY)

    # 10 — so'rovnoma 1
    code_poll(d, "So'rovnoma 1",
              "Savol: Toshkent yoki Samarqanddan kelgan, 1 mln so'mdan qimmat buyurtmalar. Qaysi so'rov to'g'ri?",
              ["A) `WHERE shahar = 'Toshkent' OR shahar = 'Samarqand' AND narx > 1000000`",
               "B) `WHERE shahar = 'Toshkent' AND shahar = 'Samarqand' AND narx > 1000000`",
               "C) `WHERE (shahar = 'Toshkent' OR shahar = 'Samarqand') AND narx > 1000000`",
               "D) Uchalasi bir xil natija beradi"],
              notes="Javob: C. A — 11 qator (Toshkentning hammasi), B — 0 qator, C — 5 qator. Keyin 5-blokni bajaring.")

    # 11 — qavs
    s = d.slide("Qavs muhim: AND OR'dan oldin bajariladi")
    text(s, 0.6, 1.4, 6.3, 0.4, ["**A — qavssiz: 11 qator**"], size=17, color=NAVY)
    table(s, 0.6, 1.85, 6.3, [["id", "shahar", "mahsulot", "narx"],
                              ["1", "Toshkent", "Redmi Note 13", f(2650000)],
                              ["4", "Toshkent", "Philips dazmol", f(500000)],
                              ["9", "Toshkent", "JBL quloqchin", f(690000)],
                              ["14", "Toshkent", "Paypoq (5 juft)", f(45000)],
                              ["18", "Toshkent", "SQL asoslari", f(120000)]],
          [0.55, 1.4, 2.75, 1.6], size=14, row_h=0.36, aligns="cllr")
    caption(s, 0.6, 4.05, 6.3, "… yana 6 ta. 45 000 so'mlik paypoq — 1 mln dan qimmatmi?", color=DARK)
    text(s, 7.2, 1.4, 5.55, 0.4, ["**C — qavs bilan: 5 qator**"], size=17, color=NAVY)
    table(s, 7.2, 1.85, 5.55, [["id", "shahar", "mahsulot", "narx"],
                               ["1", "Toshkent", "Redmi Note 13", f(2650000)],
                               ["6", "Toshkent", "iPhone 15", f(11900000)],
                               ["10", "Samarqand", "Galaxy A15", f(2190000)],
                               ["13", "Samarqand", "Lenovo noutbuk", f(7400000)],
                               ["20", "Toshkent", "Galaxy S24", f(9800000)]],
          [0.55, 1.35, 2.0, 1.65], size=14, row_h=0.36, aligns="cllr")
    box(s, 0.6, 4.55, 12.15, 1.95, [
        "Matematikadagidek: 2 + 3 × 4 = 14, 20 emas — avval ko'paytirish. SQL'da **AND — ko'paytirish, OR — qo'shish**.",
        "A aslida shunday o'qiladi: `shahar = 'Toshkent' OR (shahar = 'Samarqand' AND narx > 1000000)`.",
        "B — 0 qator: bitta buyurtma bir vaqtda ikki shaharga bormaydi.",
        "**Qoida:** AND va OR aralashsa — qavs qo'ying. Yoki: `shahar IN ('Toshkent', 'Samarqand') AND narx > 1000000`."],
        fill=PALE, border=None, size=16, align="left", anchor="top", margin=0.25, space=6)

    # 12 — IN va BETWEEN
    s = d.slide("IN va BETWEEN")
    text(s, 0.6, 1.4, 5.9, 0.4, ["**IN** — ro'yxatdagi qiymatlardan biri"], size=18, color=NAVY)
    code(s, 0.6, 1.85, 5.9, 1.25, ["SELECT buyurtma_id, mijoz, shahar", "FROM buyurtma",
                                   ("WHERE shahar IN ('Andijon', 'Namangan',", NAVY),
                                   ("                 'Farg''ona');", NAVY)], size=14)
    text(s, 0.6, 3.25, 5.9, 2.0, ["- Vodiydan — **13 ta** buyurtma.",
                                  "- `IN (...)` — bir nechta OR'ning qisqa yozilishi.",
                                  "- Teskarisi: `NOT IN ('Toshkent')` — viloyatlar."], size=16, space=6)
    text(s, 6.85, 1.4, 5.9, 0.4, ["**BETWEEN** — oraliq, chegaralar ham kiradi"], size=18, color=NAVY)
    code(s, 6.85, 1.85, 5.9, 1.0, ["SELECT buyurtma_id, mahsulot, narx", "FROM buyurtma",
                                   ("WHERE narx BETWEEN 100000 AND 500000;", NAVY)], size=14)
    table(s, 6.85, 3.0, 5.9, [["id", "mahsulot", "narx"],
                              ["4", "Philips dazmol", f(500000)],
                              ["12", "Asal 1 kg", f(140000)],
                              ["18", "SQL asoslari", f(120000)],
                              ["22", "Logitech sichqoncha", f(120000)],
                              ["25", "Xiaomi powerbank", f(260000)],
                              ["28", "Elektr choynak", f(189000)]],
          [0.6, 3.45, 1.85], size=14, row_h=0.34, aligns="clr")
    box(s, 0.6, 5.55, 12.15, 0.95, ["500 000 so'mlik dazmol ham chiqdi — chegara kiradi.",
                                    "Sana bilan ham: `sana BETWEEN '2026-11-01' AND '2026-11-30'` → noyabrda **18 ta** "
                                    "buyurtma."],
        fill=PALE, border=None, size=16, align="left", margin=0.25, space=2)

    # 13 — LIKE
    s = d.slide("LIKE — matn ichidan qidirish")
    table(s, 0.6, 1.45, 6.0, [["Shablon", "Ma'nosi", "Topadi"],
                              ["`'Samsung%'`", "Samsung bilan boshlanadi", "Samsung Galaxy A15"],
                              ["`'%kg'`", "kg bilan tugaydi", "Asal 1 kg"],
                              ["`'%Galaxy%'`", "ichida Galaxy bor", "Samsung Galaxy S24"],
                              ["`'Shap_a'`", "_ — aynan bitta belgi", "Shapka"]],
          [1.55, 2.4, 2.05], size=14, row_h=0.45, aligns="lll")
    text(s, 0.6, 3.85, 6.0, 0.8, ["`%` — istalgancha belgi (birorta ham bo'lmasligi mumkin), `_` — bitta belgi."],
         size=15, color=GRAY)
    code(s, 7.0, 1.45, 5.75, 1.0, ["SELECT buyurtma_id, mahsulot, kategoriya", "FROM buyurtma",
                                   ("WHERE mahsulot LIKE 'Samsung%';", NAVY)], size=14)
    table(s, 7.0, 2.6, 5.75, [["id", "mahsulot", "kategoriya"],
                              ["10", "Samsung Galaxy A15", "Telefon"],
                              ["16", "Samsung kir yuvish mashinasi", "Maishiy texnika"],
                              ["20", "Samsung Galaxy S24", "Telefon"],
                              ["26", "Samsung Galaxy A15", "Telefon"]],
          [0.55, 3.15, 2.05], size=13, row_h=0.33, aligns="cll")
    text(s, 7.0, 4.4, 5.75, 0.9, ["Telefon qidirdik — kir yuvish mashinasi ham chiqdi: LIKE so'zni ko'radi, "
                                  "ma'noni emas. Faqat telefonlar: `AND kategoriya = 'Telefon'` → 3 ta."],
         size=14)
    box(s, 0.6, 5.35, 12.15, 1.15, ["PostgreSQL'da LIKE katta-kichik harfni farqlaydi: `LIKE 'samsung%'` → **0 qator**. "
                                    "`ILIKE 'samsung%'` → 4 qator.",
                                    "MySQL'da oddiy LIKE ham farqlamaydi."],
        fill=PALE, border=None, size=16, align="left", margin=0.25, space=4)

    # 14 — so'rovnoma 2
    code_poll(d, "So'rovnoma 2", "21 ta buyurtmada promokod yo'q (NULL). Bu so'rov nechta qator qaytaradi?",
              ["A) 21 ta", "B) 0 ta", "C) 30 ta", "D) Xato beradi"],
              sql="SELECT * FROM buyurtma WHERE promokod = NULL;",
              notes="Javob: B — 0 qator, xato ham bermaydi. Keyin 7-blokni bajaring.")

    # 15 — NULL
    s = d.slide("NULL — \"qiymat yo'q, noma'lum\"")
    text(s, 0.6, 1.45, 6.4, 3.8, [
        "- NULL — **0 ham emas, bo'sh matn ('') ham emas**. Bu — \"bilmayman\".",
        "- Jurnaldagi bo'sh katak: 0 ball olgan talaba va hali baholanmagan talaba — boshqa-boshqa narsa.",
        "- NULL bilan har qanday taqqoslash (`=`, `<>`, `>`) \"noma'lum\" beradi. WHERE esa faqat \"ha\" "
        "bo'lgan qatorlarni o'tkazadi."], size=18, space=12)
    table(s, 7.3, 1.45, 5.45, [["Shart", "Natija"], ["`promokod = NULL`", "0 qator, xato ham yo'q"],
                               ["`promokod IS NULL`", "21 ta"], ["`promokod IS NOT NULL`", "9 ta"]],
          [2.9, 2.55], size=15, row_h=0.5, aligns="ll")
    code(s, 7.3, 3.8, 5.45, 0.5, ["SELECT NULL = NULL;"], size=15)
    text(s, 7.3, 4.4, 5.45, 0.8, ["Natija: `[null]`. Ikki \"bilmayman\" teng ekanini ham baza bilmaydi."],
         size=15, color=GRAY)
    box(s, 0.6, 5.4, 12.15, 1.0, ["NULL faqat **IS NULL** va **IS NOT NULL** bilan tekshiriladi. "
                                  "`= NULL` hech qachon ishlamaydi."],
        fill=PALE, border=None, size=19, align="left", margin=0.25)

    # 16 — NULL tuzog'i
    s = d.slide("NULL tuzog'i")
    box(s, 0.6, 1.4, 12.15, 0.65, ["Savol: **YANGI10 promokodi ishlatilmagan buyurtmalar.** Kutamiz: 30 − 4 = 26 ta."],
        fill=PALE, border=None, size=18, align="left", margin=0.25)
    code(s, 0.6, 2.25, 5.9, 1.0, ["SELECT buyurtma_id, mijoz, promokod", "FROM buyurtma",
                                  ("WHERE promokod <> 'YANGI10';", NAVY)], size=14)
    table(s, 0.6, 3.4, 5.9, [["id", "mijoz", "promokod"], ["6", "Sardor B.", "SALE11"], ["7", "Nodira S.", "SALE11"],
                             ["8", "Kamola H.", "SALE11"], ["9", "Aziz K.", "SALE11"], ["10", "Shahzoda A.", "SALE11"]],
          [0.7, 2.9, 2.3], size=14, row_h=0.34, aligns="cll")
    caption(s, 0.6, 5.5, 5.9, "Atigi 5 ta! 21 ta promokodsiz buyurtma qayerda?", color=RED)
    text(s, 6.9, 2.25, 5.85, 1.3, ["`NULL <> 'YANGI10'` — \"noma'lum\", shuning uchun promokodsiz qator chiqmaydi.",
                                   "To'g'risi:"], size=17, space=8)
    code(s, 6.9, 3.6, 5.85, 0.75, ["WHERE promokod <> 'YANGI10'", "   OR promokod IS NULL;"], size=15)
    text(s, 6.9, 4.5, 5.85, 0.5, ["→ **26 ta**, kutganimizdek."], size=17)
    text(s, 6.9, 5.2, 5.85, 1.3, ["Hayotda: \"Toshkentdan bo'lmagan mijozlar\" desangiz, shahri yozilmagan "
                                  "mijozlar ham ro'yxatdan tushib qoladi."], size=15, color=GRAY)

    # 17 — LeetCode 584
    s = d.slide("LeetCode 584: kimni kim taklif qilgan",
                notes="Ko'pchilik `WHERE referee_id <> 2` yozadi — faqat Zack chiqadi. To'g'risi: "
                      "WHERE referee_id <> 2 OR referee_id IS NULL → Will, Jane, Bill, Zack.")
    text(s, 0.6, 1.45, 6.3, 3.3, [
        "\"Do'stingizni taklif qiling — bonus oling\" — ko'p ilovalarda bor.",
        "**Customer** jadvali: `id`, `name`, `referee_id` — shu mijozni kim taklif qilgan.",
        "**Topish:** 2-mijoz taklif **qilmagan** mijozlarning ismlari — boshqa birov taklif qilganlar va "
        "hech kim taklif qilmaganlar."], size=18, space=12)
    table(s, 7.2, 1.45, 5.55, [["id", "name", "referee_id"], ["1", "Will", "null"], ["2", "Jane", "null"],
                               ["3", "Alex", "2"], ["4", "Bill", "null"], ["5", "Zack", "1"], ["6", "Mark", "2"]],
          [1.0, 2.2, 2.35], size=15, row_h=0.4, aligns="clc")
    text(s, 7.2, 4.4, 5.55, 0.45, ["Kutilgan natija: **Will, Jane, Bill, Zack**"], size=17)
    box(s, 0.6, 5.1, 12.15, 0.8, ["Chatga yozing — 2 daqiqa. Oldingi slaydni eslang."],
        fill=PALE, border=None, size=19, align="left", margin=0.25)
    caption(s, 0.6, 6.1, 12.15, "leetcode.com/problems/find-customer-referee · SQL 50, \"Select\" bo'limi", size=14)

    # 18 — ORDER BY va LIMIT
    s = d.slide("ORDER BY va LIMIT — tartib va \"top\"")
    code(s, 0.6, 1.45, 5.9, 1.65, ["SELECT buyurtma_id, mahsulot, narx", "FROM buyurtma",
                                   "WHERE holat = 'yetkazildi'", ("ORDER BY narx DESC", NAVY), ("LIMIT 3;", NAVY)],
         size=15)
    table(s, 0.6, 3.25, 5.9, [["id", "mahsulot", "narx"], ["6", "iPhone 15", f(11900000)],
                              ["13", "Lenovo noutbuk", f(7400000)], ["16", "Samsung kir yuvish mashinasi", f(6200000)]],
          [0.6, 3.6, 1.7], size=14, row_h=0.38, aligns="clr")
    caption(s, 0.6, 4.85, 5.9, "Eng qimmat 3 ta yetkazilgan buyurtma", color=DARK)
    text(s, 6.9, 1.45, 5.85, 3.9, [
        "- `ASC` — o'sish tartibi (odatiy, yozmasa ham bo'ladi), `DESC` — kamayish.",
        "- Ikki ustun: `ORDER BY shahar, narx DESC` — avval shahar A–Z, bitta shahar ichida qimmatidan arzoniga.",
        "- Saytdagi \"Avval qimmatlari\" — `ORDER BY narx DESC`, \"Top-10\" — `LIMIT 10`.",
        "- ORDER BY yozilmasa, tartib kafolatlanmaydi."], size=17, space=10)
    box(s, 0.6, 5.45, 12.15, 1.0, ["`LIMIT` doim oxirida turadi: avval saralanadi, keyin kesiladi. Aks holda "
                                   "\"eng qimmat 3 ta\" emas, \"tasodifiy 3 ta\" chiqadi."],
        fill=PALE, border=None, size=17, align="left", margin=0.25)

    # 19 — LeetCode 620
    s = d.slide("LeetCode 620: zerikarli bo'lmagan filmlar",
                notes="Javob: SELECT * FROM cinema WHERE id % 2 = 1 AND description <> 'boring' ORDER BY rating DESC; "
                      "→ 5 House card 9.1, 1 War 8.9.")
    text(s, 0.6, 1.45, 5.6, 3.2, [
        "**Cinema** jadvali: `id`, `movie`, `description` (tavsif), `rating` (reyting).",
        "**Topish:** id'si toq va tavsifi 'boring' bo'lmagan filmlar, reytingi yuqoridan pastga.",
        ("Maslahat: toq sonni 2 ga bo'lsak, qoldiq 1 — `id % 2 = 1`.", {"color": GRAY, "size": 16})],
         size=18, space=12)
    table(s, 6.5, 1.45, 6.25, [["id", "movie", "description", "rating"], ["1", "War", "great 3D", "8.9"],
                               ["2", "Science", "fiction", "8.5"], ["3", "irish", "boring", "6.2"],
                               ["4", "Ice song", "Fantacy", "8.6"], ["5", "House card", "Interesting", "9.1"]],
          [0.6, 1.9, 2.3, 1.45], size=15, row_h=0.4, aligns="cllr")
    text(s, 6.5, 4.0, 6.25, 0.8, ["Kutilgan natija: **5** House card 9.1, keyin **1** War 8.9"], size=16)
    box(s, 0.6, 5.0, 12.15, 0.8, ["Chatga yozing — 2 daqiqa: WHERE'da ikki shart, oxirida ORDER BY."],
        fill=PALE, border=None, size=19, align="left", margin=0.25)
    caption(s, 0.6, 6.0, 12.15, "leetcode.com/problems/not-boring-movies", size=14)

    # 20 — agregat
    s = d.slide("Agregat funksiyalar: 30 qator → 1 qator")
    code(s, 0.6, 1.45, 6.9, 1.85, ["SELECT COUNT(*)          AS jami,", "       SUM(narx * soni)  AS savdo,",
                                   "       ROUND(AVG(narx))  AS ortacha_narx,", "       MIN(narx)         AS eng_arzon,",
                                   "       MAX(narx)         AS eng_qimmat", "FROM buyurtma;"], size=14)
    table(s, 0.6, 3.45, 6.9, [["jami", "savdo", "ortacha_narx", "eng_arzon", "eng_qimmat"],
                              ["30", f(56104000), f(1860367), f(32000), f(11900000)]],
          [0.8, 1.65, 1.6, 1.25, 1.6], size=14, row_h=0.42, aligns="rrrrr")
    table(s, 7.85, 1.45, 4.9, [["Funksiya", "Nima beradi"], ["`COUNT`", "nechta"], ["`SUM`", "yig'indi"],
                               ["`AVG`", "o'rtacha"], ["`MIN`, `MAX`", "eng kichik, eng katta"]],
          [1.7, 3.2], size=15, row_h=0.4, aligns="ll")
    table(s, 7.85, 3.6, 4.9, [["", "natija"], ["`COUNT(*)`", "30"], ["`COUNT(promokod)`", "9 — NULL sanalmaydi"],
                              ["`COUNT(DISTINCT mijoz)`", "12 — har xil mijoz"]],
          [2.5, 2.4], size=13, row_h=0.36, aligns="ll")
    box(s, 0.6, 5.25, 12.15, 1.25, ["O'rtacha narx — 1,86 mln. Lekin 30 tadan **20 tasi 1 mln dan arzon**: bitta iPhone "
                                    "o'rtachani tortib ketdi. \"O'rtacha maosh\" ham shunday aldaydi — xonaga bitta "
                                    "millioner kirsa, hamma birdan \"boyib\" qoladi."],
        fill=PALE, border=None, size=17, align="left", margin=0.25)

    # 21 — GROUP BY
    s = d.slide("GROUP BY: Click mi, Payme mi?")
    box(s, 0.6, 1.9, 2.3, 1.2, ["**buyurtma**", "30 qator"], fill=PALE, border=BLUE, size=16, bw=1.25)
    piles = [("Click", "11 ta"), ("Payme", "11 ta"), ("Naqd", "8 ta")]
    for i, (nm, cnt) in enumerate(piles):
        y = 1.45 + i * 0.85
        box(s, 3.75, y, 2.0, 0.65, [f"**{nm}** — {cnt}"], fill=WHITE, border=BLUE, size=15, bw=1.25)
        line(s, 2.9, 2.5, 3.75, y + 0.33, color=BLUE, width=1.25, end_arrow=True)
    text(s, 0.6, 4.1, 5.2, 0.9, ["GROUP BY qatorlarni uyumlarga ajratadi, keyin har uyumni alohida sanaydi."],
         size=15, color=GRAY)
    code(s, 6.15, 1.45, 6.6, 1.95, ["SELECT tolov,", "       COUNT(*)         AS buyurtmalar,",
                                    "       SUM(narx * soni) AS summa", "FROM buyurtma", ("GROUP BY tolov", NAVY),
                                    "ORDER BY summa DESC;"], size=14)
    table(s, 6.15, 3.55, 6.6, [["tolov", "buyurtmalar", "summa"], ["Payme", "11", f(38297000)],
                               ["Click", "11", f(16959000)], ["Naqd", "8", f(848000)]],
          [2.1, 2.1, 2.4], size=15, row_h=0.4, aligns="lrr")
    box(s, 0.6, 5.35, 12.15, 1.15, ["Soni bo'yicha durang — 11 ga 11. Puli bo'yicha Payme ikki barobardan ko'p oldinda. "
                                    "Naqd — mayda xaridlar. **Nimani o'lchasangiz, g'olib shunga qarab o'zgaradi.**"],
        fill=PALE, border=None, size=17, align="left", margin=0.25)

    # 22 — WHERE + GROUP BY
    s = d.slide("Qaysi kategoriya ko'p pul keltirdi?")
    code(s, 0.6, 1.45, 6.3, 1.65, ["SELECT kategoriya, SUM(narx * soni) AS savdo", "FROM buyurtma",
                                   ("WHERE holat = 'yetkazildi'", NAVY), ("GROUP BY kategoriya", NAVY),
                                   "ORDER BY savdo DESC;"], size=14)
    table(s, 0.6, 3.25, 6.3, [["kategoriya", "savdo"], ["Telefon", f(18190000)], ["Maishiy texnika", f(13250000)],
                              ["Elektronika", f(7520000)], ["Kiyim", f(2094000)], ["Oziq-ovqat", f(426000)],
                              ["Kitob", f(329000)]],
          [3.5, 2.8], size=14, row_h=0.33, aligns="lr")
    text(s, 7.3, 1.4, 5.45, 0.4, ["**Qaysi shahar ko'p buyurtma beradi?**"], size=16, color=NAVY)
    code(s, 7.3, 1.85, 5.45, 1.25, ["SELECT shahar, COUNT(*) AS buyurtmalar", "FROM buyurtma", "GROUP BY shahar",
                                    "ORDER BY buyurtmalar DESC, shahar;"], size=14)
    table(s, 7.3, 3.25, 5.45, [["shahar", "buyurtmalar"], ["Toshkent", "9"], ["Farg'ona", "5"], ["Samarqand", "5"],
                               ["Andijon", "4"], ["Namangan", "4"], ["Buxoro", "3"]],
          [3.2, 2.25], size=14, row_h=0.33, aligns="lr")
    box(s, 0.6, 5.75, 12.15, 0.75, ["Tartib: avval WHERE bekor va kutilayotgan buyurtmalarni chiqarib tashlaydi, "
                                    "keyin GROUP BY qolganlarini uyumlaydi."],
        fill=PALE, border=None, size=16, align="left", margin=0.25)

    # 23 — GROUP BY xatosi
    s = d.slide("Ataylab xato: GROUP BY qoidasi")
    code(s, 0.6, 1.45, 5.6, 1.0, ["SELECT shahar, mahsulot, COUNT(*)", "FROM buyurtma", "GROUP BY shahar;"], size=16)
    code(s, 6.5, 1.45, 6.25, 1.0, [("ERROR: column \"buyurtma.mahsulot\" must", RED),
                                   ("appear in the GROUP BY clause or be used", RED),
                                   ("in an aggregate function", RED)], size=14)
    text(s, 0.6, 2.8, 12.15, 1.6, [
        "Toshkent uyumida 9 ta buyurtma — 9 xil mahsulot. Natijada Toshkentga **bitta** qator tegadi: "
        "qaysi mahsulotni yozay? Baza taxmin qilmaydi, xato beradi.",
        "Tarjimasi: \"mahsulot ustuni GROUP BY'da bo'lishi yoki agregat funksiya ichida ishlatilishi kerak\"."],
         size=18, space=10)
    box(s, 0.6, 4.55, 12.15, 0.9, ["**Qoida:** SELECT'dagi har bir ustun yo GROUP BY'da turadi, yo agregat ichida "
                                   "(COUNT, SUM, AVG, MIN, MAX)."],
        fill=PALE, border=None, size=19, align="left", margin=0.25)
    text(s, 0.6, 5.65, 12.15, 0.8, ["Tuzatish: `GROUP BY shahar, mahsulot` — har shahar va mahsulot jufti alohida; "
                                    "yoki `mahsulot` ni SELECT'dan olib tashlang."], size=16, color=GRAY)

    # 24 — HAVING
    s = d.slide("HAVING — guruhlardan tanlash")
    text(s, 0.6, 1.4, 6.1, 0.45, ["**Doimiy mijozlar (3+ buyurtma) — keshbek beramiz**"], size=17, color=NAVY)
    code(s, 0.6, 1.9, 6.1, 1.65, ["SELECT mijoz, COUNT(*) AS buyurtmalar", "FROM buyurtma", "GROUP BY mijoz",
                                  ("HAVING COUNT(*) >= 3", NAVY), "ORDER BY buyurtmalar DESC, mijoz;"], size=14)
    table(s, 0.6, 3.7, 6.1, [["mijoz", "buyurtmalar"], ["Aziz K.", "4"], ["Dilnoza R.", "3"], ["Jasur T.", "3"],
                             ["Kamola H.", "3"], ["Madina Y.", "3"]],
          [3.6, 2.5], size=14, row_h=0.31, aligns="lr")
    table(s, 7.05, 1.45, 5.7, [["", "WHERE", "HAVING"], ["Nimani tanlaydi", "qatorlarni", "guruhlarni"],
                               ["Qachon", "guruhlashdan oldin", "guruhlashdan keyin"],
                               ["COUNT, SUM ichida", "bo'lmaydi", "bo'ladi"]],
          [2.0, 1.85, 1.85], size=14, row_h=0.45, aligns="lll", bold_first_col=True)
    code(s, 7.05, 3.45, 5.7, 0.95, ["WHERE COUNT(*) >= 3   -- xato", ("ERROR: aggregate functions are", RED),
                                    ("not allowed in WHERE", RED)], size=13)
    box(s, 7.05, 4.6, 5.7, 1.35, ["Bozorda: chirigan olmani savatga solmaysiz — **WHERE** (har bir olmaga qaraysiz). "
                                  "Savatlarni tortib, 5 kg dan og'irini olasiz — **HAVING** (savatga qaraysiz)."],
        fill=PALE, border=None, size=15, align="left", margin=0.2)

    # 25 — so'rovnoma 3
    poll(d, "So'rovnoma 3",
         "Har shahar bo'yicha savdo hisoblandi. Faqat savdosi 5 mln so'mdan oshgan shaharlarni qoldirish uchun "
         "shart qayerga yoziladi?",
         ["A) WHERE", "B) ORDER BY", "C) GROUP BY", "D) HAVING"], HINT,
         notes="Javob: D. Guruhning yig'indisi bo'yicha shart — HAVING. Keyingi slaydda shu so'rov.")

    # 26 — hammasi bitta so'rovda
    s = d.slide("Hammasi bitta so'rovda")
    box(s, 0.6, 1.4, 12.15, 0.65, ["Savol: **yetkazilgan buyurtmalar bo'yicha savdosi 5 mln so'mdan oshgan shaharlar, "
                                   "kattasidan boshlab**"], fill=PALE, border=None, size=18, align="left", margin=0.25)
    table(s, 0.6, 2.25, 7.3, [["Bajariladi", "Yoziladi"],
                              ["5", "`SELECT shahar, COUNT(*) AS buyurtmalar,`"],
                              ["", "`       SUM(narx * soni) AS savdo`"],
                              ["1", "`FROM buyurtma`"], ["2", "`WHERE holat = 'yetkazildi'`"],
                              ["3", "`GROUP BY shahar`"], ["4", "`HAVING SUM(narx * soni) > 5000000`"],
                              ["6", "`ORDER BY savdo DESC;`"]],
          [1.35, 5.95], size=15, row_h=0.43, aligns="cl")
    table(s, 8.25, 2.25, 4.5, [["shahar", "buyurtmalar", "savdo"], ["Toshkent", "5", f(15260000)],
                               ["Samarqand", "5", f(9844000)], ["Farg'ona", "3", f(6979000)],
                               ["Buxoro", "3", f(6061000)]],
          [1.6, 1.3, 1.6], size=14, row_h=0.4, aligns="lrr")
    caption(s, 8.25, 4.35, 4.5, "Buxoro ro'yxatga bitta muzlatkich bilan kirdi.", size=13, color=DARK)
    box(s, 0.6, 5.35, 12.15, 1.15, [
        "Baza so'rovni yozilgan tartibda emas, **FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT** "
        "tartibida bajaradi. Shuning uchun WHERE `summa` degan nomni hali bilmaydi "
        "(`column \"summa\" does not exist`), ORDER BY esa biladi."],
        fill=PALE, border=None, size=16, align="left", margin=0.25)

    # 27 — LeetCode mustaqil
    s = d.slide("LeetCode: endi o'zingiz",
                notes="Javoblar keyingi slaydda. Maslahat: uchalasi ham GROUP BY; B da HAVING, C da COUNT(DISTINCT ...).")
    cols = [("A)  1729. Find Followers Count",
             "Har foydalanuvchining obunachilari soni, `user_id` bo'yicha tartiblab.",
             [["user_id", "follower_id"], ["0", "1"], ["1", "0"], ["2", "0"], ["2", "1"]],
             "Kutilgan: (0, 1), (1, 1), (2, 2)", "1-amaliyda shu jadvalni chizgan edik."),
            ("B)  596. Classes With at Least 5 Students",
             "Kamida 5 talabasi bor fanlar.",
             [["student", "class"], ["A", "Math"], ["B", "English"], ["C", "Math"], ["D … I", "…"]],
             "Kutilgan: Math", "Jami 9 talaba, Math'da 6 tasi."),
            ("C)  2356. Unique Subjects Taught by Each Teacher",
             "Har o'qituvchi nechta **har xil** fandan dars beradi.",
             [["teacher_id", "subject_id", "dept_id"], ["1", "2", "3"], ["1", "2", "4"], ["1", "3", "3"],
              ["2", "1 … 4", "1"]],
             "Kutilgan: (1, 2), (2, 4)", "1-o'qituvchi 2-fanni ikki bo'limda o'qitadi.")]
    for i, (hdr, q, rows, exp, note) in enumerate(cols):
        x = 0.6 + i * 4.15
        text(s, x, 1.4, 3.85, 0.75, [hdr], size=15, bold=True, color=NAVY, space=0)
        text(s, x, 2.15, 3.85, 0.85, [q], size=14, space=0)
        ncol = len(rows[0])
        table(s, x, 3.0, 3.85, rows, [1.0] * ncol, size=13, row_h=0.32, aligns="c" * ncol)
        text(s, x, 4.8, 3.85, 0.4, [exp], size=14, bold=True, space=0)
        text(s, x, 5.15, 3.85, 0.4, [note], size=12, color=GRAY, space=0)
    box(s, 0.6, 5.75, 12.15, 0.8, ["Chatga: **A – …, B – …, C – …**  (5 daqiqa). Uchalasi ham GROUP BY bilan yechiladi."],
        fill=PALE, border=None, size=18, align="left", margin=0.25)

    # 28 — javoblar
    s = d.slide("Javoblar: bugungi 6 ta masala")
    sols = [("A) 1729", ["SELECT user_id,", "  COUNT(follower_id)", "    AS followers_count", "FROM followers",
                         "GROUP BY user_id", "ORDER BY user_id;"]),
            ("B) 596", ["SELECT class", "FROM courses", "GROUP BY class", "HAVING COUNT(student) >= 5;"]),
            ("C) 2356", ["SELECT teacher_id,", "  COUNT(DISTINCT subject_id)", "    AS cnt", "FROM teacher",
                         "GROUP BY teacher_id;"]),
            ("1757", ["SELECT product_id", "FROM products", "WHERE low_fats = 'Y'", "  AND recyclable = 'Y';"]),
            ("584", ["SELECT name", "FROM customer", "WHERE referee_id <> 2", "   OR referee_id IS NULL;"]),
            ("620", ["SELECT *", "FROM cinema", "WHERE id % 2 = 1", "  AND description <> 'boring'",
                     "ORDER BY rating DESC;"])]
    for i, (hdr, lines_) in enumerate(sols):
        x = 0.6 + (i % 3) * 4.15
        y = 1.4 if i < 3 else 4.15
        text(s, x, y, 3.85, 0.4, [hdr], size=15, bold=True, color=NAVY, space=0)
        code(s, x, y + 0.42, 3.85, 2.05, lines_, size=14)
    line(s, 0.6, 4.02, 12.75, 4.02, color="D9D9D9", width=0.75)

    # 29 — tipik xatolar
    s = d.slide("Tipik xatolar")
    table(s, 0.6, 1.4, 12.15, [["Xato", "Nima bo'ladi", "To'g'risi"],
                               ["`promokod = NULL`", "0 qator, xato ham yo'q", "`promokod IS NULL`"],
                               ["`'Farg'ona'`", "syntax error at or near \"ona\"", "`'Farg''ona'`"],
                               ["`\"Toshkent\"`", "column \"Toshkent\" does not exist", "`'Toshkent'` — bittalik qo'shtirnoq"],
                               ["`A OR B AND C`", "AND avval bajariladi", "`(A OR B) AND C` yoki IN"],
                               ["`promokod <> 'YANGI10'`", "NULL qatorlar tushib qoladi", "`… OR promokod IS NULL`"],
                               ["SELECT'da GROUP BY'da yo'q ustun", "must appear in the GROUP BY clause", "GROUP BY'ga qo'shing yoki olib tashlang"],
                               ["`WHERE COUNT(*) >= 3`", "aggregate functions are not allowed in WHERE", "`HAVING COUNT(*) >= 3`"],
                               ["`WHERE summa > 1000000`", "column \"summa\" does not exist", "`WHERE narx * soni > 1000000`"],
                               ["`LIKE 'samsung%'`", "PostgreSQL'da 0 qator", "`ILIKE` yoki to'g'ri harf"]],
          [3.7, 4.45, 4.0], size=14, row_h=0.5, aligns="lll")

    # 30 — so'rovnoma 4
    poll(d, "So'rovnoma 4 · test uslubida", "SELECT so'rovida bandlar qaysi tartibda yoziladi?",
         ["A) SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY", "B) SELECT, WHERE, FROM, ORDER BY, GROUP BY",
          "C) FROM, WHERE, SELECT, GROUP BY, ORDER BY", "D) SELECT, FROM, GROUP BY, WHERE, HAVING, ORDER BY"], HINT,
         notes="Javob: A. Bajarilish tartibi boshqa (FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY), "
               "lekin savol yozilish tartibi haqida.")

    # 31 — xulosa va uyga
    s = d.slide("Xulosa va uyga vazifa")
    text(s, 0.6, 1.45, 5.9, 4.1, [
        "# **SELECT** — qaysi ustunlar, **FROM** — qaysi jadval, **WHERE** — qaysi qatorlar.",
        "# AND va OR aralashsa — qavs. NULL — faqat **IS NULL** bilan.",
        "# COUNT, SUM, AVG, MIN, MAX — ko'p qatordan bitta javob. **GROUP BY** — har guruhga bittadan.",
        "# **WHERE** qatorlarni, **HAVING** guruhlarni tanlaydi."], size=17, space=12)
    box(s, 6.8, 1.45, 5.95, 4.1, ["**Uyga**", "",
                                  "1. O'z bazangizda (2-amaliydagi jadvallaringiz) **10 ta so'rov**. Har birining "
                                  "ustida o'zbekcha savol: `-- Savol: …`. Ro'yxat — LMS'da.", "",
                                  "2. `familiya_3amaliy.sql` + 4 ta skrinshot.", "",
                                  "3. Xohlasangiz: LeetCode 1148, 1683, 182, 586 — \"Accepted\" skrinshoti."],
        fill=PALE, border=None, size=16, align="left", anchor="top", margin=0.25, space=0)
    box(s, 0.6, 5.75, 12.15, 0.8, ["**Keyingi amaliyot — 15.12, 14:10:** JOIN. Mijozlar, buyurtmalar va mahsulotlar "
                                   "jadvallarini bog'laymiz."],
        fill=WHITE, border=BLUE, size=17, align="left", margin=0.25)
    return d


if __name__ == "__main__":
    out = ROOT / "MB/onlayn/3-amaliy/slaydlar.pptx"
    d = build()
    p = d.save(out)
    if "--no-pdf" not in sys.argv:
        export_pdf(p, p.with_suffix(".pdf"))
    print("ok", p, d.n, "slayd")
