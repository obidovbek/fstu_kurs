# MB 3-amaliy, 2-versiya — pgAdmin'da ketma-ket bajarish

Slaydlar tartibida. Har so'rovni pgAdmin Query Tool'ga qo'ying (yoki belgilang) → **F5**. Ostida — chiqishi kerak bo'lgan natija (PostgreSQL 19 da tekshirilgan). "Xato (ataylab)" deganlari xato berishi kerak.

**Tayyorlov:** pgAdmin → Databases → o'ng tugma → Create → Database → `karimov_univer2` → Save → shu bazani tanlab → Tools → Query Tool.

---

## 0. Baza — alohida. 2-amaliydagi karimov_univer ga tegmaymiz

(u yerda o'tgan darsda o'chirilgan-o'zgartirilgan ma'lumot qolgan).  
pgAdmin: Databases → o'ng tugma → Create → Database → karimov_univer2 → Save.  
karimov_univer2 ni tanlab → Tools → Query Tool.  

---

## 1-blok. Jadvallar va ma'lumot — chatga tashlanadi (sl. 2)

Hammasini birga nusxalab, Query Tool'ga qo'ying → **F5** (belgilamasdan — butun oyna bajariladi).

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

**Natija:** pastda Messages'da `INSERT 0 24`. Ikkinchi marta bajarilsa — `relation "fakultet" already exists` (jadvallar bor, hech narsa qilmang).

### sl. 2 · Tekshirish: har jadvalda nechta qator

```sql
SELECT (SELECT COUNT(*) FROM fakultet) AS fakultet, (SELECT COUNT(*) FROM guruh) AS guruh,
       (SELECT COUNT(*) FROM talaba) AS talaba, (SELECT COUNT(*) FROM fan) AS fan,
       (SELECT COUNT(*) FROM baho) AS baho;
```

**Natija — 1 qator:**

| fakultet | guruh | talaba | fan | baho |
|---|---|---|---|---|
| 3 | 3 | 12 | 3 | 24 |

---

## 2-blok. SELECT, AS, DISTINCT (sl. 7–9)

### sl. 7 · Dekanatga ro'yxat: familiya, ism, telefon

```sql
SELECT familiya, ism, telefon
FROM talaba;
```

**Natija — 12 qator:**

| familiya | ism | telefon |
|---|---|---|
| Karimov | Aziz | +998901112233 |
| Rahimova | Dilnoza | +998935554466 |
| Toshmatov | Jasur | +998977001122 |
| Yusupova | Madina | [null] |
| G'ulomov | Sardor | +998998887766 |
| Qodirov | Bobur | +998915550011 |
| Ergasheva | Nodira | +998901234567 |
| Hamidov | Otabek | [null] |
| Nurmatova | Malika | +998940001122 |
| Abdullayev | Javohir | +998996543210 |
| Sobirova | Shahzoda | +998977778899 |
| Tolipov | Sardor | +998903334455 |

### sl. 7 · Hamma ustun

```sql
SELECT * FROM talaba;
```

**Natija — 12 qator:**

| talaba_id | familiya | ism | tugilgan_sana | telefon | guruh_id |
|---|---|---|---|---|---|
| 1 | Karimov | Aziz | 2006-03-15 | +998901112233 | 1 |
| 2 | Rahimova | Dilnoza | 2005-11-02 | +998935554466 | 1 |
| 3 | Toshmatov | Jasur | 2006-07-21 | +998977001122 | 2 |
| 4 | Yusupova | Madina | 2004-01-30 | [null] | 3 |
| 5 | G'ulomov | Sardor | 2006-09-09 | +998998887766 | 2 |
| 6 | Qodirov | Bobur | 2005-06-12 | +998915550011 | 1 |
| 7 | Ergasheva | Nodira | 2006-12-14 | +998901234567 | 1 |
| 8 | Hamidov | Otabek | 2005-05-05 | [null] | 3 |
| 9 | Nurmatova | Malika | 2006-02-28 | +998940001122 | 2 |
| 10 | Abdullayev | Javohir | 2007-01-10 | +998996543210 | 1 |
| 11 | Sobirova | Shahzoda | 2004-08-19 | +998977778899 | 3 |
| 12 | Tolipov | Sardor | 2007-04-03 | +998903334455 | 2 |

### sl. 8 · Har fan necha soat (1 kredit = 30 soat)

```sql
SELECT nomi, kredit,
       kredit * 30 AS soat
FROM fan;
```

