-- MB 3-amaliy · namoyish skripti (PostgreSQL 19, pgAdmin 4 → Query Tool)
-- "Onlayn do'kon": bitta jadval — buyurtma, 30 qator. Do'kon Uzum'ga o'xshaydi,
-- lekin ismlar va buyurtmalar o'ylab topilgan, narxlar taxminiy.
--
-- Qanday ishlatiladi:
--   * har so'rovni ALOHIDA bajaring: so'rovni sichqoncha bilan belgilang → F5;
--   * bir nechta SELECT'ni birdan bajarsangiz, pgAdmin faqat oxirgisining natijasini ko'rsatadi;
--   * "XATO" deb yozilgan so'rovlar ataylab xato beradi — bu darsning bir qismi.
-- Natija har so'rov ostida izohda. Hammasi PGlite (PostgreSQL 19.0) da tekshirilgan, 2026-12-13.

-- =====================================================================
-- 0. Baza — alohida, uy vazifasidagi jadvallaringizga tegmaydi (sl. 5)
-- pgAdmin: Databases → o'ng tugma → Create → Database → karimov_dokon → Save.
-- karimov_dokon ni tanlab → Tools → Query Tool.
-- =====================================================================

-- =====================================================================
-- 1-blok. Jadval va 30 ta buyurtma — chatga tashlanadi (sl. 5)
-- =====================================================================
CREATE TABLE buyurtma (
    buyurtma_id INT PRIMARY KEY,
    mijoz       VARCHAR(30) NOT NULL,
    shahar      VARCHAR(20) NOT NULL,
    mahsulot    VARCHAR(40) NOT NULL,
    kategoriya  VARCHAR(20) NOT NULL,
    narx        INT NOT NULL,       -- bitta donasi, so'm
    soni        SMALLINT NOT NULL DEFAULT 1,
    tolov       VARCHAR(10) NOT NULL,
    holat       VARCHAR(12) NOT NULL,
    sana        DATE NOT NULL,
    promokod    VARCHAR(10)         -- ko'pincha bo'sh (NULL)
);

