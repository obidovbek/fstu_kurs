-- MB 2-amaliy · namoyish skripti (PostgreSQL, pgAdmin 4 → Query Tool)
-- "Universitet" bazasi: 1-amaliydagi ER-diagrammadagi 5 ta jadval.
--
-- Qanday ishlatiladi: faylni Query Tool'da oching (File → Open yoki nusxa ko'chiring).
-- Har blokni ALOHIDA bajaring: blokni sichqoncha bilan belgilang → F5 (yoki ▶).
-- Hammasini birdaniga bajarmang: "XATO" bloklari ataylab xato beradi va
-- pgAdmin bir martada yuborilgan hamma buyruqlarni bekor qiladi.

-- =====================================================================
-- 0. Baza
-- pgAdmin: Databases → o'ng tugma → Create → Database → karimov_univer → Save.
-- Keyin karimov_univer ni tanlab → Tools → Query Tool.
-- (SQL bilan: postgres bazasida  CREATE DATABASE karimov_univer;)
-- =====================================================================

-- =====================================================================
-- 1-blok. "Ota" jadvallar: avval ular yaratiladi
-- =====================================================================
CREATE TABLE fakultet (
    fakultet_id  INT PRIMARY KEY,
    nomi         VARCHAR(100) NOT NULL UNIQUE,
    dekan        VARCHAR(60)
);

CREATE TABLE guruh (
    guruh_id     INT PRIMARY KEY,
    nomi         VARCHAR(20) NOT NULL UNIQUE,
    kurs         SMALLINT NOT NULL CHECK (kurs BETWEEN 1 AND 4),
    fakultet_id  INT NOT NULL REFERENCES fakultet (fakultet_id)
);

