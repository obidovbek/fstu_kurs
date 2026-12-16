-- MB 3-amaliy, 2-versiya · namoyish skripti (PostgreSQL 19, pgAdmin 4 → Query Tool)
-- "Universitet" bazasi — 2-amaliydagi 5 ta jadval (fakultet, guruh, talaba, fan, baho), to'ldirilgan:
-- 3 fakultet, 3 guruh, 12 talaba, 3 fan, 24 ta baho. Ismlar o'ylab topilgan.
--
-- Qanday ishlatiladi:
--   * har so'rovni ALOHIDA bajaring: so'rovni sichqoncha bilan belgilang → F5;
--   * bir nechta SELECT'ni birdan bajarsangiz, pgAdmin faqat oxirgisining natijasini ko'rsatadi;
--   * "XATO" deb yozilgan so'rovlar ataylab xato beradi — bu darsning bir qismi.
-- Natija har so'rov ostida izohda, (sl. N) — slayd raqami (2-versiya/slaydlar.pdf).
-- Fayl make_slides_3amaliy_v2.py dan yasalgan; hamma so'rov PGlite (PostgreSQL 19.0) da tekshirilgan.

-- =====================================================================
-- 0. Baza — alohida. 2-amaliydagi karimov_univer ga tegmaymiz
-- (u yerda o'tgan darsda o'chirilgan-o'zgartirilgan ma'lumot qolgan).
-- pgAdmin: Databases → o'ng tugma → Create → Database → karimov_univer2 → Save.
-- karimov_univer2 ni tanlab → Tools → Query Tool.
-- =====================================================================

-- =====================================================================
-- 1-blok. Jadvallar va ma'lumot — chatga tashlanadi (sl. 2)
-- =====================================================================
CREATE TABLE fakultet (
    fakultet_id  SERIAL PRIMARY KEY,
    nomi         VARCHAR(100) NOT NULL UNIQUE,
    dekan        VARCHAR(60)
);
CREATE TABLE guruh (
    guruh_id     SERIAL PRIMARY KEY,
    nomi         VARCHAR(20) NOT NULL UNIQUE,
    kurs         SMALLINT NOT NULL CHECK (kurs BETWEEN 1 AND 4),
    fakultet_id  INT NOT NULL,
    FOREIGN KEY (fakultet_id) REFERENCES fakultet (fakultet_id)
);
CREATE TABLE talaba (
    talaba_id      SERIAL PRIMARY KEY,
    familiya       VARCHAR(40) NOT NULL,
    ism            VARCHAR(40) NOT NULL,
    tugilgan_sana  DATE,
    telefon        VARCHAR(13) UNIQUE,
    guruh_id       INT NOT NULL,
    FOREIGN KEY (guruh_id) REFERENCES guruh (guruh_id)
);
CREATE TABLE fan (
    fan_id  SERIAL PRIMARY KEY,
    nomi    VARCHAR(80) NOT NULL UNIQUE,
    kredit  SMALLINT NOT NULL DEFAULT 6 CHECK (kredit BETWEEN 1 AND 10)
);
CREATE TABLE baho (
    talaba_id  INT,
    fan_id     INT,
    ball       SMALLINT NOT NULL CHECK (ball BETWEEN 0 AND 100),
    sana       DATE NOT NULL DEFAULT CURRENT_DATE,
    PRIMARY KEY (talaba_id, fan_id),
    FOREIGN KEY (talaba_id) REFERENCES talaba (talaba_id) ON DELETE CASCADE,
    FOREIGN KEY (fan_id) REFERENCES fan (fan_id)
);
INSERT INTO fakultet (nomi, dekan) VALUES
('Kompyuter injiniringi', 'Nazarov B.'), ('Iqtisodiyot', NULL), ('Energetika', 'Saidova M.');
INSERT INTO guruh (nomi, kurs, fakultet_id) VALUES
('KI-25', 1, 1), ('SI-25', 1, 1), ('IQ-24', 2, 2);
INSERT INTO talaba (familiya, ism, tugilgan_sana, telefon, guruh_id) VALUES
('Karimov', 'Aziz', '2006-03-15', '+998901112233', 1),
('Rahimova', 'Dilnoza', '2005-11-02', '+998935554466', 1),
('Toshmatov', 'Jasur', '2006-07-21', '+998977001122', 2),
('Yusupova', 'Madina', '2004-01-30', NULL, 3),
('G''ulomov', 'Sardor', '2006-09-09', '+998998887766', 2),
('Qodirov', 'Bobur', '2005-06-12', '+998915550011', 1),
('Ergasheva', 'Nodira', '2006-12-14', '+998901234567', 1),
('Hamidov', 'Otabek', '2005-05-05', NULL, 3),
('Nurmatova', 'Malika', '2006-02-28', '+998940001122', 2),
('Abdullayev', 'Javohir', '2007-01-10', '+998996543210', 1),
('Sobirova', 'Shahzoda', '2004-08-19', '+998977778899', 3),
('Tolipov', 'Sardor', '2007-04-03', '+998903334455', 2);
INSERT INTO fan (nomi, kredit) VALUES
('Ma''lumotlar bazasi', 6), ('Kompyuter tarmoqlari', 5), ('Oliy matematika', 6);
INSERT INTO baho VALUES
(1, 1, 86, '2026-12-10'), (2, 1, 92, '2026-12-10'), (3, 1, 58, '2026-12-10'), (4, 1, 77, '2026-12-12'),
(5, 1, 64, '2026-12-10'), (6, 1, 85, '2026-12-10'), (7, 1, 95, '2026-12-10'), (8, 1, 45, '2026-12-10'),
(9, 1, 73, '2026-12-10'), (11, 1, 90, '2026-12-10'), (1, 2, 74, '2026-12-11'), (2, 2, 89, '2026-12-11'),
(5, 2, 81, '2026-12-11'), (7, 2, 96, '2026-12-11'), (10, 2, 55, '2026-12-11'), (12, 2, 78, '2026-12-11'),
(1, 3, 94, '2026-12-12'), (3, 3, 65, '2026-12-12'), (4, 3, 70, '2026-12-12'), (7, 3, 91, '2026-12-12'),
(8, 3, 60, '2026-12-12'), (9, 3, 62, '2026-12-12'), (11, 3, 93, '2026-12-12'), (12, 3, 52, '2026-12-12');
-- Messages: INSERT 0 24 (oxirgi buyruq)