INSERT INTO buyurtma VALUES
(1, 'Aziz K.', 'Toshkent', 'Redmi Note 13', 'Telefon', 2650000, 1, 'Click', 'yetkazildi', '2026-11-02', 'YANGI10'),
(2, 'Jasur T.', 'Samarqand', 'Sariq devni minib', 'Kitob', 55000, 1, 'Naqd', 'yetkazildi', '2026-11-03', NULL),
(3, 'Madina Y.', 'Farg''ona', 'Qishki kurtka', 'Kiyim', 690000, 1, 'Payme', 'yetkazildi', '2026-11-05', 'YANGI10'),
(4, 'Dilnoza R.', 'Toshkent', 'Philips dazmol', 'Maishiy texnika', 500000, 1, 'Click', 'yetkazildi', '2026-11-07', NULL),
(5, 'Bobur Q.', 'Namangan', 'Guruch Lazer 5 kg', 'Oziq-ovqat', 95000, 2, 'Naqd', 'yetkazildi', '2026-11-08', NULL),
(6, 'Sardor B.', 'Toshkent', 'iPhone 15', 'Telefon', 11900000, 1, 'Payme', 'yetkazildi', '2026-11-11', 'SALE11'),
(7, 'Nodira S.', 'Andijon', 'Nike krossovka', 'Kiyim', 1150000, 1, 'Click', 'yetkazildi', '2026-11-11', 'SALE11'),
(8, 'Kamola H.', 'Buxoro', 'Artel muzlatkich', 'Maishiy texnika', 5900000, 1, 'Payme', 'yetkazildi', '2026-11-11', 'SALE11'),
(9, 'Aziz K.', 'Toshkent', 'JBL quloqchin', 'Elektronika', 690000, 1, 'Click', 'bekor', '2026-11-11', 'SALE11'),
(10, 'Shahzoda A.', 'Samarqand', 'Samsung Galaxy A15', 'Telefon', 2190000, 1, 'Payme', 'yetkazildi', '2026-11-11', 'SALE11'),
(11, 'Otabek M.', 'Farg''ona', 'Atomic Habits', 'Kitob', 89000, 1, 'Naqd', 'yetkazildi', '2026-11-14', 'YANGI10'),
(12, 'Malika N.', 'Andijon', 'Asal 1 kg', 'Oziq-ovqat', 140000, 1, 'Click', 'yetkazildi', '2026-11-17', 'YANGI10'),
(13, 'Jasur T.', 'Samarqand', 'Lenovo noutbuk', 'Elektronika', 7400000, 1, 'Payme', 'yetkazildi', '2026-11-19', NULL),
(14, 'Dilnoza R.', 'Toshkent', 'Paypoq (5 juft)', 'Kiyim', 45000, 2, 'Naqd', 'yetkazildi', '2026-11-21', NULL),
(15, 'Javohir E.', 'Namangan', 'Redmi 13C', 'Telefon', 1450000, 1, 'Click', 'yetkazildi', '2026-11-24', NULL),
(16, 'Madina Y.', 'Farg''ona', 'Samsung kir yuvish mashinasi', 'Maishiy texnika', 6200000, 1, 'Payme', 'yetkazildi', '2026-11-27', NULL),
(17, 'Kamola H.', 'Buxoro', 'Alkimyogar', 'Kitob', 65000, 1, 'Naqd', 'yetkazildi', '2026-11-28', NULL),
(18, 'Aziz K.', 'Toshkent', 'SQL asoslari', 'Kitob', 120000, 1, 'Click', 'yetkazildi', '2026-11-30', NULL),
(19, 'Bobur Q.', 'Namangan', 'Artel isitgich', 'Maishiy texnika', 650000, 1, 'Payme', 'yetkazildi', '2026-12-01', NULL),
(20, 'Sardor B.', 'Toshkent', 'Samsung Galaxy S24', 'Telefon', 9800000, 1, 'Click', 'bekor', '2026-12-02', NULL),
(21, 'Nodira S.', 'Andijon', 'Sharf', 'Kiyim', 85000, 1, 'Naqd', 'yetkazildi', '2026-12-03', NULL),
(22, 'Jasur T.', 'Samarqand', 'Logitech sichqoncha', 'Elektronika', 120000, 1, 'Click', 'yetkazildi', '2026-12-04', NULL),
(23, 'Kamola H.', 'Buxoro', 'Choy 100 paket', 'Oziq-ovqat', 32000, 3, 'Naqd', 'yetkazildi', '2026-12-05', NULL),
(24, 'Dilnoza R.', 'Toshkent', 'Ingliz tili grammatikasi', 'Kitob', 98000, 1, 'Payme', 'kutilmoqda', '2026-12-06', NULL),
(25, 'Otabek M.', 'Farg''ona', 'Xiaomi powerbank', 'Elektronika', 260000, 1, 'Click', 'kutilmoqda', '2026-12-07', NULL),
(26, 'Malika N.', 'Andijon', 'Samsung Galaxy A15', 'Telefon', 2190000, 1, 'Payme', 'kutilmoqda', '2026-12-08', NULL),
(27, 'Javohir E.', 'Namangan', 'Bodom 500 g', 'Oziq-ovqat', 89000, 2, 'Naqd', 'bekor', '2026-12-09', NULL),
(28, 'Aziz K.', 'Toshkent', 'Elektr choynak', 'Maishiy texnika', 189000, 1, 'Payme', 'kutilmoqda', '2026-12-10', NULL),
(29, 'Shahzoda A.', 'Samarqand', 'Shapka', 'Kiyim', 79000, 1, 'Click', 'yetkazildi', '2026-12-11', NULL),
(30, 'Madina Y.', 'Farg''ona', 'Qishki etik', 'Kiyim', 890000, 1, 'Payme', 'kutilmoqda', '2026-12-12', NULL);
-- Messages: INSERT 0 30


