# MB 4-amaliy — pgAdmin'da ketma-ket bajarish

Slaydlar tartibida. Har so'rovni pgAdmin Query Tool'ga qo'ying (yoki belgilang) → **F5**. Ostida — chiqishi kerak bo'lgan natija (PostgreSQL 19 da tekshirilgan). "XATO" deganlari ataylab xato beradi.

**Tayyorlov:** pgAdmin → kechagi `karimov_univer2` → Tools → Query Tool. Kecha bajarilmagan bo'lsa — Databases → Create → Database → `karimov_univer2` → 1-blok, keyin 2-blok.

---

## 1-blok. Kecha qatnashmaganlar uchun: jadvallar va ma'lumot (3-amaliydagi 1-blokning o'zi)

### Faqat familiya_univer2 bazasi bo'lmaganlar bajaradi

```sql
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
```

**Natija:** Messages: INSERT 0 24 (oxirgi buyruq). Ikkinchi marta bajarilsa — relation "fakultet" already exists.

---

## 2-blok. Bugungi yangiliklar — HAMMA bajaradi (sl. 2)

### sl. 2 · Yangi fan (imtihoni hali yo'q) va ko'chib kelgan talaba (bahosi hali yo'q)

```sql
INSERT INTO fan (nomi, kredit) VALUES
('Dasturlash asoslari', 5);
INSERT INTO talaba (familiya, ism, tugilgan_sana, telefon, guruh_id) VALUES
('Usmonov', 'Jahongir', '2006-10-05', '+998977774411', 2);
```

**Natija:** Messages: INSERT 0 1. Ikkinchi marta: duplicate key value violates unique constraint "fan_nomi_key" — demak, avval bajarilgan, hech narsa qilmang.

### sl. 2 · Tekshirish: har jadvalda nechta qator

```sql
SELECT (SELECT COUNT(*) FROM fakultet) AS fakultet, (SELECT COUNT(*) FROM guruh) AS guruh,
       (SELECT COUNT(*) FROM talaba) AS talaba, (SELECT COUNT(*) FROM fan) AS fan,
       (SELECT COUNT(*) FROM baho) AS baho;
```

**Natija — 1 qator:**

| fakultet | guruh | talaba | fan | baho |
|---|---|---|---|---|
| 3 | 3 | 13 | 4 | 24 |

---

## 3-blok. JOIN: ikki va uch jadval (sl. 1–18)

### sl. 6 · Talabalar ro'yxati — guruh nomi bilan

```sql
SELECT talaba.familiya, talaba.ism, guruh.nomi
FROM talaba
JOIN guruh ON talaba.guruh_id = guruh.guruh_id
ORDER BY guruh.nomi, talaba.familiya;
```

**Natija — 13 qator:**

| familiya | ism | nomi |
|---|---|---|
| Hamidov | Otabek | IQ-24 |
| Sobirova | Shahzoda | IQ-24 |
| Yusupova | Madina | IQ-24 |
| Abdullayev | Javohir | KI-25 |
| Ergasheva | Nodira | KI-25 |
| Karimov | Aziz | KI-25 |
| Qodirov | Bobur | KI-25 |
| Rahimova | Dilnoza | KI-25 |
| G'ulomov | Sardor | SI-25 |
| Nurmatova | Malika | SI-25 |
| Tolipov | Sardor | SI-25 |
| Toshmatov | Jasur | SI-25 |
| Usmonov | Jahongir | SI-25 |

### sl. 7 · Xuddi shu — qisqa nomlar (alias) bilan

```sql
SELECT t.familiya, t.ism, g.nomi AS guruh
FROM talaba t
JOIN guruh g ON t.guruh_id = g.guruh_id
ORDER BY g.nomi, t.familiya;
```

**Natija — 13 qator:**