-- Tekshirish: har jadvalda nechta qator (sl. 2)
SELECT (SELECT COUNT(*) FROM fakultet) AS fakultet, (SELECT COUNT(*) FROM guruh) AS guruh,
       (SELECT COUNT(*) FROM talaba) AS talaba, (SELECT COUNT(*) FROM fan) AS fan,
       (SELECT COUNT(*) FROM baho) AS baho;
--   3 | 3 | 12 | 3 | 24


-- =====================================================================
-- 2-blok. SELECT, AS, DISTINCT (sl. 7–9)
-- =====================================================================
-- Dekanatga ro'yxat: familiya, ism, telefon (sl. 7)
SELECT familiya, ism, telefon
FROM talaba;
-- 12 qator:
--   Karimov    | Aziz     | +998901112233
--   Rahimova   | Dilnoza  | +998935554466
--   Toshmatov  | Jasur    | +998977001122
--   Yusupova   | Madina   | [null]
--   …

-- Hamma ustun (sl. 7)
SELECT * FROM talaba;
-- 12 qator:
--   1  | Karimov    | Aziz     | 2006-03-15 | +998901112233 | 1
--   2  | Rahimova   | Dilnoza  | 2005-11-02 | +998935554466 | 1
--   3  | Toshmatov  | Jasur    | 2006-07-21 | +998977001122 | 2
--   4  | Yusupova   | Madina   | 2004-01-30 | [null]        | 3
--   …

-- Har fan necha soat (1 kredit = 30 soat) (sl. 8)
SELECT nomi, kredit,
       kredit * 30 AS soat