-- =====================================================================
-- 2-blok. SELECT va FROM: qaysi ustunlar? (sl. 6)
-- =====================================================================
SELECT * FROM buyurtma;
-- 30 qator, 11 ustun

SELECT mahsulot, narx, soni, narx * soni AS summa
FROM buyurtma;
-- 30 qator; 5-qator: Guruch Lazer 5 kg | 95000 | 2 | 190000
--          23-qator: Choy 100 paket    | 32000 | 3 |  96000

-- Qaysi shaharlardan buyurtma kelgan? (takrorlarsiz)
SELECT DISTINCT shahar
FROM buyurtma;
-- 6 qator: Toshkent, Samarqand, Farg'ona, Andijon, Namangan, Buxoro (tartib boshqacha bo'lishi mumkin)


-- =====================================================================
-- 3-blok. WHERE: qaysi qatorlar? (sl. 7)
-- =====================================================================
SELECT buyurtma_id, mijoz, mahsulot, narx
FROM buyurtma
WHERE shahar = 'Samarqand';
-- 5 qator: 2 Sariq devni minib · 10 Samsung Galaxy A15 · 13 Lenovo noutbuk · 22 Logitech sichqoncha · 29 Shapka

SELECT buyurtma_id, mahsulot, narx, holat
FROM buyurtma
WHERE narx >= 5000000;
-- 5 qator: iPhone 15 11900000 · Artel muzlatkich 5900000 · Lenovo noutbuk 7400000
--          Samsung kir yuvish mashinasi 6200000 · Samsung Galaxy S24 9800000 (bekor)

-- 11.11 — chegirmalar kuni
SELECT buyurtma_id, mijoz, mahsulot, promokod
FROM buyurtma
WHERE sana = '2026-11-11';
-- 5 qator (6–10), hammasida SALE11


-- =====================================================================
-- 4-blok. AND, OR, NOT (sl. 8)
-- =====================================================================
-- Toshkentdan, Click bilan to'langan
SELECT buyurtma_id, mijoz, mahsulot, narx
FROM buyurtma
WHERE shahar = 'Toshkent' AND tolov = 'Click';
-- 5 qator: 1 Redmi Note 13 · 4 Philips dazmol · 9 JBL quloqchin · 18 SQL asoslari · 20 Samsung Galaxy S24

-- Kitob yoki telefon
SELECT buyurtma_id, mahsulot, kategoriya
FROM buyurtma
WHERE kategoriya = 'Kitob' OR kategoriya = 'Telefon';
-- 11 qator (6 telefon + 5 kitob)

-- Bekor qilinmaganlar: ikkala yozuv bir xil
SELECT COUNT(*) FROM buyurtma WHERE NOT holat = 'bekor';
-- 27
SELECT COUNT(*) FROM buyurtma WHERE holat <> 'bekor';
-- 27

-- Kuryer kechikdi: hali kutilmoqda va 8-dekabr yoki undan oldin berilgan
SELECT buyurtma_id, mijoz, mahsulot, sana
FROM buyurtma
WHERE holat = 'kutilmoqda' AND sana <= '2026-12-08';
-- 3 qator: 24 Dilnoza R. · 25 Otabek M. · 26 Malika N.