| familiya | ism | guruh |
|---|---|---|
| Hamidov | Otabek | IQ-24 |
| Sobirova | Shahzoda | IQ-24 |
| Yusupova | Madina | IQ-24 |
| Abdullayev | Javohir | KI-25 |
| Ergasheva | Nodira | KI-25 |
| Karimov | Aziz | KI-25 |
| Qodirov | Bobur | KI-25 |
| Rahimova | Dilnoza | KI-25 |
| G'ulomov | Sardor | SI-25 |
| Nurmatova | Malika | SI-25 |
| Tolipov | Sardor | SI-25 |
| Toshmatov | Jasur | SI-25 |
| Usmonov | Jahongir | SI-25 |

### sl. 7 · XATO · guruh_id ikkala jadvalda bor — qaysi biri?

```sql
SELECT familiya, guruh_id, nomi
FROM talaba
JOIN guruh ON talaba.guruh_id = guruh.guruh_id;
```

**Natija — xato (ataylab):** `ERROR: column reference "guruh_id" is ambiguous`

### sl. 7 · XATO · qisqa nom berilgandan keyin to'liq nom ishlamaydi

```sql
SELECT talaba.familiya
FROM talaba t
JOIN guruh g ON t.guruh_id = g.guruh_id;
```

**Natija — xato (ataylab):** `ERROR: invalid reference to FROM-clause entry for table "talaba"`

### sl. 7 · XATO · ON yozilmagan

```sql
SELECT * FROM talaba JOIN guruh;
```

**Natija — xato (ataylab):** `ERROR: syntax error at or near ";"`

### sl. 18 · JOIN'siz (vergul bilan), WHERE'siz: har talaba × har guruh = 13 × 3

```sql
SELECT t.familiya, g.nomi
FROM talaba t, guruh g
ORDER BY t.talaba_id, g.guruh_id;
```

**Natija — 39 qator:**

| familiya | nomi |
|---|---|
| Karimov | KI-25 |
| Karimov | SI-25 |
| Karimov | IQ-24 |
| Rahimova | KI-25 |
| Rahimova | SI-25 |
| Rahimova | IQ-24 |
| Toshmatov | KI-25 |
| Toshmatov | SI-25 |
| Toshmatov | IQ-24 |
| Yusupova | KI-25 |
| Yusupova | SI-25 |
| Yusupova | IQ-24 |
| G'ulomov | KI-25 |
| G'ulomov | SI-25 |
| G'ulomov | IQ-24 |
| … | |

### sl. 18 · Eski yozuv, WHERE bilan — JOIN bilan bir xil natija

```sql
SELECT t.familiya, g.nomi
FROM talaba t, guruh g
WHERE t.guruh_id = g.guruh_id
ORDER BY g.nomi, t.familiya;
```

**Natija — 13 qator:**

| familiya | nomi |
|---|---|
| Hamidov | IQ-24 |
| Sobirova | IQ-24 |
| Yusupova | IQ-24 |
| Abdullayev | KI-25 |
| Ergasheva | KI-25 |
| Karimov | KI-25 |
| Qodirov | KI-25 |
| Rahimova | KI-25 |
| G'ulomov | SI-25 |
| Nurmatova | SI-25 |
| Tolipov | SI-25 |
| Toshmatov | SI-25 |
| Usmonov | SI-25 |

### sl. 1, 9 · Qarzdorlar — ism va fan nomi bilan (kecha: talaba_id 3, 8, 10, 12)

```sql
SELECT t.familiya, t.ism, f.nomi AS fan, b.ball
FROM baho b
JOIN talaba t ON b.talaba_id = t.talaba_id
JOIN fan f    ON b.fan_id = f.fan_id
WHERE b.ball < 60
ORDER BY b.ball;
```

**Natija — 4 qator:**

| familiya | ism | fan | ball |
|---|---|---|---|
| Hamidov | Otabek | Ma'lumotlar bazasi | 45 |
| Tolipov | Sardor | Oliy matematika | 52 |
| Abdullayev | Javohir | Kompyuter tarmoqlari | 55 |
| Toshmatov | Jasur | Ma'lumotlar bazasi | 58 |