FROM fan;
-- 3 qator:
--   Ma'lumotlar bazasi   | 6 | 180
--   Kompyuter tarmoqlari | 5 | 150
--   Oliy matematika      | 6 | 180

-- AS'siz — ustun nomi ?column? (sl. 8)
SELECT nomi, kredit * 30 FROM fan;
-- 3 qator:
--   Ma'lumotlar bazasi   | 180
--   Kompyuter tarmoqlari | 150
--   Oliy matematika      | 180

-- Imtihonlar qaysi kunlarda bo'lgan (sl. 9)
SELECT DISTINCT sana
FROM baho
ORDER BY sana;
-- 3 qator:
--   2026-12-10
--   2026-12-11
--   2026-12-12


-- =====================================================================
-- 3-blok. WHERE: qaysi qatorlar? (sl. 11–14)
-- =====================================================================
-- KI-25 guruhi ro'yxati (sl. 11)
SELECT familiya, ism
FROM talaba
WHERE guruh_id = 1;
-- 5 qator:
--   Karimov    | Aziz
--   Rahimova   | Dilnoza
--   Qodirov    | Bobur
--   Ergasheva  | Nodira
--   Abdullayev | Javohir

-- Qarzdorlar: 60 dan past ball (sl. 13)
SELECT talaba_id, fan_id, ball
FROM baho
WHERE ball < 60;
-- 4 qator:
--   3  | 1 | 58
--   8  | 1 | 45
--   10 | 2 | 55
--   12 | 3 | 52

-- <= 60 bo'lsa — Hamidov (60) ham qo'shilib qoladi (sl. 13)
SELECT talaba_id, fan_id, ball FROM baho WHERE ball <= 60;
-- 5 qator:
--   3  | 1 | 58
--   8  | 1 | 45
--   10 | 2 | 55
--   8  | 3 | 60
--   12 | 3 | 52

-- Matn: familiyasi G'ulomov (apostrof — ikki marta) (sl. 14)
SELECT familiya, ism, guruh_id
FROM talaba
WHERE familiya = 'G''ulomov';
--   G'ulomov | Sardor | 2

-- XATO · apostrof matnni yopib qo'ydi (sl. 14)
SELECT * FROM talaba WHERE familiya = 'G'ulomov';
-- ERROR: syntax error at or near "ulomov"

-- XATO · qo'sh qo'shtirnoq — ustun nomi deb o'qiladi (sl. 14)
SELECT * FROM talaba WHERE familiya = "Karimov";
-- ERROR: column "Karimov" does not exist

-- Sana: 2007-yilda va undan keyin tug'ilganlar (sl. 14)
SELECT familiya, ism, tugilgan_sana
FROM talaba
WHERE tugilgan_sana >= '2007-01-01';
-- 2 qator:
--   Abdullayev | Javohir | 2007-01-10
--   Tolipov    | Sardor  | 2007-04-03


-- =====================================================================
-- 4-blok. AND, OR, NOT (sl. 16–18)
-- =====================================================================
-- MB fanidan 5 baho (90 va undan yuqori) (sl. 16)
SELECT talaba_id, ball
FROM baho
WHERE fan_id = 1 AND ball >= 90;
-- 3 qator:
--   2  | 92
--   7  | 95
--   11 | 90

-- > 90 bo'lsa — Sobirova (aniq 90) tushib qoladi (sl. 16)
SELECT talaba_id, ball FROM baho WHERE fan_id = 1 AND ball > 90;
-- 2 qator:
--   2 | 92
--   7 | 95

-- KI-25 va IQ-24 talabalari: o'zbekchada "va", SQL'da OR (sl. 18)
SELECT familiya, ism, guruh_id
FROM talaba
WHERE guruh_id = 1 OR guruh_id = 3;
-- 8 qator:
--   Karimov    | Aziz     | 1
--   Rahimova   | Dilnoza  | 1
--   Yusupova   | Madina   | 3
--   Qodirov    | Bobur    | 1
--   …

-- AND bilan — 0 qator: bitta talaba ikki guruhda o'qimaydi (sl. 18)
SELECT familiya, ism, guruh_id
FROM talaba
WHERE guruh_id = 1 AND guruh_id = 3;
-- 0 qator

