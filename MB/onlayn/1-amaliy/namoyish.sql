-- MB 1-amaliy — darsdagi namoyish (PostgreSQL 19, pgAdmin)
-- Baza: karimov_db (o'z familiyangiz bilan). Bloklarni belgilab, F5 bilan bajaring.
-- 2-blokni chatga ham tashlang: talabalar ko'chirib bajaradi.
-- Hammasi PGlite (PostgreSQL 19) da tekshirilgan, 2026-12-12.


-- ===== 1-blok: birinchi so'rov (sl. 7) — uy vazifasining 1-skrinshoti =====
SELECT current_database(),
       current_user,
       now();
-- karimov_db | postgres | 2026-12-14 15:31:07+05


-- ===== 2-blok: LeetCode 595 "Big Countries" (sl. 8–10) =====
-- Shart: davlat katta, agar maydoni kamida 3 mln km² YOKI aholisi kamida 25 mln.
-- LeetCode'dagi jadvalda yana continent va gdp ustunlari bor; biz qisqartirdik.
-- Raqamlar taxminiy (2025).

CREATE TABLE world (
    name        VARCHAR(50) PRIMARY KEY,
    area        INT,        -- km²
    population  INT
);

INSERT INTO world VALUES
    ('Uzbekistan',     448978,  37000000),
    ('Kazakhstan',    2724900,  20000000),
    ('Kyrgyzstan',     199951,   7000000),
    ('Tajikistan',     143100,  10000000),
    ('Turkmenistan',   491210,   7000000),
    ('Russia',       17098246, 146000000);
-- Messages: INSERT 0 6

-- So'rovnoma 1 dan KEYIN bajaring:
SELECT name, population, area
FROM world
WHERE area >= 3000000 OR population >= 25000000;
-- Uzbekistan | 37000000  | 448978
-- Russia     | 146000000 | 17098246


-- ===== Vaqt bo'lsa: OR o'rniga AND =====
SELECT name, population, area
FROM world
WHERE area >= 3000000 AND population >= 25000000;
-- faqat Russia: ikkala shart ham bajarilishi kerak


-- ===== Qayta boshlash kerak bo'lsa =====
-- DROP TABLE IF EXISTS world;