### sl. 11 · Ergasheva Nodiraning baholari (id'sini bilmasak ham)

```sql
SELECT f.nomi AS fan, b.ball, b.sana
FROM baho b
JOIN talaba t ON b.talaba_id = t.talaba_id
JOIN fan f    ON b.fan_id = f.fan_id
WHERE t.familiya = 'Ergasheva'
ORDER BY b.sana;
```

**Natija — 3 qator:**

| fan | ball | sana |
|---|---|---|
| Ma'lumotlar bazasi | 95 | 2026-12-10 |
| Kompyuter tarmoqlari | 96 | 2026-12-11 |
| Oliy matematika | 91 | 2026-12-12 |

### sl. 13 · Qaysi fan eng qiyin — fan nomi bilan

```sql
SELECT f.nomi AS fan, COUNT(*) AS baholar,
       ROUND(AVG(b.ball), 1) AS ortacha
FROM baho b
JOIN fan f ON b.fan_id = f.fan_id
GROUP BY f.nomi
ORDER BY ortacha;
```

**Natija — 3 qator:**

| fan | baholar | ortacha |
|---|---|---|
| Oliy matematika | 8 | 73.4 |
| Ma'lumotlar bazasi | 10 | 76.5 |
| Kompyuter tarmoqlari | 6 | 78.8 |

### sl. 15 · Qaysi guruh yaxshiroq o'qiydi: baho → talaba → guruh

```sql
SELECT g.nomi AS guruh, COUNT(*) AS baholar,
       ROUND(AVG(b.ball), 1) AS ortacha
FROM baho b
JOIN talaba t ON b.talaba_id = t.talaba_id
JOIN guruh g  ON t.guruh_id = g.guruh_id
GROUP BY g.nomi
ORDER BY ortacha DESC;
```

**Natija — 3 qator:**

| guruh | baholar | ortacha |
|---|---|---|
| KI-25 | 10 | 85.7 |
| IQ-24 | 6 | 72.5 |
| SI-25 | 8 | 66.6 |

### sl. 16 · Har fakultetda nechta talaba: talaba → guruh → fakultet

```sql
SELECT f.nomi AS fakultet, COUNT(*) AS talabalar
FROM talaba t
JOIN guruh g    ON t.guruh_id = g.guruh_id
JOIN fakultet f ON g.fakultet_id = f.fakultet_id
GROUP BY f.nomi
ORDER BY talabalar DESC;
```

**Natija — 2 qator:**

| fakultet | talabalar |
|---|---|
| Kompyuter injiniringi | 10 |
| Iqtisodiyot | 3 |

### sl. 16 · XATO · nomi — ham guruhda, ham fakultetda

```sql
SELECT nomi, COUNT(*)
FROM talaba t
JOIN guruh g    ON t.guruh_id = g.guruh_id
JOIN fakultet f ON g.fakultet_id = f.fakultet_id
GROUP BY nomi;
```

**Natija — xato (ataylab):** `ERROR: column reference "nomi" is ambiguous`

---

## 4-blok. LEFT JOIN: juftligi yo'q qatorlar ham (sl. 20–33)

### sl. 20 · JOIN bilan: Usmonov tushib qoladi (12 qator)

```sql
SELECT t.familiya, t.ism,
       COUNT(b.fan_id) AS imtihonlar
FROM talaba t
JOIN baho b ON t.talaba_id = b.talaba_id
GROUP BY t.familiya, t.ism
ORDER BY imtihonlar, t.familiya;
```

**Natija — 12 qator:**

| familiya | ism | imtihonlar |
|---|---|---|
| Abdullayev | Javohir | 1 |
| Qodirov | Bobur | 1 |
| G'ulomov | Sardor | 2 |
| Hamidov | Otabek | 2 |
| Nurmatova | Malika | 2 |
| Rahimova | Dilnoza | 2 |
| Sobirova | Shahzoda | 2 |
| Tolipov | Sardor | 2 |
| Toshmatov | Jasur | 2 |
| Yusupova | Madina | 2 |
| Ergasheva | Nodira | 3 |
| Karimov | Aziz | 3 |