-- IN — qisqasi (sl. 18)
SELECT familiya, ism, guruh_id
FROM talaba
WHERE guruh_id IN (1, 3);
-- 8 qator:
--   Karimov    | Aziz     | 1
--   Rahimova   | Dilnoza  | 1
--   Yusupova   | Madina   | 3
--   Qodirov    | Bobur    | 1
--   …

-- <> — "SI-25 dan boshqa hammasi" (sl. 18)
SELECT familiya, ism, guruh_id
FROM talaba
WHERE guruh_id <> 2;
-- 8 qator:
--   Karimov    | Aziz     | 1
--   Rahimova   | Dilnoza  | 1
--   Yusupova   | Madina   | 3
--   Qodirov    | Bobur    | 1
--   …

-- NOT — xuddi shu (sl. 18)
SELECT familiya, ism, guruh_id FROM talaba WHERE NOT guruh_id = 2;
-- 8 qator:
--   Karimov    | Aziz     | 1
--   Rahimova   | Dilnoza  | 1
--   Yusupova   | Madina   | 3
--   Qodirov    | Bobur    | 1
--   …


-- =====================================================================
-- 5-blok. Qavs: AND OR'dan oldin bajariladi. So'rovnoma 1 dan KEYIN (sl. 20–21)
-- =====================================================================
-- A) qavssiz: AND birinchi bajariladi → MB'ning HAMMA bahosi chiqadi (sl. 20)
SELECT talaba_id, fan_id, ball
FROM baho
WHERE fan_id = 1 OR fan_id = 2 AND ball < 60;
-- 11 qator:
--   1  | 1 | 86
--   2  | 1 | 92
--   3  | 1 | 58
--   4  | 1 | 77
--   …

-- B) 0 qator: bitta baho ham MB, ham KT bo'lolmaydi (sl. 20)
SELECT talaba_id, fan_id, ball
FROM baho
WHERE fan_id = 1 AND fan_id = 2 AND ball < 60;
-- 0 qator

-- C) to'g'risi — qavs bilan (sl. 20)
SELECT talaba_id, fan_id, ball
FROM baho
WHERE (fan_id = 1 OR fan_id = 2) AND ball < 60;
-- 3 qator:
--   3  | 1 | 58
--   8  | 1 | 45
--   10 | 2 | 55

-- Yoki IN bilan — qavs kerak emas (sl. 20)
SELECT talaba_id, fan_id, ball
FROM baho
WHERE fan_id IN (1, 2) AND ball < 60;
-- 3 qator:
--   3  | 1 | 58
--   8  | 1 | 45
--   10 | 2 | 55

-- Yana bir misol, qavssiz: KI-25 ning hammasi chiqadi (sl. 21)
SELECT familiya, guruh_id, tugilgan_sana
FROM talaba
WHERE guruh_id = 1 OR guruh_id = 2
  AND tugilgan_sana >= '2007-01-01';
-- 6 qator:
--   Karimov    | 1 | 2006-03-15
--   Rahimova   | 1 | 2005-11-02
--   Qodirov    | 1 | 2005-06-12
--   Ergasheva  | 1 | 2006-12-14
--   Abdullayev | 1 | 2007-01-10
--   Tolipov    | 2 | 2007-04-03

-- Qavs bilan: 1-kursdan (KI-25, SI-25) 2007-yilda tug'ilganlar (sl. 21)
SELECT familiya, guruh_id, tugilgan_sana
FROM talaba
WHERE (guruh_id = 1 OR guruh_id = 2)
  AND tugilgan_sana >= '2007-01-01';
-- 2 qator:
--   Abdullayev | 1 | 2007-01-10
--   Tolipov    | 2 | 2007-04-03


-- =====================================================================
-- 6-blok. BETWEEN va LIKE (sl. 23–26)
-- =====================================================================
-- 4 baho: 70 dan 89 gacha (chegaralar ham kiradi) (sl. 23)
SELECT talaba_id, fan_id, ball
FROM baho
WHERE ball BETWEEN 70 AND 89;
-- 9 qator:
--   1  | 1 | 86
--   4  | 1 | 77
--   6  | 1 | 85
--   9  | 1 | 73
--   …

