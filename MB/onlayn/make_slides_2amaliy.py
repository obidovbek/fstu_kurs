# -*- coding: utf-8 -*-
"""MB 2-amaliy slaydlari (kurs 19, o'zbekcha): jadvallar, cheklovlar, INSERT/UPDATE/DELETE, ALTER.

Ishga tushirish:  python MB/onlayn/make_slides_2amaliy.py
Natija: MB/onlayn/2-amaliy/slaydlar.pptx + .pdf
Uslub va vositalar: KT/onlayn/pptx_kit.py (oq fon, Calibri, bitta ko'k rang).
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "KT" / "onlayn"))
from pptx_kit import (BLUE, DARK, GRAY, GREEN, NAVY, ORANGE, PALE, RED, WHITE, YELLOW, Deck, box,
                      code, export_pdf, line, poll, table, text)

HINT = "Javobni BBB so'rovnomasida belgilang."


def entity(s, x, y, w, name, cols, size=13):
    box(s, x, y, w, 0.42, [name], fill=NAVY, border=NAVY, size=15, bold=True, color=WHITE)
    h = 0.29 * len(cols) + 0.14
    box(s, x, y + 0.42, w, h, cols, fill=WHITE, border=BLUE, size=size, align="left", anchor="top",
        margin=0.12, space=0)
    return y + 0.42 + h


def build():
    d = Deck("Ma'lumotlar bazasi · 2-amaliy mashg'ulot")

    # 1 — sarlavha
    s = d.slide()
    text(s, 0.9, 1.55, 8, 0.5, ["Ma'lumotlar bazasi"], size=20, color=BLUE)
    text(s, 0.9, 2.05, 8.5, 0.9, ["2-amaliy mashg'ulot"], size=40, bold=True, color=NAVY)
    text(s, 0.9, 3.0, 7.6, 1.3, ["Jadvallar, cheklovlar", "va ma'lumot kiritish"], size=28, space=0)
    line(s, 0.95, 4.5, 7.5, 4.5, color=BLUE, width=2)
    text(s, 0.9, 4.65, 8, 0.5, ["Onlayn dars · 12-dekabr 2026"], size=18, color=GRAY)
    text(s, 8.7, 1.7, 4.0, 0.4, ["talaba"], size=14, bold=True, color=NAVY)
    table(s, 8.7, 2.1, 4.0, [["talaba_id", "familiya", "guruh_id"], ["1", "Karimov", "1"],
                             ["2", "Rahimova", "1"], ["3", "Toshmatov", "2"]],
          [1.3, 1.5, 1.2], size=13, row_h=0.42, aligns="lll")

    # 2 — reja
    s = d.slide("Bugun nima qilamiz")
    text(s, 0.8, 1.55, 11.8, 3.9, [
        "# 1-amaliydagi ER-diagrammadan **haqiqiy jadvallar** quramiz: CREATE TABLE.",
        "# **Cheklovlar** qo'yamiz va baza noto'g'ri ma'lumotni qanday qaytarishini ko'ramiz.",
        "# Ma'lumot kiritamiz, o'zgartiramiz, o'chiramiz: **INSERT, UPDATE, DELETE, ALTER**.",
        "# Oxirida har kim **o'z variantidan** 2 ta jadval yaratadi."], size=24, space=14)
    text(s, 0.8, 5.55, 11.8, 1.1, ["pgAdmin bo'lmasa — onecompiler.com/postgresql (brauzerda ishlaydi).",
                                   "Dars yozib olinmoqda, keyin LMS'da ko'rish mumkin."],
         size=18, color=GRAY, space=4)

    # 3 — so'rovnoma 0
    poll(d, "So'rovnoma", "ER-diagrammadagi mohiyat (masalan, Talaba) bazada nimaga aylanadi?",
         ["A) Ustunga", "B) Jadvalga", "C) Qatorga", "D) Kalitga"], HINT,
         notes="Javob: B. Mohiyat — jadval, atribut — ustun, bitta yozuv — qator.")

    # 4 — SQL guruhlari
    s = d.slide("SQL buyruqlari — uch guruh")
    table(s, 0.6, 1.5, 12.15, [["Guruh", "Buyruqlar", "Nima qiladi", "Qachon"],
                               ["DDL — tuzilma", "CREATE, ALTER, DROP", "jadval yasaydi, o'zgartiradi, o'chiradi", "bugun"],
                               ["DML — ma'lumot", "INSERT, UPDATE, DELETE", "qator qo'shadi, o'zgartiradi, o'chiradi", "bugun"],
                               ["DQL — so'rov", "SELECT", "ma'lumotni o'qiydi", "3-amaliyda"]],
          [2.4, 3.2, 4.4, 2.15], size=18, row_h=0.62, aligns="llll", bold_first_col=True)
    box(s, 0.6, 4.35, 12.15, 1.0, ["O'xshatish: avval **javon yasaymiz** (DDL), keyin unga **kitob teramiz** (DML), keyin kerakli kitobni **qidiramiz** (SELECT)."],
        fill=PALE, border=None, size=19, align="left", margin=0.25)
    text(s, 0.6, 5.6, 12.1, 0.8, ["Yana ikki guruh bor: huquqlar (GRANT, REVOKE) va tranzaksiyalar (COMMIT, ROLLBACK) — 5-amaliyda."],
         size=16, color=GRAY)

    # 5 — diagrammadan jadvalga
    s = d.slide("Diagrammadan jadvalga")
    box(s, 0.6, 1.55, 3.35, 4.65, ["**Qoidalar**", "",
                                   "Mohiyat → **CREATE TABLE**", "",
                                   "Atribut → ustun va uning **turi**", "",
                                   "PK → **PRIMARY KEY**", "",
                                   "1 : N → \"ko'p\" tomonda FK: **REFERENCES**", "",
                                   "M : N → oraliq jadval (bizda **Baho**)"],
        fill=PALE, border=None, size=16, align="left", anchor="top", margin=0.22, space=0)
    entity(s, 4.3, 1.55, 2.2, "fakultet", ["**PK** fakultet_id", "nomi", "dekan"])
    entity(s, 7.0, 1.55, 2.3, "guruh", ["**PK** guruh_id", "nomi", "kurs", "**FK** fakultet_id"])
    tb = entity(s, 9.8, 1.55, 2.95, "talaba", ["**PK** talaba_id", "familiya", "ism", "tugilgan_sana",
                                               "telefon", "**FK** guruh_id"])
    entity(s, 7.0, 4.75, 2.3, "fan", ["**PK** fan_id", "nomi", "kredit"])
    entity(s, 9.8, 4.45, 2.95, "baho", ["**PK, FK** talaba_id", "**PK, FK** fan_id", "ball", "sana"])
    for x1, x2, y in [(6.5, 7.0, 1.76), (9.3, 9.8, 1.76), (9.3, 9.8, 5.3)]:
        line(s, x1, y, x2, y, color=DARK, width=1.75)
        text(s, x1 - 0.2, y - 0.36, x2 - x1 + 0.4, 0.3, ["1 : N"], size=11, color=GRAY, align="center")
    line(s, 11.27, tb, 11.27, 4.45, color=DARK, width=1.75)
    text(s, 11.35, tb + 0.08, 0.8, 0.3, ["1 : N"], size=11, color=GRAY)

    # 6 — turlar
    s = d.slide("Ustun turlari")
    table(s, 0.6, 1.45, 7.7, [["Tur", "Nima uchun", "Misol"],
                              ["INT, SMALLINT", "butun son, id", "42"],
                              ["NUMERIC(12,2)", "pul, aniq kasr son", "1250000.50"],
                              ["VARCHAR(n)", "matn, n belgigacha", "'Karimov'"],
                              ["TEXT", "uzun matn", "izoh, manzil"],
                              ["DATE", "sana (yil-oy-kun)", "'2006-03-15'"],
                              ["TIMESTAMP", "sana va vaqt", "'2026-12-12 14:10'"],
                              ["BOOLEAN", "ha / yo'q", "TRUE"],
                              ["SERIAL", "avtomatik raqam 1, 2, 3 …", "id uchun"]],
          [2.4, 3.0, 2.3], size=16, row_h=0.52, aligns="lll", bold_first_col=True)
    box(s, 8.6, 1.5, 4.15, 4.8, ["**Telefon — VARCHAR**, son emas: boshida + va 0 bor, u bilan hisob qilinmaydi.", "",
                                 "**Pul — NUMERIC**, FLOAT emas: FLOAT tiyinlarni yo'qotishi mumkin.", "",
                                 "**Matn** — bittalik qo'shtirnoqda: 'Karimov'.", "",
                                 "MySQL'da: SERIAL o'rniga INT AUTO_INCREMENT."],
        fill=PALE, border=None, size=16, align="left", anchor="top", margin=0.22, space=0)

    # 7 — cheklovlar
    s = d.slide("Cheklovlar — bazaning qo'riqchilari")
    table(s, 0.6, 1.45, 12.15, [["Cheklov", "Nima qiladi", "Bizdagi misol"],
                                ["PRIMARY KEY", "har qatorni yagona aniqlaydi: bo'sh emas, takrorlanmaydi", "talaba_id"],
                                ["FOREIGN KEY", "faqat ota jadvalda bor qiymatni qabul qiladi", "guruh_id REFERENCES guruh"],
                                ["NOT NULL", "bo'sh qoldirib bo'lmaydi", "familiya"],
                                ["UNIQUE", "takrorlanmaydi", "telefon"],
                                ["CHECK", "shartni tekshiradi", "ball BETWEEN 0 AND 100"],
                                ["DEFAULT", "qiymat yozilmasa — shu qo'yiladi", "sana DEFAULT CURRENT_DATE"]],
          [2.4, 5.6, 4.15], size=17, row_h=0.58, aligns="lll", bold_first_col=True)
    box(s, 0.6, 5.75, 12.15, 0.8, ["Excel'ga 120 ball yozsangiz, hech kim to'xtatmaydi. Baza esa xato beradi — bu yaxshi."],
        fill=PALE, border=None, size=18, align="left", margin=0.25)

    # 8 — so'rovnoma 1
    poll(d, "So'rovnoma 1", "Telefon raqami (+998901112233) uchun qaysi tur to'g'ri?",
         ["A) INT", "B) VARCHAR(13)", "C) DATE", "D) NUMERIC(12,2)"], HINT,
         notes="Javob: B. Boshida + bor, raqam bilan hisob qilinmaydi.")

    # 9 — baza va ota jadvallar
    s = d.slide("1-qadam: baza va \"ota\" jadvallar",
                notes="namoyish.sql 1-blok. Talabalar parallel yozadi, har blokdan keyin chatga '+'.")
    text(s, 0.6, 1.45, 4.9, 5.0, [
        "# Databases → o'ng tugma → **Create → Database** → `karimov_univer`",
        "# Bazani tanlang → **Tools → Query Tool**",
        "# Kodni yozing, **belgilang** → **F5**",
        "# Chapda ko'rinmasa: Tables → o'ng tugma → **Refresh**"], size=17, space=10)
    code(s, 5.8, 1.45, 6.95, 3.15, [
        "CREATE TABLE fakultet (",
        "    fakultet_id  INT PRIMARY KEY,",
        "    nomi         VARCHAR(100) NOT NULL UNIQUE,",
        "    dekan        VARCHAR(60)",
        ");", "",
        "CREATE TABLE guruh (",
        "    guruh_id     INT PRIMARY KEY,",
        "    nomi         VARCHAR(20) NOT NULL UNIQUE,",
        "    kurs         SMALLINT NOT NULL CHECK (kurs BETWEEN 1 AND 4),",
        "    fakultet_id  INT NOT NULL",
        "                 REFERENCES fakultet (fakultet_id)",
        ");"], size=13)
    text(s, 5.8, 4.7, 6.95, 0.35, ["Natija — pastdagi **Messages** oynasida:"], size=15, color=GRAY)
    code(s, 5.8, 5.05, 6.95, 0.62, [("CREATE TABLE", GREEN), ("Query returned successfully in 45 msec.", GREEN)],
         size=13)
    box(s, 0.6, 5.85, 12.15, 0.7, ["Avval **ota** (fakultet), keyin **bola** (guruh): bola otaga ishora qiladi, ota bo'lmasa — xato."],
        fill=PALE, border=None, size=17, align="left", margin=0.22)

    # 10 — talaba, fan, baho
    s = d.slide("2-qadam: talaba, fan va baho")
    code(s, 0.6, 1.45, 6.0, 2.45, [
        "CREATE TABLE talaba (",
        "    talaba_id      INT PRIMARY KEY,",
        "    familiya       VARCHAR(40) NOT NULL,",
        "    ism            VARCHAR(40) NOT NULL,",
        "    tugilgan_sana  DATE,",
        "    telefon        VARCHAR(13) UNIQUE,",
        "    guruh_id       INT NOT NULL",
        "                   REFERENCES guruh (guruh_id)",
        ");"], size=13)
    code(s, 6.8, 1.45, 5.95, 1.75, [
        "CREATE TABLE fan (",
        "    fan_id  INT PRIMARY KEY,",
        "    nomi    VARCHAR(80) NOT NULL UNIQUE,",
        "    kredit  SMALLINT NOT NULL DEFAULT 6",
        "            CHECK (kredit BETWEEN 1 AND 10)",
        ");"], size=12)
    code(s, 6.8, 3.35, 5.95, 2.4, [
        "CREATE TABLE baho (",
        "    talaba_id  INT REFERENCES talaba (talaba_id)",
        "                   ON DELETE CASCADE,",
        "    fan_id     INT REFERENCES fan (fan_id),",
        "    ball  SMALLINT NOT NULL CHECK (ball BETWEEN 0 AND 100),",
        "    sana  DATE NOT NULL DEFAULT CURRENT_DATE,",
        ("    PRIMARY KEY (talaba_id, fan_id)", NAVY),
        ");"], size=12)
    text(s, 0.6, 4.15, 6.0, 1.8, [
        "- `PRIMARY KEY (talaba_id, fan_id)` — bitta talaba bitta fandan bitta baho oladi.",
        "- `ON DELETE CASCADE` — talaba o'chsa, baholari ham o'chadi."], size=16, space=8)

    # 11 — INSERT
    s = d.slide("3-qadam: ma'lumot kiritish (INSERT)")
    code(s, 0.6, 1.4, 12.15, 2.05, [
        "INSERT INTO talaba (talaba_id, familiya, ism, tugilgan_sana, telefon, guruh_id) VALUES",
        "    (1, 'Karimov',   'Aziz',    '2006-03-15', '+998901112233', 1),",
        "    (2, 'Rahimova',  'Dilnoza', '2005-11-02', '+998935554466', 1),",
        "    (3, 'Toshmatov', 'Jasur',   '2006-07-21', '+998977001122', 2),",
        "    (4, 'Yusupova',  'Madina',  '2004-01-30', NULL,            3),",
        ("    (5, 'G''ulomov', 'Sardor',  '2006-09-09', '+998998887766', 2);", NAVY)], size=13)
    text(s, 0.6, 3.6, 7.9, 0.4, ["`SELECT * FROM talaba;`"], size=15)
    table(s, 0.6, 4.0, 7.9, [["talaba_id", "familiya", "ism", "tugilgan_sana", "telefon", "guruh_id"],
                             ["1", "Karimov", "Aziz", "2006-03-15", "+998901112233", "1"],
                             ["2", "Rahimova", "Dilnoza", "2005-11-02", "+998935554466", "1"],
                             ["3", "Toshmatov", "Jasur", "2006-07-21", "+998977001122", "2"],
                             ["4", "Yusupova", "Madina", "2004-01-30", "[null]", "3"],
                             ["5", "G'ulomov", "Sardor", "2006-09-09", "+998998887766", "2"]],
          [1.1, 1.3, 1.1, 1.5, 1.8, 1.1], size=12, row_h=0.4, aligns="llllll")
    box(s, 8.75, 3.65, 4.0, 2.9, ["**Apostrof!** O'zbekcha o' va g' dagi belgini **ikki marta** yozing: 'G''ulomov', 'Ma''lumotlar bazasi'.",
                                  "", "Tartib: fakultet → guruh → talaba → fan → baho.",
                                  "", "Ustun yozilmasa — **DEFAULT**: kredit 6, sana — bugun."],
        fill=YELLOW, border=ORANGE, size=15, align="left", anchor="top", margin=0.2, space=0)

    # 12 — qo'riqchilar
    s = d.slide("4-qadam: qo'riqchilar ishlayapti",
                notes="namoyish.sql 4-blok. Har buyruqni alohida bajaring. Avval chatga: 'Nima bo'ladi?'")
    table(s, 0.6, 1.45, 12.15, [["Cheklov", "Nima qildik", "pgAdmin xabari (ERROR)", "Ma'nosi"],
                                ["NOT NULL", "familiya = NULL", "null value in column \"familiya\" of relation \"talaba\" violates not-null constraint", "familiya majburiy"],
                                ["UNIQUE", "Karimovning telefoni yana", "duplicate key value violates unique constraint \"talaba_telefon_key\"", "bu telefon bor"],
                                ["CHECK", "ball = 120", "new row for relation \"baho\" violates check constraint \"baho_ball_check\"", "ball 0–100"],
                                ["FOREIGN KEY", "guruh_id = 99", "insert or update on table \"talaba\" violates foreign key constraint \"talaba_guruh_id_fkey\"", "99-guruh yo'q"],
                                ["PRIMARY KEY", "Karimovga MB'dan yana baho", "duplicate key value violates unique constraint \"baho_pkey\"", "bu fandan bahosi bor"]],
          [1.7, 2.3, 5.85, 2.3], size=13, row_h=0.72, aligns="llll", bold_first_col=True)
    box(s, 0.6, 5.95, 12.15, 0.65, ["Xato — yomon belgi emas: baza o'zini himoya qilyapti. Har buyruqni alohida bajaring (belgilang → F5)."],
        fill=PALE, border=None, size=17, align="left", margin=0.22)

    # 13 — xatoni o'qish
    s = d.slide("Xato xabarini qanday o'qish kerak")
    code(s, 0.6, 1.45, 12.15, 1.35, [
        ("ERROR:  insert or update on table \"talaba\" violates foreign key constraint \"talaba_guruh_id_fkey\"", RED),
        "DETAIL:  Key (guruh_id)=(99) is not present in table \"guruh\".",
        "SQL state: 23503"], size=14)
    text(s, 0.6, 3.0, 7.4, 3.4, [
        "- **ERROR** — nima buzildi: qaysi jadval, qaysi cheklov.",
        "- **DETAIL** — qaysi qiymat aybdor: guruh_id = 99.",
        "- **SQL state** — xato kodi, internetda qidirish uchun.",
        "- Windows ruscha bo'lsa, xabar ruscha chiqishi mumkin: ОШИБКА, ПОДРОБНОСТИ — ma'nosi bir xil."],
         size=18, space=10)
    table(s, 8.3, 3.05, 4.45, [["Nom oxiri", "Cheklov"], ["_pkey", "PRIMARY KEY"], ["_key", "UNIQUE"],
                               ["_fkey", "FOREIGN KEY"], ["_check", "CHECK"]],
          [1.8, 2.65], size=16, row_h=0.5, aligns="ll")

    # 14 — so'rovnoma 2
    poll(d, "So'rovnoma 2", "guruh jadvalida 99-guruh yo'q. Talabani guruh_id = 99 bilan qo'shsak nima bo'ladi?",
         ["A) Talaba qo'shiladi", "B) Xato: FOREIGN KEY buziladi", "C) 99-guruh avtomatik yaratiladi",
          "D) guruh_id bo'sh (NULL) bo'lib qoladi"], HINT, notes="Javob: B.")

    # 15 — ALTER
    s = d.slide("5-qadam: jadval tuzilishini o'zgartirish (ALTER TABLE)")
    table(s, 0.6, 1.45, 12.15, [["Buyruq", "Nima qiladi"],
                                ["`ALTER TABLE talaba ADD COLUMN email VARCHAR(60);`", "ustun qo'shadi"],
                                ["`ALTER TABLE talaba ALTER COLUMN telefon TYPE VARCHAR(20);`", "ustun turini o'zgartiradi (MySQL: MODIFY COLUMN)"],
                                ["`ALTER TABLE talaba RENAME COLUMN email TO pochta;`", "ustun nomini o'zgartiradi"],
                                ["`ALTER TABLE talaba DROP COLUMN pochta;`", "ustunni o'chiradi"],
                                ["`ALTER TABLE sinov RENAME TO sinov_eski;`", "jadval nomini o'zgartiradi"]],
          [7.6, 4.55], size=15, row_h=0.6, aligns="ll")
    box(s, 0.6, 5.35, 12.15, 1.15, ["**ALTER** — jadvalning **tuzilishini** o'zgartiradi (ustunlar). **UPDATE** — ichidagi **ma'lumotni** (qatorlar).",
                                    "Testda shu ikkisi ko'p adashtiriladi."],
        fill=PALE, border=None, size=18, align="left", margin=0.25, space=4)

    # 16 — UPDATE, DELETE
    s = d.slide("6-qadam: o'zgartirish va o'chirish (UPDATE, DELETE)")
    code(s, 0.6, 1.45, 7.3, 3.4, [
        "UPDATE talaba SET telefon = '+998909998877'",
        "WHERE talaba_id = 4;",
        ("-- UPDATE 1", GREEN), "",
        "UPDATE baho SET ball = ball + 5",
        "WHERE fan_id = 3;",
        ("-- UPDATE 1", GREEN), "",
        "DELETE FROM baho WHERE ball < 60;",
        ("-- DELETE 1", GREEN)], size=15)
    text(s, 0.6, 5.0, 7.3, 1.5, ["Messages oynasida: nechta qatorga tegdi (UPDATE 1, DELETE 1)."], size=16, color=GRAY)
    box(s, 8.2, 1.45, 4.55, 3.4, ["**WHERE'siz — hammasi!**", "",
                                 ("UPDATE talaba SET guruh_id = 2;", {"font": "Consolas", "size": 14}),
                                 "→ hamma talaba 2-guruhga o'tadi.", "",
                                 ("DELETE FROM baho;", {"font": "Consolas", "size": 14}),
                                 "→ hamma baholar o'chadi.", "",
                                 "Ortga qaytarib bo'lmaydi. Avval WHERE yozing, keyin bajaring."],
        fill=YELLOW, border=ORANGE, size=16, align="left", anchor="top", margin=0.22, space=0)

    # 17 — ON DELETE va DROP
    s = d.slide("7-qadam: bog'langan ma'lumotni o'chirish")
    table(s, 0.6, 1.45, 5.9, [["ON DELETE …", "Ota o'chirilsa", "Bizda"],
                              ["yozilmagan (odatiy)", "o'chmaydi — xato", "guruh → talaba"],
                              ["CASCADE", "bolalari ham o'chadi", "talaba → baho"],
                              ["SET NULL", "bolalarda FK bo'sh qoladi", "—"]],
          [1.9, 2.3, 1.7], size=15, row_h=0.6, aligns="lll", bold_first_col=True)
    code(s, 6.8, 1.45, 5.95, 2.5, [
        "DELETE FROM guruh WHERE guruh_id = 3;",
        ("ERROR:  update or delete on table \"guruh\"", RED),
        ("violates foreign key constraint", RED),
        ("\"talaba_guruh_id_fkey\" on table \"talaba\"", RED),
        "DETAIL:  Key (guruh_id)=(3) is still",
        "referenced from table \"talaba\".", "",
        "DELETE FROM talaba WHERE talaba_id = 4;",
        ("-- DELETE 1: uning bahosi ham o'chdi", GREEN)], size=13)
    text(s, 0.6, 4.05, 5.9, 1.5, ["3-guruhda Yusupova o'qiydi — guruh o'chmaydi.",
                                  "Yusupovani o'chirsak, baho jadvalidagi qatori ham o'chadi (CASCADE)."],
         size=16, space=8)
    box(s, 0.6, 5.6, 12.15, 0.95, ["**DROP TABLE** — teskari tartibda: baho → talaba → fan → guruh → fakultet.",
                                   ("Aks holda: cannot drop table guruh because other objects depend on it", {"size": 14, "color": GRAY})],
        fill=PALE, border=None, size=17, align="left", margin=0.22, space=2)

    # 18 — so'rovnoma 3
    poll(d, "So'rovnoma 3", "UPDATE talaba SET guruh_id = 2;   — nima bo'ladi?",
         ["A) Xato beradi", "B) Faqat birinchi talaba o'zgaradi", "C) Hamma talabalar 2-guruhga o'tadi",
          "D) Hech narsa o'zgarmaydi"], HINT, notes="Javob: C. WHERE yo'q — hamma qatorlar.")

    # 19 — mustaqil ish
    s = d.slide("Mustaqil ish: o'z variantingiz")
    text(s, 0.6, 1.45, 5.3, 4.2, [
        "# 1-amaliydagi diagrammangizni oching.",
        "# pgAdmin → `familiya_db` → Query Tool.",
        "# Bitta **ota** jadval: PK, NOT NULL.",
        "# Unga bog'langan **bola** jadval: FK (REFERENCES).",
        "# Har biriga 2 qator INSERT."], size=18, space=10)
    box(s, 0.6, 5.1, 5.3, 1.4, ["**Chatga yozing:** ikkala jadval nomi va FK qatori.",
                                ("Hozir 8 daqiqa.", {"color": GRAY})],
        fill=PALE, border=None, size=17, align="left", margin=0.22, space=4)
    text(s, 6.2, 1.4, 6.5, 0.4, ["Namuna — 18. Kutubxona (qisqartirilgan):"], size=15, color=GRAY)
    code(s, 6.2, 1.8, 6.55, 4.7, [
        "CREATE TABLE kitobxon (",
        "    kitobxon_id  INT PRIMARY KEY,",
        "    familiya     VARCHAR(40) NOT NULL,",
        "    telefon      VARCHAR(13) UNIQUE",
        ");", "",
        "CREATE TABLE berilish (",
        "    berilish_id  INT PRIMARY KEY,",
        "    kitobxon_id  INT NOT NULL",
        "        REFERENCES kitobxon (kitobxon_id),",
        "    sana         DATE NOT NULL DEFAULT CURRENT_DATE",
        ");", "",
        "INSERT INTO kitobxon VALUES (1, 'Karimov', '+998901112233');",
        "INSERT INTO berilish (berilish_id, kitobxon_id) VALUES (1, 1);"], size=12)

    # 20 — topshiriq
    s = d.slide("Topshiriq va baholash")
    text(s, 0.6, 1.45, 6.9, 5.3, [
        ("**Topshiriladi (LMS):**", {"space": 4}),
        "# `familiya_2amaliy.sql`: 5+ jadval, cheklovlar, har jadvalga 10 qator, ALTER, UPDATE, DELETE",
        "# Skrinshot: pgAdmin daraxti — `familiya_db` va jadvallar",
        "# Skrinshot: eng katta jadvalning `SELECT *` natijasi",
        "# Skrinshot: ataylab xato — ERROR va DETAIL",
        ("# Skrinshot: baza → o'ng tugma → **ERD For Database**", {"space": 14}),
        ("**Muddat:** dushanba, 14-dekabr, 12:00", {"space": 10}),
        ("Bir xil skriptlar va AI yozgan hisobotlar baholanmaydi.", {"color": RED})], size=16, space=5)
    table(s, 7.7, 1.55, 5.05, [["Mezon", "Ball"], ["Jadvallar va ustun turlari", "20"],
                               ["PK, FK, M:N oraliq jadval", "20"], ["Cheklovlar (izohi bilan)", "15"],
                               ["Ma'lumot: 10 qatordan", "15"], ["ALTER, UPDATE, DELETE", "10"],
                               ["Skrinshotlar", "20"], ["**Jami**", "**100**"]],
          [3.9, 1.0], size=15, row_h=0.55, aligns="lc")

    # 21 — test savoli
    poll(d, "Test savoli", "Mavjud jadvalga yangi ustun qo'shadigan buyruq qaysi?",
         ["A) UPDATE", "B) ALTER TABLE", "C) INSERT INTO", "D) CREATE INDEX"], HINT, notes="Javob: B.")

    # 22 — xulosa
    s = d.slide("Xulosa")
    text(s, 0.8, 1.55, 11.9, 3.3, [
        "# Diagramma → jadvallar: mohiyat — **CREATE TABLE**, aloqa — **REFERENCES**, M:N — oraliq jadval.",
        "# **Cheklovlar** (PK, FK, NOT NULL, UNIQUE, CHECK, DEFAULT) noto'g'ri ma'lumotni bazaga kiritmaydi.",
        "# **INSERT** qo'shadi, **UPDATE** o'zgartiradi, **DELETE** o'chiradi — doim **WHERE** bilan. **ALTER** — tuzilmani o'zgartiradi."],
         size=21, space=14)
    box(s, 0.8, 4.95, 11.9, 1.6, ["**Keyingi dars:** dushanba, 14-dekabr, 14:10 — 3-amaliy: SELECT so'rovlari (WHERE, ORDER BY, GROUP BY) — bugungi jadvallaringiz bilan.",
                                  "Topshiriq muddati: dushanba, 14-dekabr, 12:00."],
        fill=PALE, border=None, size=18, align="left", margin=0.25, space=6)
    return d


if __name__ == "__main__":
    out = ROOT / "MB/onlayn/2-amaliy/slaydlar.pptx"
    d = build()
    p = d.save(out)
    export_pdf(p, p.with_suffix(".pdf"))
    print("ok", p, d.n, "slayd")