### sl. 20 · LEFT JOIN: har talaba nechta imtihon topshirgan — hammasi, Usmonov ham

```sql
SELECT t.familiya, t.ism,
       COUNT(b.fan_id) AS imtihonlar
FROM talaba t
LEFT JOIN baho b ON t.talaba_id = b.talaba_id
GROUP BY t.familiya, t.ism
ORDER BY imtihonlar, t.familiya;
```

**Natija — 13 qator:**

| familiya | ism | imtihonlar |
|---|---|---|
| Usmonov | Jahongir | 0 |
| Abdullayev | Javohir | 1 |
| Qodirov | Bobur | 1 |
| G'ulomov | Sardor | 2 |
| Hamidov | Otabek | 2 |
| Nurmatova | Malika | 2 |
| Rahimova | Dilnoza | 2 |
| Sobirova | Shahzoda | 2 |
| Tolipov | Sardor | 2 |
| Toshmatov | Jasur | 2 |
| Yusupova | Madina | 2 |
| Ergasheva | Nodira | 3 |
| Karimov | Aziz | 3 |

### sl. 21 · COUNT(*) bilan — Usmonovga 1 chiqadi (NULL qator ham qator)

```sql
SELECT t.familiya, COUNT(*) AS imtihonlar
FROM talaba t
LEFT JOIN baho b ON t.talaba_id = b.talaba_id
GROUP BY t.familiya
ORDER BY imtihonlar, t.familiya
LIMIT 3;
```

**Natija — 3 qator:**

| familiya | imtihonlar |
|---|---|
| Abdullayev | 1 |
| Qodirov | 1 |
| Usmonov | 1 |

### sl. 21 · LEFT JOIN natijasi guruhlashsiz: 24 juft + Usmonov

```sql
SELECT t.familiya, b.fan_id, b.ball
FROM talaba t
LEFT JOIN baho b ON t.talaba_id = b.talaba_id
ORDER BY t.talaba_id, b.fan_id;
```

**Natija — 25 qator:**

| familiya | fan_id | ball |
|---|---|---|
| Karimov | 1 | 86 |
| Karimov | 2 | 74 |
| Karimov | 3 | 94 |
| Rahimova | 1 | 92 |
| Rahimova | 2 | 89 |
| Toshmatov | 1 | 58 |
| Toshmatov | 3 | 65 |
| Yusupova | 1 | 77 |
| Yusupova | 3 | 70 |
| G'ulomov | 1 | 64 |
| G'ulomov | 2 | 81 |
| Qodirov | 1 | 85 |
| Ergasheva | 1 | 95 |
| Ergasheva | 2 | 96 |
| Ergasheva | 3 | 91 |
| … | | |

### sl. 23, 33 · Hali bitta ham bahosi yo'q talabalar

```sql
SELECT t.familiya, t.ism
FROM talaba t
LEFT JOIN baho b ON t.talaba_id = b.talaba_id
WHERE b.talaba_id IS NULL;
```

**Natija — 1 qator:**

| familiya | ism |
|---|---|
| Usmonov | Jahongir |

### sl. 25 · Imtihoni hali bo'lmagan fanlar

```sql
SELECT f.nomi
FROM fan f
LEFT JOIN baho b ON f.fan_id = b.fan_id
WHERE b.fan_id IS NULL;
```

**Natija — 1 qator:**

| nomi |
|---|
| Dasturlash asoslari |

### sl. 25 · Hamma fanlar va baholar soni (imtihoni bo'lmagani — 0)

```sql
SELECT f.nomi AS fan, COUNT(b.ball) AS baholar
FROM fan f
LEFT JOIN baho b ON f.fan_id = b.fan_id
GROUP BY f.nomi
ORDER BY baholar DESC;
```