-- 2006-yilda tug'ilganlar (sl. 23)
SELECT familiya, ism, tugilgan_sana
FROM talaba
WHERE tugilgan_sana BETWEEN '2006-01-01' AND '2006-12-31';
-- 5 qator:
--   Karimov   | Aziz   | 2006-03-15
--   Toshmatov | Jasur  | 2006-07-21
--   G'ulomov  | Sardor | 2006-09-09
--   Ergasheva | Nodira | 2006-12-14
--   Nurmatova | Malika | 2006-02-28

-- Familiyasi To bilan boshlanadi (sl. 25)
SELECT familiya, ism FROM talaba WHERE familiya LIKE 'To%';
-- 2 qator:
--   Toshmatov | Jasur
--   Tolipov   | Sardor

-- Ismi Sardor (sl. 25)
SELECT familiya, ism FROM talaba WHERE ism = 'Sardor';
-- 2 qator:
--   G'ulomov | Sardor
--   Tolipov  | Sardor

-- Qidiruv: "Familiyasi To... edi, ismi Sardor" (sl. 25)
SELECT talaba_id, familiya,
       ism, guruh_id
FROM talaba
WHERE familiya LIKE 'To%'
  AND ism = 'Sardor';
--   12 | Tolipov | Sardor | 2

-- -ova bilan tugaydi (Ergasheva chiqmaydi — u -eva) (sl. 26)
SELECT familiya FROM talaba WHERE familiya LIKE '%ova';
-- 4 qator:
--   Rahimova
--   Yusupova
--   Nurmatova
--   Sobirova

-- Ichida "mat" bor (sl. 26)
SELECT familiya FROM talaba WHERE familiya LIKE '%mat%';
-- 2 qator:
--   Toshmatov
--   Nurmatova

-- Ikkinchi harfi o (_ — aynan bitta belgi) (sl. 26)
SELECT familiya FROM talaba WHERE familiya LIKE '_o%';
-- 4 qator:
--   Toshmatov
--   Qodirov
--   Sobirova
--   Tolipov

-- Telefoni +99890 bilan boshlanadi (sl. 26)
SELECT familiya, telefon FROM talaba WHERE telefon LIKE '+99890%';
-- 3 qator:
--   Karimov   | +998901112233
--   Ergasheva | +998901234567
--   Tolipov   | +998903334455

-- Kichik harf bilan — 0 qator: PostgreSQL'da LIKE harfni farqlaydi (sl. 26)
SELECT familiya FROM talaba WHERE familiya LIKE 'to%';
-- 0 qator

-- ILIKE farqlamaydi (sl. 26)
SELECT familiya FROM talaba WHERE familiya ILIKE 'to%';
-- 2 qator:
--   Toshmatov
--   Tolipov


-- =====================================================================
-- 7-blok. NULL — "noma'lum" (sl. 29–30)
-- =====================================================================
-- Telefoni yozilmagan talabalar (sl. 29)
SELECT familiya, ism, guruh_id
FROM talaba
WHERE telefon IS NULL;
-- 2 qator:
--   Yusupova | Madina | 3
--   Hamidov  | Otabek | 3

-- So'rovnomadan KEYIN: = NULL hech qachon ishlamaydi (xato ham bermaydi) (sl. 29)
SELECT * FROM talaba WHERE telefon = NULL;
-- 0 qator

-- Telefoni borlar (sl. 29)
SELECT COUNT(*) FROM talaba WHERE telefon IS NOT NULL;
--   10

-- NULL tuzog'i: dekani Nazarov B. bo'lmagan fakultetlar. Kutamiz 2 ta — chiqadi 1 ta (sl. 30)
SELECT nomi, dekan
FROM fakultet
WHERE dekan <> 'Nazarov B.';
--   Energetika | Saidova M.