-- =====================================================================
-- 5-blok. Qavs tuzog'i: Toshkent yoki Samarqanddan, 1 mln so'mdan qimmat (sl. 10–11)
-- So'rovnoma 1 dan KEYIN bajaring.
-- =====================================================================
-- A) qavssiz: AND birinchi bajariladi → Toshkentning HAMMA buyurtmasi chiqadi
SELECT buyurtma_id, shahar, mahsulot, narx
FROM buyurtma
WHERE shahar = 'Toshkent' OR shahar = 'Samarqand' AND narx > 1000000;
-- 11 qator: Toshkentning 9 tasi (45000 so'mlik paypoq ham!) + Samarqandning 2 tasi

-- C) to'g'risi — qavs bilan
SELECT buyurtma_id, shahar, mahsulot, narx
FROM buyurtma
WHERE (shahar = 'Toshkent' OR shahar = 'Samarqand') AND narx > 1000000;
-- 5 qator: 1 Redmi Note 13 · 6 iPhone 15 · 10 Samsung Galaxy A15 · 13 Lenovo noutbuk · 20 Samsung Galaxy S24

-- B) bitta buyurtma bir vaqtda ikki shaharda bo'lolmaydi
SELECT buyurtma_id, shahar, mahsulot, narx
FROM buyurtma
WHERE shahar = 'Toshkent' AND shahar = 'Samarqand' AND narx > 1000000;
-- 0 qator

-- Qisqasi: IN bilan
SELECT buyurtma_id, shahar, mahsulot, narx
FROM buyurtma
WHERE shahar IN ('Toshkent', 'Samarqand') AND narx > 1000000;
-- 5 qator, C bilan bir xil


-- =====================================================================
-- 6-blok. IN, BETWEEN, LIKE (sl. 12–13)
-- =====================================================================
-- Vodiydan kelgan buyurtmalar
SELECT buyurtma_id, mijoz, shahar, mahsulot
FROM buyurtma
WHERE shahar IN ('Andijon', 'Namangan', 'Farg''ona');
-- 13 qator

-- 100 mingdan 500 minggacha — chegaralar ham kiradi
SELECT buyurtma_id, mahsulot, narx
FROM buyurtma
WHERE narx BETWEEN 100000 AND 500000;
-- 6 qator: 4 Philips dazmol 500000 (chegara!) · 12 Asal 1 kg 140000 · 18 SQL asoslari 120000
--          22 Logitech sichqoncha 120000 · 25 Xiaomi powerbank 260000 · 28 Elektr choynak 189000

-- Noyabrdagi buyurtmalar soni
SELECT COUNT(*)
FROM buyurtma
WHERE sana BETWEEN '2026-11-01' AND '2026-11-30';
-- 18

-- Samsung bilan boshlanadigan mahsulotlar
SELECT buyurtma_id, mahsulot, kategoriya, narx
FROM buyurtma
WHERE mahsulot LIKE 'Samsung%';
-- 4 qator: Galaxy A15 (2 marta), Galaxy S24 va... kir yuvish mashinasi

-- Faqat Samsung telefonlari
SELECT buyurtma_id, mahsulot, narx
FROM buyurtma
WHERE mahsulot LIKE 'Samsung%' AND kategoriya = 'Telefon';
-- 3 qator

-- Ichida Galaxy so'zi bor
SELECT buyurtma_id, mahsulot
FROM buyurtma
WHERE mahsulot LIKE '%Galaxy%';
-- 3 qator

-- Kichik harf bilan: PostgreSQL'da LIKE katta-kichik harfni farqlaydi
SELECT buyurtma_id, mahsulot
FROM buyurtma
WHERE mahsulot LIKE 'samsung%';
-- 0 qator

-- ILIKE farqlamaydi (faqat PostgreSQL'da bor; MySQL'da oddiy LIKE ham farqlamaydi)
SELECT buyurtma_id, mahsulot
FROM buyurtma
WHERE mahsulot ILIKE 'samsung%';
-- 4 qator

-- XATO · apostrof matnni yopib qo'ydi. To'g'risi: 'Farg''ona'
SELECT * FROM buyurtma WHERE shahar = 'Farg'ona';
-- ERROR: syntax error at or near "ona"