**Natija — 4 qator:**

| fan | baholar |
|---|---|
| Ma'lumotlar bazasi | 10 |
| Oliy matematika | 8 |
| Kompyuter tarmoqlari | 6 |
| Dasturlash asoslari | 0 |

### Har fakultetda nechta guruh (Energetikada — 0)

```sql
SELECT f.nomi AS fakultet, COUNT(g.guruh_id) AS guruhlar
FROM fakultet f
LEFT JOIN guruh g ON f.fakultet_id = g.fakultet_id
GROUP BY f.nomi
ORDER BY guruhlar DESC;
```

**Natija — 3 qator:**

| fakultet | guruhlar |
|---|---|
| Kompyuter injiniringi | 2 |
| Iqtisodiyot | 1 |
| Energetika | 0 |

### sl. 26 · Tuzoq: o'ng jadval sharti WHERE'da — LEFT JOIN oddiy JOIN'ga aylanadi

```sql
SELECT t.familiya, b.ball
FROM talaba t
LEFT JOIN baho b ON t.talaba_id = b.talaba_id
WHERE b.fan_id = 1
ORDER BY t.familiya;
```

**Natija — 10 qator:**

| familiya | ball |
|---|---|
| Ergasheva | 95 |
| G'ulomov | 64 |
| Hamidov | 45 |
| Karimov | 86 |
| Nurmatova | 73 |
| Qodirov | 85 |
| Rahimova | 92 |
| Sobirova | 90 |
| Toshmatov | 58 |
| Yusupova | 77 |

### sl. 26 · To'g'risi: shart ON'da — 13 qator, MB topshirmaganlarda [null]

```sql
SELECT t.familiya, b.ball
FROM talaba t
LEFT JOIN baho b ON t.talaba_id = b.talaba_id
               AND b.fan_id = 1
ORDER BY t.familiya;
```

**Natija — 13 qator:**

| familiya | ball |
|---|---|
| Abdullayev | [null] |
| Ergasheva | 95 |
| G'ulomov | 64 |
| Hamidov | 45 |
| Karimov | 86 |
| Nurmatova | 73 |
| Qodirov | 85 |
| Rahimova | 92 |
| Sobirova | 90 |
| Tolipov | [null] |
| Toshmatov | 58 |
| Usmonov | [null] |
| Yusupova | 77 |

### sl. 27 · INNER: jurnal (LMS) va BBB'ga kirganlar

```sql
SELECT j.familiya AS jurnalda, k.familiya AS bbb_da
FROM (VALUES ('Karimov'), ('Rahimova'), ('Toshmatov')) AS j(familiya)
JOIN (VALUES ('Rahimova'), ('Toshmatov'), ('Mehmon_77')) AS k(familiya)
  ON j.familiya = k.familiya
ORDER BY COALESCE(j.familiya, k.familiya);
```

**Natija — 2 qator:**

| jurnalda | bbb_da |
|---|---|
| Rahimova | Rahimova |
| Toshmatov | Toshmatov |

### sl. 27 · LEFT: jurnal (LMS) va BBB'ga kirganlar

```sql
SELECT j.familiya AS jurnalda, k.familiya AS bbb_da
FROM (VALUES ('Karimov'), ('Rahimova'), ('Toshmatov')) AS j(familiya)
LEFT JOIN (VALUES ('Rahimova'), ('Toshmatov'), ('Mehmon_77')) AS k(familiya)
  ON j.familiya = k.familiya
ORDER BY COALESCE(j.familiya, k.familiya);
```

**Natija — 3 qator:**

| jurnalda | bbb_da |
|---|---|
| Karimov | [null] |
| Rahimova | Rahimova |
| Toshmatov | Toshmatov |

### sl. 27 · RIGHT: jurnal (LMS) va BBB'ga kirganlar

