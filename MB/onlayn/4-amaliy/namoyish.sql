-- MB 4-amaliy · namoyish skripti (PostgreSQL 19, pgAdmin 4 → Query Tool)
-- Baza — kechagi familiya_univer2 (3-amaliy 2-versiya): fakultet, guruh, talaba, fan, baho.
-- Bugun 2-blok bilan 2 ta yangilik qo'shiladi: Dasturlash asoslari (bahosi yo'q) va Usmonov (bahosi yo'q).
--
-- Qanday ishlatiladi:
--   * har so'rovni ALOHIDA bajaring: so'rovni sichqoncha bilan belgilang → F5;
--   * "XATO" deb yozilganlari ataylab xato beradi — bu darsning bir qismi;
--   * 6-blokdagi UPDATE'dan keyin Hamidovning MB bahosi 71 bo'ladi (oldin 45).
-- Natija har so'rov ostida izohda, (sl. N) — slayd raqami (4-amaliy/slaydlar.pdf).
-- Fayl make_slides_4amaliy.py dan yasalgan; hamma natija PGlite (PostgreSQL 19.0) chiqargan.

-- =====================================================================
-- 1-blok. Kecha qatnashmaganlar uchun: jadvallar va ma'lumot (3-amaliydagi 1-blokning o'zi)
-- =====================================================================
-- pgAdmin: Databases → o'ng tugma → Create → Database → karimov_univer2 → Save →
-- shu bazani tanlab → Tools → Query Tool. Keyin shu blokni, so'ng 2-blokni bajaring.

-- Faqat familiya_univer2 bazasi bo'lmaganlar bajaradi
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
-- Messages: INSERT 0 24 (oxirgi buyruq). Ikkinchi marta bajarilsa — relation "fakultet" already exists.