**Natija — 3 qator:**

| nomi | kredit | soat |
|---|---|---|
| Ma'lumotlar bazasi | 6 | 180 |
| Kompyuter tarmoqlari | 5 | 150 |
| Oliy matematika | 6 | 180 |

### sl. 8 · AS'siz — ustun nomi ?column?

```sql
SELECT nomi, kredit * 30 FROM fan;
```

**Natija — 3 qator:**

| nomi | ?column? |
|---|---|
| Ma'lumotlar bazasi | 180 |
| Kompyuter tarmoqlari | 150 |
| Oliy matematika | 180 |

### sl. 9 · Imtihonlar qaysi kunlarda bo'lgan

```sql
SELECT DISTINCT sana
FROM baho
ORDER BY sana;
```

**Natija — 3 qator:**

| sana |
|---|
| 2026-12-10 |
| 2026-12-11 |
| 2026-12-12 |

---

## 3-blok. WHERE: qaysi qatorlar? (sl. 11–14)

### sl. 11 · KI-25 guruhi ro'yxati

```sql
SELECT familiya, ism
FROM talaba
WHERE guruh_id = 1;
```

**Natija — 5 qator:**

| familiya | ism |
|---|---|
| Karimov | Aziz |
| Rahimova | Dilnoza |
| Qodirov | Bobur |
| Ergasheva | Nodira |
| Abdullayev | Javohir |

### sl. 13 · Qarzdorlar: 60 dan past ball

```sql
SELECT talaba_id, fan_id, ball
FROM baho
WHERE ball < 60;
```

**Natija — 4 qator:**

| talaba_id | fan_id | ball |
|---|---|---|
| 3 | 1 | 58 |
| 8 | 1 | 45 |
| 10 | 2 | 55 |
| 12 | 3 | 52 |

### sl. 13 · <= 60 bo'lsa — Hamidov (60) ham qo'shilib qoladi

```sql
SELECT talaba_id, fan_id, ball FROM baho WHERE ball <= 60;
```

**Natija — 5 qator:**

| talaba_id | fan_id | ball |
|---|---|---|
| 3 | 1 | 58 |
| 8 | 1 | 45 |
| 10 | 2 | 55 |
| 8 | 3 | 60 |
| 12 | 3 | 52 |

### sl. 14 · Matn: familiyasi G'ulomov (apostrof — ikki marta)

```sql
SELECT familiya, ism, guruh_id
FROM talaba
WHERE familiya = 'G''ulomov';
```

**Natija — 1 qator:**

| familiya | ism | guruh_id |
|---|---|---|
| G'ulomov | Sardor | 2 |

### sl. 14 · XATO · apostrof matnni yopib qo'ydi

```sql
SELECT * FROM talaba WHERE familiya = 'G'ulomov';
```

**Natija — xato (ataylab):** `ERROR: syntax error at or near "ulomov"`

### sl. 14 · XATO · qo'sh qo'shtirnoq — ustun nomi deb o'qiladi

```sql
SELECT * FROM talaba WHERE familiya = "Karimov";
```

**Natija — xato (ataylab):** `ERROR: column "Karimov" does not exist`

### sl. 14 · Sana: 2007-yilda va undan keyin tug'ilganlar

```sql
SELECT familiya, ism, tugilgan_sana
FROM talaba
WHERE tugilgan_sana >= '2007-01-01';
```

**Natija — 2 qator:**

| familiya | ism | tugilgan_sana |
|---|---|---|
| Abdullayev | Javohir | 2007-01-10 |
| Tolipov | Sardor | 2007-04-03 |

---

## 4-blok. AND, OR, NOT (sl. 16–18)

### sl. 16 · MB fanidan 5 baho (90 va undan yuqori)

```sql
SELECT talaba_id, ball
FROM baho
WHERE fan_id = 1 AND ball >= 90;
```

**Natija — 3 qator:**

| talaba_id | ball |
|---|---|
| 2 | 92 |
| 7 | 95 |
| 11 | 90 |

### sl. 16 · > 90 bo'lsa — Sobirova (aniq 90) tushib qoladi

```sql
SELECT talaba_id, ball FROM baho WHERE fan_id = 1 AND ball > 90;
```

**Natija — 2 qator:**

| talaba_id | ball |
|---|---|
| 2 | 92 |
| 7 | 95 |