```sql
SELECT j.familiya AS jurnalda, k.familiya AS bbb_da
FROM (VALUES ('Karimov'), ('Rahimova'), ('Toshmatov')) AS j(familiya)
RIGHT JOIN (VALUES ('Rahimova'), ('Toshmatov'), ('Mehmon_77')) AS k(familiya)
  ON j.familiya = k.familiya
ORDER BY COALESCE(j.familiya, k.familiya);
```

**Natija — 3 qator:**

| jurnalda | bbb_da |
|---|---|
| [null] | Mehmon_77 |
| Rahimova | Rahimova |
| Toshmatov | Toshmatov |

### sl. 27 · FULL: jurnal (LMS) va BBB'ga kirganlar

```sql
SELECT j.familiya AS jurnalda, k.familiya AS bbb_da
FROM (VALUES ('Karimov'), ('Rahimova'), ('Toshmatov')) AS j(familiya)
FULL JOIN (VALUES ('Rahimova'), ('Toshmatov'), ('Mehmon_77')) AS k(familiya)
  ON j.familiya = k.familiya
ORDER BY COALESCE(j.familiya, k.familiya);
```

**Natija — 4 qator:**

| jurnalda | bbb_da |
|---|---|
| Karimov | [null] |
| [null] | Mehmon_77 |
| Rahimova | Rahimova |
| Toshmatov | Toshmatov |

---

## 5-blok. Ichki so'rovlar (subquery) (sl. 30–33)

### sl. 30 · XATO · WHERE'da AVG — kechagi xato

```sql
SELECT talaba_id, ball
FROM baho
WHERE fan_id = 1 AND ball > AVG(ball);
```

**Natija — xato (ataylab):** `ERROR: aggregate functions are not allowed in WHERE`

### sl. 30 · Ichki so'rovning o'zi: MB bo'yicha o'rtacha

```sql
SELECT ROUND(AVG(ball), 1) FROM baho WHERE fan_id = 1;
```

**Natija — 1 qator:**

| round |
|---|
| 76.5 |

### sl. 30 · MB'dan o'rtachadan yuqori ball olganlar

```sql
SELECT t.familiya, b.ball
FROM baho b
JOIN talaba t ON b.talaba_id = t.talaba_id
WHERE b.fan_id = 1
  AND b.ball > (SELECT AVG(ball) FROM baho
                WHERE fan_id = 1)
ORDER BY b.ball DESC;
```

**Natija — 6 qator:**

| familiya | ball |
|---|---|
| Ergasheva | 95 |
| Rahimova | 92 |
| Sobirova | 90 |
| Karimov | 86 |
| Qodirov | 85 |
| Yusupova | 77 |

### sl. 32 · Ichki so'rovning o'zi: MB qarzdorlari

```sql
SELECT talaba_id FROM baho WHERE fan_id = 1 AND ball < 60;
```

**Natija — 2 qator:**

| talaba_id |
|---|
| 3 |
| 8 |

### sl. 32 · MB qarzdorlariga qo'ng'iroq: telefonlar

```sql
SELECT familiya, ism, telefon
FROM talaba
WHERE talaba_id IN (
  SELECT talaba_id FROM baho
  WHERE fan_id = 1 AND ball < 60)
ORDER BY familiya;
```

**Natija — 2 qator:**

| familiya | ism | telefon |
|---|---|---|
| Hamidov | Otabek | [null] |
| Toshmatov | Jasur | +998977001122 |

### sl. 33 · KT imtihoniga kirmaganlar: NOT IN

```sql
SELECT familiya, ism
FROM talaba
WHERE talaba_id NOT IN (
  SELECT talaba_id FROM baho
  WHERE fan_id = 2)
ORDER BY familiya;
```

**Natija — 7 qator:**

| familiya | ism |
|---|---|
| Hamidov | Otabek |
| Nurmatova | Malika |
| Qodirov | Bobur |
| Sobirova | Shahzoda |
| Toshmatov | Jasur |
| Usmonov | Jahongir |
| Yusupova | Madina |