-- =====================================================================
-- 7-blok. NULL — "noma'lum" (sl. 14–16)
-- =====================================================================
-- So'rovnoma 2 dan KEYIN bajaring: = NULL hech qachon ishlamaydi
SELECT * FROM buyurtma WHERE promokod = NULL;
-- 0 qator (xato ham bermaydi!)

SELECT COUNT(*) FROM buyurtma WHERE promokod IS NULL;
-- 21

SELECT COUNT(*) FROM buyurtma WHERE promokod IS NOT NULL;
-- 9

-- Ikki "bilmayman" tengmi? Baza buni ham bilmaydi
SELECT NULL = NULL;
-- [null]   (taqqoslash ham NULL beradi; SELECT NULL IS NULL; esa — true)

-- NULL tuzog'i: YANGI10 ishlatilmagan buyurtmalar. Kutamiz: 30 - 4 = 26
SELECT buyurtma_id, mijoz, promokod
FROM buyurtma
WHERE promokod <> 'YANGI10';
-- 5 qator — faqat SALE11'lar. 21 ta promokodsiz buyurtma chiqmadi!

-- To'g'risi
SELECT COUNT(*)
FROM buyurtma
WHERE promokod <> 'YANGI10' OR promokod IS NULL;
-- 26


-- =====================================================================
-- 8-blok. ORDER BY va LIMIT (sl. 18)
-- =====================================================================
-- Eng qimmat 3 ta yetkazilgan buyurtma
SELECT buyurtma_id, mahsulot, narx
FROM buyurtma
WHERE holat = 'yetkazildi'
ORDER BY narx DESC
LIMIT 3;
-- 6 iPhone 15 11900000 · 13 Lenovo noutbuk 7400000 · 16 Samsung kir yuvish mashinasi 6200000

-- Avval shahar (A–Z), shahar ichida — qimmatidan arzoniga
SELECT shahar, mahsulot, narx
FROM buyurtma
ORDER BY shahar, narx DESC;
-- Andijon: Samsung Galaxy A15 2190000, Nike krossovka 1150000, Asal 1 kg 140000, Sharf 85000;
-- Buxoro: Artel muzlatkich 5900000, ...  (30 qator)


-- =====================================================================
-- 9-blok. Agregat funksiyalar: 30 qator → 1 qator (sl. 20)
-- =====================================================================
SELECT COUNT(*)          AS jami,
       SUM(narx * soni)  AS savdo,
       ROUND(AVG(narx))  AS ortacha_narx,
       MIN(narx)         AS eng_arzon,
       MAX(narx)         AS eng_qimmat
FROM buyurtma;
-- 30 | 56104000 | 1860367 | 32000 | 11900000
-- ROUND'siz AVG: 1860366.666666666667

-- COUNT(*) hamma qatorni sanaydi, COUNT(ustun) — faqat NULL bo'lmaganini
SELECT COUNT(*)               AS buyurtmalar,
       COUNT(promokod)        AS promokodli,
       COUNT(DISTINCT mijoz)  AS mijozlar,
       COUNT(DISTINCT shahar) AS shaharlar
FROM buyurtma;
-- 30 | 9 | 12 | 6

-- O'rtacha narx 1,86 mln. Nechta buyurtma 1 mln dan arzon?
SELECT COUNT(*) FROM buyurtma WHERE narx < 1000000;
-- 20


-- =====================================================================
-- 10-blok. GROUP BY: uyumlarga ajratib sanash (sl. 21–23)
-- =====================================================================
-- Click mi, Payme mi?
SELECT tolov,
       COUNT(*)          AS buyurtmalar,
       SUM(narx * soni)  AS summa
FROM buyurtma
GROUP BY tolov
ORDER BY summa DESC;
-- Payme | 11 | 38297000
-- Click | 11 | 16959000
-- Naqd  |  8 |   848000

-- Qaysi shahar ko'p buyurtma beradi? (teng bo'lsa — alifbo bo'yicha)
SELECT shahar, COUNT(*) AS buyurtmalar
FROM buyurtma
GROUP BY shahar
ORDER BY buyurtmalar DESC, shahar;
-- Toshkent 9 · Farg'ona 5 · Samarqand 5 · Andijon 4 · Namangan 4 · Buxoro 3