### sl. 18 · KI-25 va IQ-24 talabalari: o'zbekchada "va", SQL'da OR

```sql
SELECT familiya, ism, guruh_id
FROM talaba
WHERE guruh_id = 1 OR guruh_id = 3;
```

**Natija — 8 qator:**

| familiya | ism | guruh_id |
|---|---|---|
| Karimov | Aziz | 1 |
| Rahimova | Dilnoza | 1 |
| Yusupova | Madina | 3 |
| Qodirov | Bobur | 1 |
| Ergasheva | Nodira | 1 |
| Hamidov | Otabek | 3 |
| Abdullayev | Javohir | 1 |
| Sobirova | Shahzoda | 3 |

### sl. 18 · AND bilan — 0 qator: bitta talaba ikki guruhda o'qimaydi

```sql
SELECT familiya, ism, guruh_id
FROM talaba
WHERE guruh_id = 1 AND guruh_id = 3;
```

**Natija:** 0 qator (xato yo'q).

### sl. 18 · IN — qisqasi

```sql
SELECT familiya, ism, guruh_id
FROM talaba
WHERE guruh_id IN (1, 3);
```

**Natija — 8 qator:**

| familiya | ism | guruh_id |
|---|---|---|
| Karimov | Aziz | 1 |
| Rahimova | Dilnoza | 1 |
| Yusupova | Madina | 3 |
| Qodirov | Bobur | 1 |
| Ergasheva | Nodira | 1 |
| Hamidov | Otabek | 3 |
| Abdullayev | Javohir | 1 |
| Sobirova | Shahzoda | 3 |

### sl. 18 · <> — "SI-25 dan boshqa hammasi"

```sql
SELECT familiya, ism, guruh_id
FROM talaba
WHERE guruh_id <> 2;
```

**Natija — 8 qator:**

| familiya | ism | guruh_id |
|---|---|---|
| Karimov | Aziz | 1 |
| Rahimova | Dilnoza | 1 |
| Yusupova | Madina | 3 |
| Qodirov | Bobur | 1 |
| Ergasheva | Nodira | 1 |
| Hamidov | Otabek | 3 |
| Abdullayev | Javohir | 1 |
| Sobirova | Shahzoda | 3 |

### sl. 18 · NOT — xuddi shu

```sql
SELECT familiya, ism, guruh_id FROM talaba WHERE NOT guruh_id = 2;
```

**Natija — 8 qator:**

| familiya | ism | guruh_id |
|---|---|---|
| Karimov | Aziz | 1 |
| Rahimova | Dilnoza | 1 |
| Yusupova | Madina | 3 |
| Qodirov | Bobur | 1 |
| Ergasheva | Nodira | 1 |
| Hamidov | Otabek | 3 |
| Abdullayev | Javohir | 1 |
| Sobirova | Shahzoda | 3 |

---

## 5-blok. Qavs: AND OR'dan oldin bajariladi. So'rovnoma 1 dan KEYIN (sl. 20–21)

### sl. 20 · A) qavssiz: AND birinchi bajariladi → MB'ning HAMMA bahosi chiqadi

```sql
SELECT talaba_id, fan_id, ball
FROM baho
WHERE fan_id = 1 OR fan_id = 2 AND ball < 60;
```

**Natija — 11 qator:**

| talaba_id | fan_id | ball |
|---|---|---|
| 1 | 1 | 86 |
| 2 | 1 | 92 |
| 3 | 1 | 58 |
| 4 | 1 | 77 |
| 5 | 1 | 64 |
| 6 | 1 | 85 |
| 7 | 1 | 95 |
| 8 | 1 | 45 |
| 9 | 1 | 73 |
| 11 | 1 | 90 |
| 10 | 2 | 55 |

### sl. 20 · B) 0 qator: bitta baho ham MB, ham KT bo'lolmaydi

```sql
SELECT talaba_id, fan_id, ball
FROM baho
WHERE fan_id = 1 AND fan_id = 2 AND ball < 60;
```

**Natija:** 0 qator (xato yo'q).

### sl. 20 · C) to'g'risi — qavs bilan

```sql
SELECT talaba_id, fan_id, ball
FROM baho
WHERE (fan_id = 1 OR fan_id = 2) AND ball < 60;
```

**Natija — 3 qator:**

| talaba_id | fan_id | ball |
|---|---|---|
| 3 | 1 | 58 |
| 8 | 1 | 45 |
| 10 | 2 | 55 |

### sl. 20 · Yoki IN bilan — qavs kerak emas

```sql
SELECT talaba_id, fan_id, ball
FROM baho
WHERE fan_id IN (1, 2) AND ball < 60;
```

**Natija — 3 qator:**

| talaba_id | fan_id | ball |
|---|---|---|
| 3 | 1 | 58 |
| 8 | 1 | 45 |
| 10 | 2 | 55 |

### sl. 21 · Yana bir misol, qavssiz: KI-25 ning hammasi chiqadi

```sql
SELECT familiya, guruh_id, tugilgan_sana
FROM talaba
WHERE guruh_id = 1 OR guruh_id = 2
  AND tugilgan_sana >= '2007-01-01';
```

**Natija — 6 qator:**

| familiya | guruh_id | tugilgan_sana |
|---|---|---|
| Karimov | 1 | 2006-03-15 |
| Rahimova | 1 | 2005-11-02 |
| Qodirov | 1 | 2005-06-12 |
| Ergasheva | 1 | 2006-12-14 |
| Abdullayev | 1 | 2007-01-10 |
| Tolipov | 2 | 2007-04-03 |

### sl. 21 · Qavs bilan: 1-kursdan (KI-25, SI-25) 2007-yilda tug'ilganlar

```sql
SELECT familiya, guruh_id, tugilgan_sana
FROM talaba
WHERE (guruh_id = 1 OR guruh_id = 2)
  AND tugilgan_sana >= '2007-01-01';
```

**Natija — 2 qator:**

| familiya | guruh_id | tugilgan_sana |
|---|---|---|
| Abdullayev | 1 | 2007-01-10 |
| Tolipov | 2 | 2007-04-03 |

---

## 6-blok. BETWEEN va LIKE (sl. 23–26)

### sl. 23 · 4 baho: 70 dan 89 gacha (chegaralar ham kiradi)

```sql
SELECT talaba_id, fan_id, ball
FROM baho
WHERE ball BETWEEN 70 AND 89;
```

**Natija — 9 qator:**

| talaba_id | fan_id | ball |
|---|---|---|
| 1 | 1 | 86 |
| 4 | 1 | 77 |
| 6 | 1 | 85 |
| 9 | 1 | 73 |
| 1 | 2 | 74 |
| 2 | 2 | 89 |
| 5 | 2 | 81 |
| 12 | 2 | 78 |
| 4 | 3 | 70 |

### sl. 23 · 2006-yilda tug'ilganlar

```sql
SELECT familiya, ism, tugilgan_sana
FROM talaba
WHERE tugilgan_sana BETWEEN '2006-01-01' AND '2006-12-31';
```

**Natija — 5 qator:**

| familiya | ism | tugilgan_sana |
|---|---|---|
| Karimov | Aziz | 2006-03-15 |
| Toshmatov | Jasur | 2006-07-21 |
| G'ulomov | Sardor | 2006-09-09 |
| Ergasheva | Nodira | 2006-12-14 |
| Nurmatova | Malika | 2006-02-28 |

### sl. 25 · Familiyasi To bilan boshlanadi

```sql
SELECT familiya, ism FROM talaba WHERE familiya LIKE 'To%';
```

**Natija — 2 qator:**

| familiya | ism |
|---|---|
| Toshmatov | Jasur |
| Tolipov | Sardor |

### sl. 25 · Ismi Sardor

```sql
SELECT familiya, ism FROM talaba WHERE ism = 'Sardor';
```

**Natija — 2 qator:**

| familiya | ism |
|---|---|
| G'ulomov | Sardor |
| Tolipov | Sardor |

### sl. 25 · Qidiruv: "Familiyasi To... edi, ismi Sardor"

```sql
SELECT talaba_id, familiya,
       ism, guruh_id
FROM talaba
WHERE familiya LIKE 'To%'
  AND ism = 'Sardor';
```

**Natija — 1 qator:**

| talaba_id | familiya | ism | guruh_id |
|---|---|---|---|
| 12 | Tolipov | Sardor | 2 |

### sl. 26 · -ova bilan tugaydi (Ergasheva chiqmaydi — u -eva)

```sql
SELECT familiya FROM talaba WHERE familiya LIKE '%ova';
```

**Natija — 4 qator:**

| familiya |
|---|
| Rahimova |
| Yusupova |
| Nurmatova |
| Sobirova |

### sl. 26 · Ichida "mat" bor

```sql
SELECT familiya FROM talaba WHERE familiya LIKE '%mat%';
```

**Natija — 2 qator:**

| familiya |
|---|
| Toshmatov |
| Nurmatova |

### sl. 26 · Ikkinchi harfi o (_ — aynan bitta belgi)

```sql
SELECT familiya FROM talaba WHERE familiya LIKE '_o%';
```

**Natija — 4 qator:**

| familiya |
|---|
| Toshmatov |
| Qodirov |
| Sobirova |
| Tolipov |

### sl. 26 · Telefoni +99890 bilan boshlanadi

```sql
SELECT familiya, telefon FROM talaba WHERE telefon LIKE '+99890%';
```

**Natija — 3 qator:**

| familiya | telefon |
|---|---|
| Karimov | +998901112233 |
| Ergasheva | +998901234567 |
| Tolipov | +998903334455 |

### sl. 26 · Kichik harf bilan — 0 qator: PostgreSQL'da LIKE harfni farqlaydi

```sql
SELECT familiya FROM talaba WHERE familiya LIKE 'to%';
```

**Natija:** 0 qator (xato yo'q).

### sl. 26 · ILIKE farqlamaydi

```sql
SELECT familiya FROM talaba WHERE familiya ILIKE 'to%';
```

**Natija — 2 qator:**

| familiya |
|---|
| Toshmatov |
| Tolipov |

---

## 7-blok. NULL — "noma'lum" (sl. 29–30)

### sl. 29 · Telefoni yozilmagan talabalar

```sql
SELECT familiya, ism, guruh_id
FROM talaba
WHERE telefon IS NULL;
```

**Natija — 2 qator:**

| familiya | ism | guruh_id |
|---|---|---|
| Yusupova | Madina | 3 |
| Hamidov | Otabek | 3 |

### sl. 29 · So'rovnomadan KEYIN: = NULL hech qachon ishlamaydi (xato ham bermaydi)

```sql
SELECT * FROM talaba WHERE telefon = NULL;
```

**Natija:** 0 qator (xato yo'q).

### sl. 29 · Telefoni borlar

```sql
SELECT COUNT(*) FROM talaba WHERE telefon IS NOT NULL;
```

**Natija — 1 qator:**

| count |
|---|
| 10 |

### sl. 30 · NULL tuzog'i: dekani Nazarov B. bo'lmagan fakultetlar. Kutamiz 2 ta — chiqadi 1 ta

```sql
SELECT nomi, dekan
FROM fakultet
WHERE dekan <> 'Nazarov B.';
```

**Natija — 1 qator:**

| nomi | dekan |
|---|---|
| Energetika | Saidova M. |

### sl. 30 · To'g'risi

```sql
SELECT nomi, dekan
FROM fakultet
WHERE dekan <> 'Nazarov B.'
   OR dekan IS NULL;
```

**Natija — 2 qator:**

| nomi | dekan |
|---|---|
| Iqtisodiyot | [null] |
| Energetika | Saidova M. |

---

## 8-blok. ORDER BY va LIMIT (sl. 32–35)

### sl. 32 · KI-25 jurnali: alifbo tartibida

```sql
SELECT familiya, ism
FROM talaba
WHERE guruh_id = 1
ORDER BY familiya;
```

**Natija — 5 qator:**

| familiya | ism |
|---|---|
| Abdullayev | Javohir |
| Ergasheva | Nodira |
| Karimov | Aziz |
| Qodirov | Bobur |
| Rahimova | Dilnoza |

### sl. 32 · Avval guruh, guruh ichida alifbo

```sql
SELECT guruh_id, familiya, ism FROM talaba ORDER BY guruh_id, familiya;
```

**Natija — 12 qator:**

| guruh_id | familiya | ism |
|---|---|---|
| 1 | Abdullayev | Javohir |
| 1 | Ergasheva | Nodira |
| 1 | Karimov | Aziz |
| 1 | Qodirov | Bobur |
| 1 | Rahimova | Dilnoza |
| 2 | G'ulomov | Sardor |
| 2 | Nurmatova | Malika |
| 2 | Tolipov | Sardor |
| 2 | Toshmatov | Jasur |
| 3 | Hamidov | Otabek |
| 3 | Sobirova | Shahzoda |
| 3 | Yusupova | Madina |

### sl. 34 · MB olimpiadasiga eng kuchli 3 talaba

```sql
SELECT talaba_id, ball
FROM baho
WHERE fan_id = 1
ORDER BY ball DESC
LIMIT 3;
```

**Natija — 3 qator:**

| talaba_id | ball |
|---|---|
| 7 | 95 |
| 2 | 92 |
| 11 | 90 |

### sl. 35 · Eng yosh talaba: sana qancha katta bo'lsa, talaba shuncha yosh → DESC

```sql
SELECT familiya, ism, tugilgan_sana
FROM talaba
ORDER BY tugilgan_sana DESC
LIMIT 1;
```

**Natija — 1 qator:**

| familiya | ism | tugilgan_sana |
|---|---|---|
| Tolipov | Sardor | 2007-04-03 |

### sl. 35 · Eng katta talaba

```sql
SELECT familiya, ism, tugilgan_sana FROM talaba ORDER BY tugilgan_sana LIMIT 1;
```

**Natija — 1 qator:**

| familiya | ism | tugilgan_sana |
|---|---|---|
| Yusupova | Madina | 2004-01-30 |

---

## 9-blok. Agregat funksiyalar: ko'p qator → 1 qator (sl. 37–38)

### sl. 37 · MB bo'yicha hisobot: 10 qator → 1 qator

```sql
SELECT COUNT(*)            AS baholar,
       ROUND(AVG(ball), 1) AS ortacha,
       MIN(ball)           AS eng_past,
       MAX(ball)           AS eng_yuqori
FROM baho
WHERE fan_id = 1;
```

**Natija — 1 qator:**

| baholar | ortacha | eng_past | eng_yuqori |
|---|---|---|---|
| 10 | 76.5 | 45 | 95 |

### sl. 37 · ROUND'siz AVG

```sql
SELECT AVG(ball) FROM baho WHERE fan_id = 1;
```

**Natija — 1 qator:**

| avg |
|---|
| 76.5000000000000000 |

### sl. 38 · COUNT nimani sanaydi: hamma qator, NULL bo'lmagani, har xillari

```sql
SELECT COUNT(*) AS talabalar,
  COUNT(telefon) AS telefoni_bor,
  COUNT(DISTINCT guruh_id)
    AS guruhlar
FROM talaba;
```

**Natija — 1 qator:**

| talabalar | telefoni_bor | guruhlar |
|---|---|---|
| 12 | 10 | 3 |

### sl. 38 · Uchala fanning jami krediti

```sql
SELECT SUM(kredit) AS jami_kredit FROM fan;
```

**Natija — 1 qator:**

| jami_kredit |
|---|
| 17 |

---

## 10-blok. GROUP BY: uyumlarga ajratib hisoblash (sl. 40–45)

### sl. 40 · Har guruhda nechta talaba

```sql
SELECT guruh_id, COUNT(*) AS talabalar
FROM talaba
GROUP BY guruh_id
ORDER BY guruh_id;
```

**Natija — 3 qator:**

| guruh_id | talabalar |
|---|---|
| 1 | 5 |
| 2 | 4 |
| 3 | 3 |

### sl. 42 · Qaysi fan eng qiyin: har fan bo'yicha o'rtacha ball

```sql
SELECT fan_id,
       COUNT(*)            AS baholar,
       ROUND(AVG(ball), 1) AS ortacha,
       MIN(ball)           AS eng_past,
       MAX(ball)           AS eng_yuqori
FROM baho
GROUP BY fan_id
ORDER BY ortacha;
```

**Natija — 3 qator:**

| fan_id | baholar | ortacha | eng_past | eng_yuqori |
|---|---|---|---|---|
| 3 | 8 | 73.4 | 52 | 94 |
| 1 | 10 | 76.5 | 45 | 95 |
| 2 | 6 | 78.8 | 55 | 96 |

### sl. 44 · Talabalar reytingi: har kimning o'rtacha bali

```sql
SELECT talaba_id,
       COUNT(*)            AS baholar,
       ROUND(AVG(ball), 1) AS ortacha
FROM baho
GROUP BY talaba_id
ORDER BY ortacha DESC;
```

**Natija — 12 qator:**

| talaba_id | baholar | ortacha |
|---|---|---|
| 7 | 3 | 94.0 |
| 11 | 2 | 91.5 |
| 2 | 2 | 90.5 |
| 6 | 1 | 85.0 |
| 1 | 3 | 84.7 |
| 4 | 2 | 73.5 |
| 5 | 2 | 72.5 |
| 9 | 2 | 67.5 |
| 12 | 2 | 65.0 |
| 3 | 2 | 61.5 |
| 10 | 1 | 55.0 |
| 8 | 2 | 52.5 |

### sl. 45 · XATO · familiya GROUP BY'da ham, agregat ichida ham emas

```sql
SELECT guruh_id, familiya, COUNT(*)
FROM talaba
GROUP BY guruh_id;
```

**Natija — xato (ataylab):** `ERROR: column "talaba.familiya" must appear in the GROUP BY clause or be used in an aggregate function`

---

## 11-blok. HAVING: guruhlardan tanlash (sl. 48–50)

### sl. 48 · A'lochilar: o'rtacha bali 90 va undan yuqori

```sql
SELECT talaba_id,
       ROUND(AVG(ball), 1) AS ortacha
FROM baho
GROUP BY talaba_id
HAVING AVG(ball) >= 90
ORDER BY ortacha DESC;
```

**Natija — 3 qator:**

| talaba_id | ortacha |
|---|---|
| 7 | 94.0 |
| 11 | 91.5 |
| 2 | 90.5 |

### sl. 49 · Taqqoslash: WHERE — kamida bitta 90+ bahosi borlar (Karimov ham — Oliy matematikadan 94)

```sql
SELECT DISTINCT talaba_id
FROM baho
WHERE ball >= 90
ORDER BY talaba_id;
```

**Natija — 4 qator:**

| talaba_id |
|---|
| 1 |
| 2 |
| 7 |
| 11 |

### sl. 49 · XATO · agregat WHERE'da ishlamaydi: WHERE guruhlashdan OLDIN bajariladi

```sql
SELECT talaba_id, AVG(ball)
FROM baho
WHERE AVG(ball) >= 90
GROUP BY talaba_id;
```

**Natija — xato (ataylab):** `ERROR: aggregate functions are not allowed in WHERE`

### sl. 50 · Uchala imtihonni topshirganlar

```sql
SELECT talaba_id, COUNT(*) AS baholar
FROM baho
GROUP BY talaba_id
HAVING COUNT(*) = 3
ORDER BY talaba_id;
```

**Natija — 2 qator:**

| talaba_id | baholar |
|---|---|
| 1 | 3 |
| 7 | 3 |

### sl. 50 · 4 va undan ko'p talabasi bor guruhlar

```sql
SELECT guruh_id, COUNT(*) AS talabalar
FROM talaba
GROUP BY guruh_id
HAVING COUNT(*) >= 4
ORDER BY guruh_id;
```

**Natija — 2 qator:**

| guruh_id | talabalar |
|---|---|
| 1 | 5 |
| 2 | 4 |

---

## 12-blok. Hammasi bitta so'rovda. Bajarilish tartibi: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY (sl. 52)

### sl. 52 · IT Park amaliyotiga: MB va KT bo'yicha o'rtachasi 85+ talabalar, kuchlisidan

```sql
SELECT talaba_id,
       ROUND(AVG(ball), 1) AS ortacha
FROM baho
WHERE fan_id IN (1, 2)
GROUP BY talaba_id
HAVING AVG(ball) >= 85
ORDER BY ortacha DESC;
```

**Natija — 4 qator:**

| talaba_id | ortacha |
|---|---|
| 7 | 95.5 |
| 2 | 90.5 |
| 11 | 90.0 |
| 6 | 85.0 |

### sl. 52 · Oraliq qadam: WHERE'dan keyin nechta qator qoladi

```sql
SELECT COUNT(*) AS qatorlar, COUNT(DISTINCT talaba_id) AS talabalar
FROM baho
WHERE fan_id IN (1, 2);
```

**Natija — 1 qator:**

| qatorlar | talabalar |
|---|---|
| 16 | 12 |

### sl. 52 · XATO · HAVING'da SELECT'dagi nom (ortacha) hali yo'q

```sql
SELECT talaba_id, ROUND(AVG(ball), 1) AS ortacha
FROM baho
GROUP BY talaba_id
HAVING ortacha >= 85;
```

**Natija — xato (ataylab):** `ERROR: column "ortacha" does not exist`

---

## B reja: biror narsa chalkashib ketsa — o'chirib, 1-blokdan qaytadan

```sql
DROP TABLE IF EXISTS baho, talaba, fan, guruh, fakultet;
```

Keyin 1-blokni qaytadan bajaring.