### sl. 33 · Kamida bitta 5 bahosi (90+) borlar: EXISTS

```sql
SELECT t.familiya, t.ism
FROM talaba t
WHERE EXISTS (
  SELECT 1 FROM baho b
  WHERE b.talaba_id = t.talaba_id
    AND b.ball >= 90)
ORDER BY t.familiya;
```

**Natija — 4 qator:**

| familiya | ism |
|---|---|
| Ergasheva | Nodira |
| Karimov | Aziz |
| Rahimova | Dilnoza |
| Sobirova | Shahzoda |

### sl. 33 · Bahosi yo'qlar: NOT IN

```sql
SELECT familiya, ism
FROM talaba
WHERE talaba_id NOT IN (
  SELECT talaba_id FROM baho);
```

**Natija — 1 qator:**

| familiya | ism |
|---|---|
| Usmonov | Jahongir |

### sl. 33 · Bahosi yo'qlar: NOT EXISTS

```sql
SELECT t.familiya, t.ism
FROM talaba t
WHERE NOT EXISTS (
  SELECT 1 FROM baho b
  WHERE b.talaba_id = t.talaba_id);
```

**Natija — 1 qator:**

| familiya | ism |
|---|---|
| Usmonov | Jahongir |

---

## 6-blok. VIEW — saqlangan so'rov (sl. 34–35)

### sl. 34 · Jurnal: kim, qaysi guruh, qaysi fan, ball — bitta VIEW

```sql
CREATE VIEW jurnal AS
SELECT t.familiya, t.ism, g.nomi AS guruh,
       f.nomi AS fan, b.ball, b.sana
FROM baho b
JOIN talaba t ON b.talaba_id = t.talaba_id
JOIN guruh g  ON t.guruh_id = g.guruh_id
JOIN fan f    ON b.fan_id = f.fan_id;
```

**Natija:** Messages: CREATE VIEW

### sl. 34 · VIEW'dan — xuddi jadvaldan: IQ-24 jurnali

```sql
SELECT familiya, fan, ball
FROM jurnal
WHERE guruh = 'IQ-24'
ORDER BY familiya, fan;
```

**Natija — 6 qator:**

| familiya | fan | ball |
|---|---|---|
| Hamidov | Ma'lumotlar bazasi | 45 |
| Hamidov | Oliy matematika | 60 |
| Sobirova | Ma'lumotlar bazasi | 90 |
| Sobirova | Oliy matematika | 93 |
| Yusupova | Ma'lumotlar bazasi | 77 |
| Yusupova | Oliy matematika | 70 |

### sl. 34 · Guruhlar reytingi endi uch qator

```sql
SELECT guruh, ROUND(AVG(ball), 1) AS ortacha
FROM jurnal
GROUP BY guruh
ORDER BY ortacha DESC;
```

**Natija — 3 qator:**

| guruh | ortacha |
|---|---|
| KI-25 | 85.7 |
| IQ-24 | 72.5 |
| SI-25 | 66.6 |

### sl. 35 · Hamidov qayta topshirishdan oldin

```sql
SELECT fan, ball FROM jurnal
WHERE familiya = 'Hamidov'
ORDER BY fan;
```

**Natija — 2 qator:**

| fan | ball |
|---|---|
| Ma'lumotlar bazasi | 45 |
| Oliy matematika | 60 |

### sl. 35 · Hamidov MB'dan qayta topshirdi: 45 → 71 (talaba_id = 8)

```sql
UPDATE baho SET ball = 71
WHERE talaba_id = 8 AND fan_id = 1;
```

**Natija:** Messages: UPDATE 1

### sl. 35 · VIEW'ni qayta yaratmadik — o'zi yangilandi

```sql
SELECT fan, ball FROM jurnal
WHERE familiya = 'Hamidov'
ORDER BY fan;
```

**Natija — 2 qator:**