-- To'g'risi (sl. 30)
SELECT nomi, dekan
FROM fakultet
WHERE dekan <> 'Nazarov B.'
   OR dekan IS NULL;
-- 2 qator:
--   Iqtisodiyot | [null]
--   Energetika  | Saidova M.


-- =====================================================================
-- 8-blok. ORDER BY va LIMIT (sl. 32–35)
-- =====================================================================
-- KI-25 jurnali: alifbo tartibida (sl. 32)
SELECT familiya, ism
FROM talaba
WHERE guruh_id = 1
ORDER BY familiya;
-- 5 qator:
--   Abdullayev | Javohir
--   Ergasheva  | Nodira
--   Karimov    | Aziz
--   Qodirov    | Bobur
--   Rahimova   | Dilnoza

-- Avval guruh, guruh ichida alifbo (sl. 32)
SELECT guruh_id, familiya, ism FROM talaba ORDER BY guruh_id, familiya;
-- 12 qator:
--   1 | Abdullayev | Javohir
--   1 | Ergasheva  | Nodira
--   1 | Karimov    | Aziz
--   1 | Qodirov    | Bobur
--   …

-- MB olimpiadasiga eng kuchli 3 talaba (sl. 34)
SELECT talaba_id, ball
FROM baho
WHERE fan_id = 1
ORDER BY ball DESC
LIMIT 3;
-- 3 qator:
--   7  | 95
--   2  | 92
--   11 | 90

-- Eng yosh talaba: sana qancha katta bo'lsa, talaba shuncha yosh → DESC (sl. 35)
SELECT familiya, ism, tugilgan_sana
FROM talaba
ORDER BY tugilgan_sana DESC
LIMIT 1;
--   Tolipov | Sardor | 2007-04-03

-- Eng katta talaba (sl. 35)
SELECT familiya, ism, tugilgan_sana FROM talaba ORDER BY tugilgan_sana LIMIT 1;
--   Yusupova | Madina | 2004-01-30


-- =====================================================================
-- 9-blok. Agregat funksiyalar: ko'p qator → 1 qator (sl. 37–38)
-- =====================================================================
-- MB bo'yicha hisobot: 10 qator → 1 qator (sl. 37)
SELECT COUNT(*)            AS baholar,
       ROUND(AVG(ball), 1) AS ortacha,
       MIN(ball)           AS eng_past,
       MAX(ball)           AS eng_yuqori
FROM baho
WHERE fan_id = 1;
--   10 | 76.5 | 45 | 95

-- ROUND'siz AVG (sl. 37)
SELECT AVG(ball) FROM baho WHERE fan_id = 1;
--   76.5000000000000000

-- COUNT nimani sanaydi: hamma qator, NULL bo'lmagani, har xillari (sl. 38)
SELECT COUNT(*) AS talabalar,
  COUNT(telefon) AS telefoni_bor,
  COUNT(DISTINCT guruh_id)
    AS guruhlar
FROM talaba;
--   12 | 10 | 3

-- Uchala fanning jami krediti (sl. 38)
SELECT SUM(kredit) AS jami_kredit FROM fan;
--   17


-- =====================================================================
-- 10-blok. GROUP BY: uyumlarga ajratib hisoblash (sl. 40–45)
-- =====================================================================
-- Har guruhda nechta talaba (sl. 40)
SELECT guruh_id, COUNT(*) AS talabalar
FROM talaba
GROUP BY guruh_id
ORDER BY guruh_id;
-- 3 qator:
--   1 | 5
--   2 | 4
--   3 | 3

-- Qaysi fan eng qiyin: har fan bo'yicha o'rtacha ball (sl. 42)
SELECT fan_id,
       COUNT(*)            AS baholar,
       ROUND(AVG(ball), 1) AS ortacha,
       MIN(ball)           AS eng_past,
       MAX(ball)           AS eng_yuqori
FROM baho
GROUP BY fan_id
ORDER BY ortacha;
-- 3 qator:
--   3 | 8  | 73.4 | 52 | 94
--   1 | 10 | 76.5 | 45 | 95
--   2 | 6  | 78.8 | 55 | 96