-- =====================================================================
-- 2-blok. Bugungi yangiliklar — HAMMA bajaradi (sl. 2)
-- =====================================================================
-- Yangi fan (imtihoni hali yo'q) va ko'chib kelgan talaba (bahosi hali yo'q) (sl. 2)
INSERT INTO fan (nomi, kredit) VALUES
('Dasturlash asoslari', 5);
INSERT INTO talaba (familiya, ism, tugilgan_sana, telefon, guruh_id) VALUES
('Usmonov', 'Jahongir', '2006-10-05', '+998977774411', 2);
-- Messages: INSERT 0 1. Ikkinchi marta: duplicate key value violates unique constraint "fan_nomi_key" — demak, avval bajarilgan, hech narsa qilmang.

-- Tekshirish: har jadvalda nechta qator (sl. 2)
SELECT (SELECT COUNT(*) FROM fakultet) AS fakultet, (SELECT COUNT(*) FROM guruh) AS guruh,
       (SELECT COUNT(*) FROM talaba) AS talaba, (SELECT COUNT(*) FROM fan) AS fan,
       (SELECT COUNT(*) FROM baho) AS baho;
--   3 | 3 | 13 | 4 | 24


-- =====================================================================
-- 3-blok. JOIN: ikki va uch jadval (sl. 1–18)
-- =====================================================================
-- Talabalar ro'yxati — guruh nomi bilan (sl. 6)
SELECT talaba.familiya, talaba.ism, guruh.nomi
FROM talaba
JOIN guruh ON talaba.guruh_id = guruh.guruh_id
ORDER BY guruh.nomi, talaba.familiya;
-- 13 qator:
--   Hamidov    | Otabek   | IQ-24
--   Sobirova   | Shahzoda | IQ-24
--   Yusupova   | Madina   | IQ-24
--   Abdullayev | Javohir  | KI-25
--   …

-- Xuddi shu — qisqa nomlar (alias) bilan (sl. 7)
SELECT t.familiya, t.ism, g.nomi AS guruh
FROM talaba t
JOIN guruh g ON t.guruh_id = g.guruh_id
ORDER BY g.nomi, t.familiya;
-- 13 qator:
--   Hamidov    | Otabek   | IQ-24
--   Sobirova   | Shahzoda | IQ-24
--   Yusupova   | Madina   | IQ-24
--   Abdullayev | Javohir  | KI-25
--   …

-- XATO · guruh_id ikkala jadvalda bor — qaysi biri? (sl. 7)
SELECT familiya, guruh_id, nomi
FROM talaba
JOIN guruh ON talaba.guruh_id = guruh.guruh_id;
-- ERROR: column reference "guruh_id" is ambiguous

-- XATO · qisqa nom berilgandan keyin to'liq nom ishlamaydi (sl. 7)
SELECT talaba.familiya
FROM talaba t
JOIN guruh g ON t.guruh_id = g.guruh_id;
-- ERROR: invalid reference to FROM-clause entry for table "talaba"

-- XATO · ON yozilmagan (sl. 7)
SELECT * FROM talaba JOIN guruh;
-- ERROR: syntax error at or near ";"

-- JOIN'siz (vergul bilan), WHERE'siz: har talaba × har guruh = 13 × 3 (sl. 18)
SELECT t.familiya, g.nomi
FROM talaba t, guruh g
ORDER BY t.talaba_id, g.guruh_id;
-- 39 qator:
--   Karimov    | KI-25
--   Karimov    | SI-25
--   Karimov    | IQ-24
--   Rahimova   | KI-25
--   …

-- Eski yozuv, WHERE bilan — JOIN bilan bir xil natija (sl. 18)
SELECT t.familiya, g.nomi
FROM talaba t, guruh g
WHERE t.guruh_id = g.guruh_id
ORDER BY g.nomi, t.familiya;
-- 13 qator:
--   Hamidov    | IQ-24
--   Sobirova   | IQ-24
--   Yusupova   | IQ-24
--   Abdullayev | KI-25
--   …

-- Qarzdorlar — ism va fan nomi bilan (kecha: talaba_id 3, 8, 10, 12) (sl. 1, 9)
SELECT t.familiya, t.ism, f.nomi AS fan, b.ball
FROM baho b
JOIN talaba t ON b.talaba_id = t.talaba_id
JOIN fan f    ON b.fan_id = f.fan_id
WHERE b.ball < 60
ORDER BY b.ball;
-- 4 qator:
--   Hamidov    | Otabek  | Ma'lumotlar bazasi   | 45
--   Tolipov    | Sardor  | Oliy matematika      | 52
--   Abdullayev | Javohir | Kompyuter tarmoqlari | 55
--   Toshmatov  | Jasur   | Ma'lumotlar bazasi   | 58

-- Ergasheva Nodiraning baholari (id'sini bilmasak ham) (sl. 11)
SELECT f.nomi AS fan, b.ball, b.sana
FROM baho b
JOIN talaba t ON b.talaba_id = t.talaba_id
JOIN fan f    ON b.fan_id = f.fan_id
WHERE t.familiya = 'Ergasheva'
ORDER BY b.sana;
-- 3 qator:
--   Ma'lumotlar bazasi   | 95 | 2026-12-10
--   Kompyuter tarmoqlari | 96 | 2026-12-11
--   Oliy matematika      | 91 | 2026-12-12

-- Qaysi fan eng qiyin — fan nomi bilan (sl. 13)
SELECT f.nomi AS fan, COUNT(*) AS baholar,
       ROUND(AVG(b.ball), 1) AS ortacha
FROM baho b
JOIN fan f ON b.fan_id = f.fan_id
GROUP BY f.nomi
ORDER BY ortacha;
-- 3 qator:
--   Oliy matematika      | 8  | 73.4
--   Ma'lumotlar bazasi   | 10 | 76.5
--   Kompyuter tarmoqlari | 6  | 78.8

-- Qaysi guruh yaxshiroq o'qiydi: baho → talaba → guruh (sl. 15)
SELECT g.nomi AS guruh, COUNT(*) AS baholar,
       ROUND(AVG(b.ball), 1) AS ortacha
FROM baho b
JOIN talaba t ON b.talaba_id = t.talaba_id
JOIN guruh g  ON t.guruh_id = g.guruh_id
GROUP BY g.nomi
ORDER BY ortacha DESC;
-- 3 qator:
--   KI-25 | 10 | 85.7
--   IQ-24 | 6  | 72.5
--   SI-25 | 8  | 66.6

-- Har fakultetda nechta talaba: talaba → guruh → fakultet (sl. 16)
SELECT f.nomi AS fakultet, COUNT(*) AS talabalar
FROM talaba t
JOIN guruh g    ON t.guruh_id = g.guruh_id
JOIN fakultet f ON g.fakultet_id = f.fakultet_id
GROUP BY f.nomi
ORDER BY talabalar DESC;
-- 2 qator:
--   Kompyuter injiniringi | 10
--   Iqtisodiyot           | 3

-- XATO · nomi — ham guruhda, ham fakultetda (sl. 16)
SELECT nomi, COUNT(*)
FROM talaba t
JOIN guruh g    ON t.guruh_id = g.guruh_id
JOIN fakultet f ON g.fakultet_id = f.fakultet_id
GROUP BY nomi;
-- ERROR: column reference "nomi" is ambiguous


-- =====================================================================
-- 4-blok. LEFT JOIN: juftligi yo'q qatorlar ham (sl. 20–33)
-- =====================================================================
-- JOIN bilan: Usmonov tushib qoladi (12 qator) (sl. 20)
SELECT t.familiya, t.ism,
       COUNT(b.fan_id) AS imtihonlar
FROM talaba t
JOIN baho b ON t.talaba_id = b.talaba_id
GROUP BY t.familiya, t.ism
ORDER BY imtihonlar, t.familiya;
-- 12 qator:
--   Abdullayev | Javohir  | 1
--   Qodirov    | Bobur    | 1
--   G'ulomov   | Sardor   | 2
--   Hamidov    | Otabek   | 2
--   …

-- LEFT JOIN: har talaba nechta imtihon topshirgan — hammasi, Usmonov ham (sl. 20)
SELECT t.familiya, t.ism,
       COUNT(b.fan_id) AS imtihonlar
FROM talaba t
LEFT JOIN baho b ON t.talaba_id = b.talaba_id
GROUP BY t.familiya, t.ism
ORDER BY imtihonlar, t.familiya;
-- 13 qator:
--   Usmonov    | Jahongir | 0
--   Abdullayev | Javohir  | 1
--   Qodirov    | Bobur    | 1
--   G'ulomov   | Sardor   | 2
--   …

-- COUNT(*) bilan — Usmonovga 1 chiqadi (NULL qator ham qator) (sl. 21)
SELECT t.familiya, COUNT(*) AS imtihonlar
FROM talaba t
LEFT JOIN baho b ON t.talaba_id = b.talaba_id
GROUP BY t.familiya
ORDER BY imtihonlar, t.familiya
LIMIT 3;
-- 3 qator:
--   Abdullayev | 1
--   Qodirov    | 1
--   Usmonov    | 1

-- LEFT JOIN natijasi guruhlashsiz: 24 juft + Usmonov (sl. 21)
SELECT t.familiya, b.fan_id, b.ball
FROM talaba t
LEFT JOIN baho b ON t.talaba_id = b.talaba_id
ORDER BY t.talaba_id, b.fan_id;
-- 25 qator:
--   Karimov    | 1      | 86
--   Karimov    | 2      | 74
--   Karimov    | 3      | 94
--   Rahimova   | 1      | 92
--   …

-- Hali bitta ham bahosi yo'q talabalar (sl. 23, 33)
SELECT t.familiya, t.ism
FROM talaba t
LEFT JOIN baho b ON t.talaba_id = b.talaba_id
WHERE b.talaba_id IS NULL;
--   Usmonov | Jahongir

-- Imtihoni hali bo'lmagan fanlar (sl. 25)
SELECT f.nomi
FROM fan f
LEFT JOIN baho b ON f.fan_id = b.fan_id
WHERE b.fan_id IS NULL;
--   Dasturlash asoslari

-- Hamma fanlar va baholar soni (imtihoni bo'lmagani — 0) (sl. 25)
SELECT f.nomi AS fan, COUNT(b.ball) AS baholar
FROM fan f
LEFT JOIN baho b ON f.fan_id = b.fan_id
GROUP BY f.nomi
ORDER BY baholar DESC;
-- 4 qator:
--   Ma'lumotlar bazasi   | 10
--   Oliy matematika      | 8
--   Kompyuter tarmoqlari | 6
--   Dasturlash asoslari  | 0

-- Har fakultetda nechta guruh (Energetikada — 0)
SELECT f.nomi AS fakultet, COUNT(g.guruh_id) AS guruhlar
FROM fakultet f
LEFT JOIN guruh g ON f.fakultet_id = g.fakultet_id
GROUP BY f.nomi
ORDER BY guruhlar DESC;
-- 3 qator:
--   Kompyuter injiniringi | 2
--   Iqtisodiyot           | 1
--   Energetika            | 0

-- Tuzoq: o'ng jadval sharti WHERE'da — LEFT JOIN oddiy JOIN'ga aylanadi (sl. 26)
SELECT t.familiya, b.ball
FROM talaba t
LEFT JOIN baho b ON t.talaba_id = b.talaba_id
WHERE b.fan_id = 1
ORDER BY t.familiya;
-- 10 qator:
--   Ergasheva | 95
--   G'ulomov  | 64
--   Hamidov   | 45
--   Karimov   | 86
--   …

-- To'g'risi: shart ON'da — 13 qator, MB topshirmaganlarda [null] (sl. 26)
SELECT t.familiya, b.ball
FROM talaba t
LEFT JOIN baho b ON t.talaba_id = b.talaba_id
               AND b.fan_id = 1
ORDER BY t.familiya;
-- 13 qator:
--   Abdullayev | [null]
--   Ergasheva  | 95
--   G'ulomov   | 64
--   Hamidov    | 45
--   …

-- INNER: jurnal (LMS) va BBB'ga kirganlar (sl. 27)
SELECT j.familiya AS jurnalda, k.familiya AS bbb_da
FROM (VALUES ('Karimov'), ('Rahimova'), ('Toshmatov')) AS j(familiya)
JOIN (VALUES ('Rahimova'), ('Toshmatov'), ('Mehmon_77')) AS k(familiya)
  ON j.familiya = k.familiya
ORDER BY COALESCE(j.familiya, k.familiya);
-- 2 qator:
--   Rahimova  | Rahimova
--   Toshmatov | Toshmatov

-- LEFT: jurnal (LMS) va BBB'ga kirganlar (sl. 27)
SELECT j.familiya AS jurnalda, k.familiya AS bbb_da
FROM (VALUES ('Karimov'), ('Rahimova'), ('Toshmatov')) AS j(familiya)
LEFT JOIN (VALUES ('Rahimova'), ('Toshmatov'), ('Mehmon_77')) AS k(familiya)
  ON j.familiya = k.familiya
ORDER BY COALESCE(j.familiya, k.familiya);
-- 3 qator:
--   Karimov   | [null]
--   Rahimova  | Rahimova
--   Toshmatov | Toshmatov

-- RIGHT: jurnal (LMS) va BBB'ga kirganlar (sl. 27)
SELECT j.familiya AS jurnalda, k.familiya AS bbb_da
FROM (VALUES ('Karimov'), ('Rahimova'), ('Toshmatov')) AS j(familiya)
RIGHT JOIN (VALUES ('Rahimova'), ('Toshmatov'), ('Mehmon_77')) AS k(familiya)
  ON j.familiya = k.familiya
ORDER BY COALESCE(j.familiya, k.familiya);
-- 3 qator:
--   [null]    | Mehmon_77
--   Rahimova  | Rahimova
--   Toshmatov | Toshmatov

-- FULL: jurnal (LMS) va BBB'ga kirganlar (sl. 27)
SELECT j.familiya AS jurnalda, k.familiya AS bbb_da
FROM (VALUES ('Karimov'), ('Rahimova'), ('Toshmatov')) AS j(familiya)
FULL JOIN (VALUES ('Rahimova'), ('Toshmatov'), ('Mehmon_77')) AS k(familiya)
  ON j.familiya = k.familiya
ORDER BY COALESCE(j.familiya, k.familiya);
-- 4 qator:
--   Karimov   | [null]
--   [null]    | Mehmon_77
--   Rahimova  | Rahimova
--   Toshmatov | Toshmatov


-- =====================================================================
-- 5-blok. Ichki so'rovlar (subquery) (sl. 30–33)
-- =====================================================================
-- XATO · WHERE'da AVG — kechagi xato (sl. 30)
SELECT talaba_id, ball
FROM baho
WHERE fan_id = 1 AND ball > AVG(ball);
-- ERROR: aggregate functions are not allowed in WHERE

-- Ichki so'rovning o'zi: MB bo'yicha o'rtacha (sl. 30)
SELECT ROUND(AVG(ball), 1) FROM baho WHERE fan_id = 1;
--   76.5

-- MB'dan o'rtachadan yuqori ball olganlar (sl. 30)
SELECT t.familiya, b.ball
FROM baho b
JOIN talaba t ON b.talaba_id = t.talaba_id
WHERE b.fan_id = 1
  AND b.ball > (SELECT AVG(ball) FROM baho
                WHERE fan_id = 1)
ORDER BY b.ball DESC;
-- 6 qator:
--   Ergasheva | 95
--   Rahimova  | 92
--   Sobirova  | 90
--   Karimov   | 86
--   Qodirov   | 85
--   Yusupova  | 77

-- Ichki so'rovning o'zi: MB qarzdorlari (sl. 32)
SELECT talaba_id FROM baho WHERE fan_id = 1 AND ball < 60;
-- 2 qator:
--   3
--   8

-- MB qarzdorlariga qo'ng'iroq: telefonlar (sl. 32)
SELECT familiya, ism, telefon
FROM talaba
WHERE talaba_id IN (
  SELECT talaba_id FROM baho
  WHERE fan_id = 1 AND ball < 60)
ORDER BY familiya;
-- 2 qator:
--   Hamidov   | Otabek | [null]
--   Toshmatov | Jasur  | +998977001122

-- KT imtihoniga kirmaganlar: NOT IN (sl. 33)
SELECT familiya, ism
FROM talaba
WHERE talaba_id NOT IN (
  SELECT talaba_id FROM baho
  WHERE fan_id = 2)
ORDER BY familiya;
-- 7 qator:
--   Hamidov   | Otabek
--   Nurmatova | Malika
--   Qodirov   | Bobur
--   Sobirova  | Shahzoda
--   …

-- Kamida bitta 5 bahosi (90+) borlar: EXISTS (sl. 33)
SELECT t.familiya, t.ism
FROM talaba t
WHERE EXISTS (
  SELECT 1 FROM baho b
  WHERE b.talaba_id = t.talaba_id
    AND b.ball >= 90)
ORDER BY t.familiya;
-- 4 qator:
--   Ergasheva | Nodira
--   Karimov   | Aziz
--   Rahimova  | Dilnoza
--   Sobirova  | Shahzoda

-- Bahosi yo'qlar: NOT IN (sl. 33)
SELECT familiya, ism
FROM talaba
WHERE talaba_id NOT IN (
  SELECT talaba_id FROM baho);
--   Usmonov | Jahongir

-- Bahosi yo'qlar: NOT EXISTS (sl. 33)
SELECT t.familiya, t.ism
FROM talaba t
WHERE NOT EXISTS (
  SELECT 1 FROM baho b
  WHERE b.talaba_id = t.talaba_id);
--   Usmonov | Jahongir


-- =====================================================================
-- 6-blok. VIEW — saqlangan so'rov (sl. 34–35)
-- =====================================================================
-- Jurnal: kim, qaysi guruh, qaysi fan, ball — bitta VIEW (sl. 34)
CREATE VIEW jurnal AS
SELECT t.familiya, t.ism, g.nomi AS guruh,
       f.nomi AS fan, b.ball, b.sana
FROM baho b
JOIN talaba t ON b.talaba_id = t.talaba_id
JOIN guruh g  ON t.guruh_id = g.guruh_id
JOIN fan f    ON b.fan_id = f.fan_id;
-- Messages: CREATE VIEW

-- VIEW'dan — xuddi jadvaldan: IQ-24 jurnali (sl. 34)
SELECT familiya, fan, ball
FROM jurnal
WHERE guruh = 'IQ-24'
ORDER BY familiya, fan;
-- 6 qator:
--   Hamidov  | Ma'lumotlar bazasi | 45
--   Hamidov  | Oliy matematika    | 60
--   Sobirova | Ma'lumotlar bazasi | 90
--   Sobirova | Oliy matematika    | 93
--   Yusupova | Ma'lumotlar bazasi | 77
--   Yusupova | Oliy matematika    | 70

-- Guruhlar reytingi endi uch qator (sl. 34)
SELECT guruh, ROUND(AVG(ball), 1) AS ortacha
FROM jurnal
GROUP BY guruh
ORDER BY ortacha DESC;
-- 3 qator:
--   KI-25 | 85.7
--   IQ-24 | 72.5
--   SI-25 | 66.6

-- Hamidov qayta topshirishdan oldin (sl. 35)
SELECT fan, ball FROM jurnal
WHERE familiya = 'Hamidov'
ORDER BY fan;
-- 2 qator:
--   Ma'lumotlar bazasi | 45
--   Oliy matematika    | 60

-- Hamidov MB'dan qayta topshirdi: 45 → 71 (talaba_id = 8) (sl. 35)
UPDATE baho SET ball = 71
WHERE talaba_id = 8 AND fan_id = 1;
-- Messages: UPDATE 1

-- VIEW'ni qayta yaratmadik — o'zi yangilandi (sl. 35)
SELECT fan, ball FROM jurnal
WHERE familiya = 'Hamidov'
ORDER BY fan;
-- 2 qator:
--   Ma'lumotlar bazasi | 71
--   Oliy matematika    | 60


-- =====================================================================
-- 7-blok. Indeks: 1 000 000 qatorli jadvalda qidiruv (sl. 36–40)
-- =====================================================================
-- Katta jadval: 1 000 000 abituriyent (3–10 soniya) (sl. 36)
CREATE TABLE abituriyent (
    id        SERIAL PRIMARY KEY,
    pasport   VARCHAR(9) NOT NULL,
    familiya  VARCHAR(40) NOT NULL,
    viloyat   VARCHAR(30) NOT NULL,
    ball      NUMERIC(4,1) NOT NULL
);
INSERT INTO abituriyent (pasport, familiya, viloyat, ball)
SELECT 'AD' || LPAD(n::text, 7, '0'),
       (ARRAY['Karimov', 'Rahimova', 'Toshmatov', 'Yusupova',
              'Qodirov', 'Ergasheva'])[n % 6 + 1],
       (ARRAY['Toshkent', 'Samarqand', 'Buxoro', 'Andijon',
              'Namangan', 'Xorazm', 'Qashqadaryo'])[n % 7 + 1],
       (n * 37 % 1890) / 10.0
FROM generate_series(1, 1000000) AS n;
ANALYZE abituriyent;
-- Messages: Query returned successfully in 4 secs … (kompyuterga qarab 3–10 soniya).

-- Nechta qator? (sl. 36)
SELECT COUNT(*) FROM abituriyent;
--   1000000

-- Pasport bo'yicha qidiruv (sl. 36)
SELECT * FROM abituriyent WHERE pasport = 'AD0777777';
--   777777 | AD0777777 | Yusupova | Toshkent | 60.9

-- Soddalik uchun: bitta jarayon o'qisin (faqat shu Query Tool oynasi uchun) (sl. 38)
SET max_parallel_workers_per_gather = 0;
-- Messages: SET

-- Indekssiz: baza so'rovni qanday bajardi? (sl. 38)
EXPLAIN ANALYZE
SELECT * FROM abituriyent WHERE pasport = 'AD0777777';
--   Seq Scan on abituriyent  (cost=0.00..21048.00 rows=1 width=36) (actual time=51.579..66.602 rows=1.00 loops=1)
--     Filter: ((pasport)::text = 'AD0777777'::text)
--     Rows Removed by Filter: 999999
--     Buffers: shared hit=8548
--   Planning Time: 0.142 ms
--   Execution Time: 66.810 ms

-- Indeks yaratamiz (sl. 39)
CREATE INDEX idx_pasport ON abituriyent (pasport);
-- Messages: CREATE INDEX (1–3 soniya)

-- Indeks bilan — xuddi o'sha so'rov (sl. 39)
EXPLAIN ANALYZE
SELECT * FROM abituriyent WHERE pasport = 'AD0777777';
--   Index Scan using idx_pasport on abituriyent  (cost=0.42..8.44 rows=1 width=36) (actual time=0.039..0.042 rows=1.00 loops=1)
--     Index Cond: ((pasport)::text = 'AD0777777'::text)
--     Index Searches: 1
--     Buffers: shared hit=1 read=3
--   Planning:
--     Buffers: shared hit=15 read=1
--   Planning Time: 0.366 ms
--   Execution Time: 0.072 ms

-- Indeksning narxi: joy (sl. 40)
SELECT pg_size_pretty(pg_relation_size('abituriyent')) AS jadval,
       pg_size_pretty(pg_relation_size('idx_pasport'))  AS indeks;
--   67 MB | 30 MB

-- PRIMARY KEY va UNIQUE o'zi indeks yaratadi (sl. 40)
SELECT indexname FROM pg_indexes
WHERE tablename = 'talaba';
-- 2 qator:
--   talaba_pkey
--   talaba_telefon_key


-- =====================================================================
-- Darsdan keyin: katta jadvalni o'chirish (67 + 30 MB joy bo'shaydi)
-- DROP TABLE abituriyent;
-- Hamidovning MB bahosini asliga qaytarish (keyingi darslar uchun):
-- UPDATE baho SET ball = 45 WHERE talaba_id = 8 AND fan_id = 1;
-- B reja (Universitet bazasi chalkashib ketsa): DROP VIEW IF EXISTS jurnal;
-- DROP TABLE IF EXISTS baho, talaba, fan, guruh, fakultet;  → keyin 1-blok va 2-blok qaytadan
-- =====================================================================