-- =====================================================================
-- 2-blok. Talaba (guruhga bog'langan), Fan va Baho (talaba ↔ fan, M:N)
-- =====================================================================
CREATE TABLE talaba (
    talaba_id      INT PRIMARY KEY,
    familiya       VARCHAR(40) NOT NULL,
    ism            VARCHAR(40) NOT NULL,
    tugilgan_sana  DATE,
    telefon        VARCHAR(13) UNIQUE,
    guruh_id       INT NOT NULL REFERENCES guruh (guruh_id)
);

CREATE TABLE fan (
    fan_id  INT PRIMARY KEY,
    nomi    VARCHAR(80) NOT NULL UNIQUE,
    kredit  SMALLINT NOT NULL DEFAULT 6 CHECK (kredit BETWEEN 1 AND 10)
);

CREATE TABLE baho (
    talaba_id  INT REFERENCES talaba (talaba_id) ON DELETE CASCADE,
    fan_id     INT REFERENCES fan (fan_id),
    ball       SMALLINT NOT NULL CHECK (ball BETWEEN 0 AND 100),
    sana       DATE NOT NULL DEFAULT CURRENT_DATE,
    PRIMARY KEY (talaba_id, fan_id)
);

-- Chapdagi daraxtda ko'rinmasa: Schemas → public → Tables → o'ng tugma → Refresh.

-- =====================================================================
-- 3-blok. Ma'lumot kiritish (INSERT). Tartib: avval ota, keyin bola.
-- =====================================================================
INSERT INTO fakultet (fakultet_id, nomi, dekan) VALUES
    (1, 'Kompyuter injiniringi', 'Nazarov B.'),
    (2, 'Iqtisodiyot', NULL);

INSERT INTO guruh (guruh_id, nomi, kurs, fakultet_id) VALUES
    (1, 'KI-25', 1, 1),
    (2, 'SI-25', 1, 1),
    (3, 'IQ-24', 2, 2);

-- G''ulomov: matn ichidagi apostrof ikki marta yoziladi
INSERT INTO talaba (talaba_id, familiya, ism, tugilgan_sana, telefon, guruh_id) VALUES
    (1, 'Karimov',   'Aziz',    '2006-03-15', '+998901112233', 1),
    (2, 'Rahimova',  'Dilnoza', '2005-11-02', '+998935554466', 1),
    (3, 'Toshmatov', 'Jasur',   '2006-07-21', '+998977001122', 2),
    (4, 'Yusupova',  'Madina',  '2004-01-30', NULL,            3),
    (5, 'G''ulomov', 'Sardor',  '2006-09-09', '+998998887766', 2);

INSERT INTO fan (fan_id, nomi, kredit) VALUES
    (1, 'Ma''lumotlar bazasi', 6),
    (2, 'Kompyuter tarmoqlari', 5);

-- kredit yozilmadi → DEFAULT 6
INSERT INTO fan (fan_id, nomi) VALUES (3, 'Oliy matematika');

INSERT INTO baho (talaba_id, fan_id, ball, sana) VALUES
    (1, 1, 86, '2026-12-10'),
    (1, 2, 74, '2026-12-11'),
    (2, 1, 92, '2026-12-10'),
    (3, 1, 58, '2026-12-10'),
    (3, 3, 65, '2026-12-11'),
    (5, 2, 81, '2026-12-11');

-- sana yozilmadi → DEFAULT bugungi sana
INSERT INTO baho (talaba_id, fan_id, ball) VALUES (4, 1, 77);

SELECT * FROM talaba;

SELECT * FROM fan;

SELECT * FROM baho;

-- =====================================================================
-- 4-blok. "Qo'riqchilar" — har birini ALOHIDA bajaring, hammasi XATO beradi
-- =====================================================================
-- XATO 1 · NOT NULL: familiyasiz talaba
INSERT INTO talaba (talaba_id, familiya, ism, guruh_id) VALUES (6, NULL, 'Bobur', 1);

-- XATO 2 · UNIQUE: telefon Karimovniki bilan bir xil
INSERT INTO talaba (talaba_id, familiya, ism, telefon, guruh_id) VALUES (6, 'Qodirov', 'Bobur', '+998901112233', 1);

-- XATO 3 · CHECK: 120 ball
INSERT INTO baho (talaba_id, fan_id, ball) VALUES (2, 2, 120);

-- XATO 4 · FOREIGN KEY: 99-guruh yo'q
INSERT INTO talaba (talaba_id, familiya, ism, guruh_id) VALUES (6, 'Qodirov', 'Bobur', 99);

-- XATO 5 · PRIMARY KEY: bir fandan ikkinchi marta baho
INSERT INTO baho (talaba_id, fan_id, ball) VALUES (1, 1, 90);

-- To'g'ri varianti — o'tadi
INSERT INTO talaba (talaba_id, familiya, ism, telefon, guruh_id) VALUES (6, 'Qodirov', 'Bobur', '+998915550011', 1);

-- =====================================================================
-- 5-blok. Jadval tuzilishini o'zgartirish (ALTER TABLE)
-- =====================================================================
ALTER TABLE talaba ADD COLUMN email VARCHAR(60);

ALTER TABLE talaba ALTER COLUMN telefon TYPE VARCHAR(20);

ALTER TABLE talaba RENAME COLUMN email TO pochta;

ALTER TABLE talaba DROP COLUMN pochta;

-- jadval nomini o'zgartirish (sinov jadvalida)
CREATE TABLE sinov (id INT);

ALTER TABLE sinov RENAME TO sinov_eski;

DROP TABLE sinov_eski;

-- =====================================================================
-- 6-blok. Ma'lumotni o'zgartirish va o'chirish (UPDATE, DELETE)
-- =====================================================================
UPDATE talaba SET telefon = '+998909998877' WHERE talaba_id = 4;

UPDATE baho SET ball = ball + 5 WHERE fan_id = 3;

DELETE FROM baho WHERE ball < 60;

SELECT * FROM baho;

-- EHTIYOT: WHERE'siz UPDATE/DELETE hamma qatorga tegadi!
-- UPDATE talaba SET guruh_id = 2;   -- hamma talaba 2-guruhga o'tib ketadi

-- =====================================================================
-- 7-blok. Bog'langan ma'lumotni o'chirish (FOREIGN KEY va ON DELETE)
-- =====================================================================
-- XATO 6 · 3-guruhda talaba bor (Yusupova) — o'chirib bo'lmaydi
DELETE FROM guruh WHERE guruh_id = 3;

-- Talabani o'chiramiz: baho jadvalida ON DELETE CASCADE — uning baholari ham o'chadi
SELECT * FROM baho WHERE talaba_id = 4;

DELETE FROM talaba WHERE talaba_id = 4;

SELECT * FROM baho WHERE talaba_id = 4;

-- Endi guruh bo'sh — o'chadi
DELETE FROM guruh WHERE guruh_id = 3;

-- =====================================================================
-- 8-blok. Jadvalni o'chirish (DROP TABLE)
-- =====================================================================
-- XATO 7 · guruhga talaba jadvali bog'langan
DROP TABLE guruh;

-- To'g'ri tartib — teskari: avval bola, keyin ota. DARSDA BAJARMANG.
-- DROP TABLE baho;
-- DROP TABLE talaba;
-- DROP TABLE fan;
-- DROP TABLE guruh;
-- DROP TABLE fakultet;

-- =====================================================================
-- B reja: biror narsa chalkashib ketsa — hammasini o'chirib, 1-blokdan qaytadan
-- DROP TABLE IF EXISTS baho, talaba, fan, guruh, fakultet CASCADE;
-- =====================================================================