-- Qaysi kategoriya ko'p pul keltirdi (faqat yetkazilganlar)?
SELECT kategoriya, SUM(narx * soni) AS savdo
FROM buyurtma
WHERE holat = 'yetkazildi'
GROUP BY kategoriya
ORDER BY savdo DESC;
-- Telefon 18190000 · Maishiy texnika 13250000 · Elektronika 7520000
-- Kiyim 2094000 · Oziq-ovqat 426000 · Kitob 329000

-- XATO · mahsulot GROUP BY'da ham, agregat ichida ham emas
SELECT shahar, mahsulot, COUNT(*)
FROM buyurtma
GROUP BY shahar;
-- ERROR: column "buyurtma.mahsulot" must appear in the GROUP BY clause or be used in an aggregate function


-- =====================================================================
-- 11-blok. HAVING: guruhlardan tanlash (sl. 24)
-- =====================================================================
-- Doimiy mijozlar (3 va undan ko'p buyurtma) — keshbek beramiz
SELECT mijoz, COUNT(*) AS buyurtmalar
FROM buyurtma
GROUP BY mijoz
HAVING COUNT(*) >= 3
ORDER BY buyurtmalar DESC, mijoz;
-- Aziz K. 4 · Dilnoza R. 3 · Jasur T. 3 · Kamola H. 3 · Madina Y. 3

-- XATO · agregat WHERE'da ishlamaydi: WHERE guruhlashdan OLDIN bajariladi
SELECT mijoz, COUNT(*)
FROM buyurtma
WHERE COUNT(*) >= 3
GROUP BY mijoz;
-- ERROR: aggregate functions are not allowed in WHERE


-- =====================================================================
-- 12-blok. Hammasi bitta so'rovda (sl. 26)
-- Savol: yetkazilgan buyurtmalar bo'yicha savdosi 5 mln so'mdan oshgan shaharlar, kattasidan.
-- Bajarilish tartibi: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT
-- =====================================================================
SELECT shahar,
       COUNT(*)          AS buyurtmalar,
       SUM(narx * soni)  AS savdo
FROM buyurtma
WHERE holat = 'yetkazildi'
GROUP BY shahar
HAVING SUM(narx * soni) > 5000000
ORDER BY savdo DESC;
-- Toshkent 5 15260000 · Samarqand 5 9844000 · Farg'ona 3 6979000 · Buxoro 3 6061000

-- XATO · WHERE bajarilayotganda "summa" degan nom hali yo'q (u SELECT'da beriladi)
SELECT mahsulot, narx * soni AS summa
FROM buyurtma
WHERE summa > 1000000;
-- ERROR: column "summa" does not exist

-- To'g'risi: WHERE'da ifodaning o'zi. ORDER BY'da esa nom ishlaydi
SELECT mahsulot, narx * soni AS summa
FROM buyurtma
WHERE narx * soni > 1000000
ORDER BY summa DESC;
-- 10 qator, iPhone 15 dan Nike krossovka gacha


-- =====================================================================
-- L-blok. LeetCode masalalarining misol jadvallari (sl. 9, 17, 19, 27–28)
-- Darsdan OLDIN bir marta bajaring (shu karimov_dokon bazasida). Talabalar chatga yozgan
-- yechimni shu jadvallarda bajarib ko'rsatasiz. Shartlar: leetcode.com/problems/<nomi>/
-- =====================================================================
-- 1757. Recyclable and Low Fat Products  (recyclable-and-low-fat-products)
CREATE TABLE products (product_id INT PRIMARY KEY, low_fats CHAR(1), recyclable CHAR(1));
INSERT INTO products VALUES (0, 'Y', 'N'), (1, 'Y', 'Y'), (2, 'N', 'Y'), (3, 'Y', 'Y'), (4, 'N', 'N');