| fan | ball |
|---|---|
| Ma'lumotlar bazasi | 71 |
| Oliy matematika | 60 |

---

## 7-blok. Indeks: 1 000 000 qatorli jadvalda qidiruv (sl. 36–40)

### sl. 36 · Katta jadval: 1 000 000 abituriyent (3–10 soniya)

```sql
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
```

**Natija:** Messages: Query returned successfully in 4 secs … (kompyuterga qarab 3–10 soniya).

### sl. 36 · Nechta qator?

```sql
SELECT COUNT(*) FROM abituriyent;
```

**Natija — 1 qator:**

| count |
|---|
| 1000000 |

### sl. 36 · Pasport bo'yicha qidiruv

```sql
SELECT * FROM abituriyent WHERE pasport = 'AD0777777';
```

**Natija — 1 qator:**

| id | pasport | familiya | viloyat | ball |
|---|---|---|---|---|
| 777777 | AD0777777 | Yusupova | Toshkent | 60.9 |

### sl. 38 · Soddalik uchun: bitta jarayon o'qisin (faqat shu Query Tool oynasi uchun)

```sql
SET max_parallel_workers_per_gather = 0;
```

**Natija:** Messages: SET

### sl. 38 · Indekssiz: baza so'rovni qanday bajardi?

```sql
EXPLAIN ANALYZE
SELECT * FROM abituriyent WHERE pasport = 'AD0777777';
```

**Natija — QUERY PLAN** (vaqtlar sizda boshqacha bo'ladi):

```
Seq Scan on abituriyent  (cost=0.00..21048.00 rows=1 width=36) (actual time=51.579..66.602 rows=1.00 loops=1)
  Filter: ((pasport)::text = 'AD0777777'::text)
  Rows Removed by Filter: 999999
  Buffers: shared hit=8548
Planning Time: 0.142 ms
Execution Time: 66.810 ms
```

### sl. 39 · Indeks yaratamiz

```sql
CREATE INDEX idx_pasport ON abituriyent (pasport);
```

**Natija:** Messages: CREATE INDEX (1–3 soniya)

### sl. 39 · Indeks bilan — xuddi o'sha so'rov

```sql
EXPLAIN ANALYZE
SELECT * FROM abituriyent WHERE pasport = 'AD0777777';
```

**Natija — QUERY PLAN** (vaqtlar sizda boshqacha bo'ladi):

```
Index Scan using idx_pasport on abituriyent  (cost=0.42..8.44 rows=1 width=36) (actual time=0.039..0.042 rows=1.00 loops=1)
  Index Cond: ((pasport)::text = 'AD0777777'::text)
  Index Searches: 1
  Buffers: shared hit=1 read=3
Planning:
  Buffers: shared hit=15 read=1
Planning Time: 0.366 ms
Execution Time: 0.072 ms
```

### sl. 40 · Indeksning narxi: joy

```sql
SELECT pg_size_pretty(pg_relation_size('abituriyent')) AS jadval,
       pg_size_pretty(pg_relation_size('idx_pasport'))  AS indeks;
```

**Natija — 1 qator:**

| jadval | indeks |
|---|---|
| 67 MB | 30 MB |

### sl. 40 · PRIMARY KEY va UNIQUE o'zi indeks yaratadi

```sql
SELECT indexname FROM pg_indexes
WHERE tablename = 'talaba';
```

**Natija — 2 qator:**

| indexname |
|---|
| talaba_pkey |
| talaba_telefon_key |

---

## Darsdan keyin

```sql
DROP TABLE abituriyent;
UPDATE baho SET ball = 45 WHERE talaba_id = 8 AND fan_id = 1;  -- Hamidov: 71 → 45, asliga
```

B reja (Universitet bazasi chalkashib ketsa):

```sql
DROP VIEW IF EXISTS jurnal;
DROP TABLE IF EXISTS baho, talaba, fan, guruh, fakultet;
```

Keyin 1-blok va 2-blokni qaytadan bajaring.