-- Talabalar reytingi: har kimning o'rtacha bali (sl. 44)
SELECT talaba_id,
       COUNT(*)            AS baholar,
       ROUND(AVG(ball), 1) AS ortacha
FROM baho
GROUP BY talaba_id
ORDER BY ortacha DESC;
-- 12 qator:
--   7  | 3 | 94.0
--   11 | 2 | 91.5
--   2  | 2 | 90.5
--   6  | 1 | 85.0
--   …

-- XATO · familiya GROUP BY'da ham, agregat ichida ham emas (sl. 45)
SELECT guruh_id, familiya, COUNT(*)
FROM talaba
GROUP BY guruh_id;
-- ERROR: column "talaba.familiya" must appear in the GROUP BY clause or be used in an aggregate function


-- =====================================================================
-- 11-blok. HAVING: guruhlardan tanlash (sl. 48–50)
-- =====================================================================
-- A'lochilar: o'rtacha bali 90 va undan yuqori (sl. 48)
SELECT talaba_id,
       ROUND(AVG(ball), 1) AS ortacha
FROM baho
GROUP BY talaba_id
HAVING AVG(ball) >= 90
ORDER BY ortacha DESC;
-- 3 qator:
--   7  | 94.0
--   11 | 91.5
--   2  | 90.5

-- Taqqoslash: WHERE — kamida bitta 90+ bahosi borlar (Karimov ham — Oliy matematikadan 94) (sl. 49)
SELECT DISTINCT talaba_id
FROM baho
WHERE ball >= 90
ORDER BY talaba_id;
-- 4 qator:
--   1
--   2
--   7
--   11

-- XATO · agregat WHERE'da ishlamaydi: WHERE guruhlashdan OLDIN bajariladi (sl. 49)
SELECT talaba_id, AVG(ball)
FROM baho
WHERE AVG(ball) >= 90
GROUP BY talaba_id;
-- ERROR: aggregate functions are not allowed in WHERE

-- Uchala imtihonni topshirganlar (sl. 50)
SELECT talaba_id, COUNT(*) AS baholar
FROM baho
GROUP BY talaba_id
HAVING COUNT(*) = 3
ORDER BY talaba_id;
-- 2 qator:
--   1 | 3
--   7 | 3

-- 4 va undan ko'p talabasi bor guruhlar (sl. 50)
SELECT guruh_id, COUNT(*) AS talabalar
FROM talaba
GROUP BY guruh_id
HAVING COUNT(*) >= 4
ORDER BY guruh_id;
-- 2 qator:
--   1 | 5
--   2 | 4


-- =====================================================================
-- 12-blok. Hammasi bitta so'rovda. Bajarilish tartibi: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY (sl. 52)
-- =====================================================================
-- IT Park amaliyotiga: MB va KT bo'yicha o'rtachasi 85+ talabalar, kuchlisidan (sl. 52)
SELECT talaba_id,
       ROUND(AVG(ball), 1) AS ortacha
FROM baho
WHERE fan_id IN (1, 2)
GROUP BY talaba_id
HAVING AVG(ball) >= 85
ORDER BY ortacha DESC;
-- 4 qator:
--   7  | 95.5
--   2  | 90.5
--   11 | 90.0
--   6  | 85.0

-- Oraliq qadam: WHERE'dan keyin nechta qator qoladi (sl. 52)
SELECT COUNT(*) AS qatorlar, COUNT(DISTINCT talaba_id) AS talabalar
FROM baho
WHERE fan_id IN (1, 2);
--   16 | 12

-- XATO · HAVING'da SELECT'dagi nom (ortacha) hali yo'q (sl. 52)
SELECT talaba_id, ROUND(AVG(ball), 1) AS ortacha
FROM baho
GROUP BY talaba_id
HAVING ortacha >= 85;
-- ERROR: column "ortacha" does not exist


-- =====================================================================
-- B reja: biror narsa chalkashib ketsa — o'chirib, 1-blokdan qaytadan
-- DROP TABLE IF EXISTS baho, talaba, fan, guruh, fakultet;
-- =====================================================================