-- 584. Find Customer Referee  (find-customer-referee)
CREATE TABLE customer (id INT PRIMARY KEY, name VARCHAR(25), referee_id INT);
INSERT INTO customer VALUES (1, 'Will', NULL), (2, 'Jane', NULL), (3, 'Alex', 2),
                            (4, 'Bill', NULL), (5, 'Zack', 1), (6, 'Mark', 2);

-- 620. Not Boring Movies  (not-boring-movies)
CREATE TABLE cinema (id INT PRIMARY KEY, movie VARCHAR(255), description VARCHAR(255), rating NUMERIC(3,1));
INSERT INTO cinema VALUES (1, 'War', 'great 3D', 8.9), (2, 'Science', 'fiction', 8.5),
                          (3, 'irish', 'boring', 6.2), (4, 'Ice song', 'Fantacy', 8.6),
                          (5, 'House card', 'Interesting', 9.1);

-- 1729. Find Followers Count  (find-followers-count)
CREATE TABLE followers (user_id INT, follower_id INT, PRIMARY KEY (user_id, follower_id));
INSERT INTO followers VALUES (0, 1), (1, 0), (2, 0), (2, 1);

-- 596. Classes With at Least 5 Students  (classes-more-than-5-students)
CREATE TABLE courses (student VARCHAR(255), class VARCHAR(255), PRIMARY KEY (student, class));
INSERT INTO courses VALUES ('A', 'Math'), ('B', 'English'), ('C', 'Math'), ('D', 'Biology'),
                           ('E', 'Math'), ('F', 'Computer'), ('G', 'Math'), ('H', 'Math'), ('I', 'Math');

-- 2356. Number of Unique Subjects Taught by Each Teacher  (number-of-unique-subjects-taught-by-each-teacher)
CREATE TABLE teacher (teacher_id INT, subject_id INT, dept_id INT, PRIMARY KEY (subject_id, dept_id));
INSERT INTO teacher VALUES (1, 2, 3), (1, 2, 4), (1, 3, 3), (2, 1, 1), (2, 2, 1), (2, 3, 1), (2, 4, 1);

-- ----- Yechimlar (talabalar chatga yozganidan keyin) -----
-- 1757
SELECT product_id
FROM products
WHERE low_fats = 'Y' AND recyclable = 'Y';
-- 1, 3

-- 584 · tuzoq: faqat Zack chiqadi
SELECT name FROM customer WHERE referee_id <> 2;
-- Zack

-- 584 · to'g'risi
SELECT name
FROM customer
WHERE referee_id <> 2 OR referee_id IS NULL;
-- Will, Jane, Bill, Zack

-- 620 · % — bo'linmaning qoldig'i: toq sonni 2 ga bo'lsak, qoldiq 1
SELECT *
FROM cinema
WHERE id % 2 = 1 AND description <> 'boring'
ORDER BY rating DESC;
-- 5 House card Interesting 9.1 · 1 War great 3D 8.9

-- 1729
SELECT user_id, COUNT(follower_id) AS followers_count
FROM followers
GROUP BY user_id
ORDER BY user_id;
-- (0, 1) · (1, 1) · (2, 2)

-- 596
SELECT class
FROM courses
GROUP BY class
HAVING COUNT(student) >= 5;
-- Math

-- 2356
SELECT teacher_id, COUNT(DISTINCT subject_id) AS cnt
FROM teacher
GROUP BY teacher_id;
-- (1, 2) · (2, 4)


-- =====================================================================
-- B reja: biror narsa chalkashib ketsa — o'chirib, 1-blokdan qaytadan
-- DROP TABLE IF EXISTS buyurtma;
-- LeetCode jadvallari: DROP TABLE IF EXISTS products, customer, cinema, followers, courses, teacher;
-- =====================================================================
