# 4-amaliy mashg'ulot topshirig'i

**Mavzu:** JOIN (INNER, LEFT), ichki so'rovlar, VIEW va indeks
**Muddat:** juma, 18-dekabr 2026, 23:59
**Baho:** 100 ball

## Variant

Predmet sohangiz — 1–3-amaliydagi mavzu: jurnaldagi tartib raqamingiz bo'yicha. Raqamingiz 30 dan katta bo'lsa, 30 ni ayiring (31 → 1, 35 → 5). So'rovlar 2-amaliy topshirig'ida o'z mavzuingiz bo'yicha yaratgan jadvallaringizga yoziladi.

| № | Mavzu | № | Mavzu | № | Mavzu |
|---|---|---|---|---|---|
| 1 | Sug'urta kompaniyasi | 11 | Dars yuklamalarini taqsimlash | 21 | Mablag'larni investitsiyalash |
| 2 | Mehmonxona | 12 | Qo'shimcha majburiyatlarni taqsimlash | 22 | Teatr aktyorlarining bandligi |
| 3 | Lombard | 13 | Mashinalarga texnik xizmat | 23 | Pullik klinika |
| 4 | Tayyor mahsulotlarni sotish | 14 | Sayohat agentligi | 24 | Korxonalar moliyaviy hisobotlari |
| 5 | Buyurtmani boshqarish | 15 | Yuk tashish | 25 | Telekompaniya reklama xarajatlari |
| 6 | Bandlik byurosi | 16 | Telefon suhbatlarini hisobga olish | 26 | Onlayn do'kon |
| 7 | Notarial idoralar | 17 | Ofis xarajatlarini hisobga olish | 27 | Zargarlik ustaxonasi |
| 8 | Zaxira buyumlar sotadigan kompaniya | 18 | Kutubxona | 28 | Sartarosh |
| 9 | Malaka oshirish kurslari | 19 | Avtomobillarni ijaraga olish | 29 | Kimyoviy tozalash (ximchistka) |
| 10 | Talabalar uchun fakultetlarni aniqlash | 20 | Bank kreditlari | 30 | Savdo maydonini ijaraga berish |

## Nima qilish kerak

1. `familiya_db` bazangizni oching (pgAdmin → baza → Query Tool). Darsdagi Universitet bazasi (`familiya_univer2`) bu topshiriqqa **kirmaydi**.
2. Bazangizda **kamida 3 ta jadval FOREIGN KEY bilan bog'langan** bo'lsin (masalan, Kutubxona: `kitobxon` ← `berish` → `kitob`). Ikkitasi bo'lsa — uchinchisini qo'shing va 5–10 qator kiriting. LEFT JOIN ko'rinishi uchun bitta "juftsiz" qator bo'lsin: hali hech narsa olmagan mijoz, hali sotilmagan mahsulot.
3. Darsdagidek ishlang: avval savolni oddiy o'zbek tilida yozing ("Qaysi mijozlar hali buyurtma bermagan?"), jadvalga qarab natijani tasavvur qiling, keyin so'rovni yozing. 8 ta so'rov — har biri jadvaldagi talabni bajarsin:

| № | So'rovda albatta bo'lsin | Savolga misol ("Kutubxona" mavzusi uchun) |
|---|---|---|
| 1 | `JOIN … ON` — ikki jadval, natijada id emas, nom | Berilgan kitoblar ro'yxati — kitob nomi bilan |
| 2 | `JOIN` + `WHERE` (sharti ikkinchi jadvaldan) | Toshkent filiali kitobxonlari olgan kitoblar |
| 3 | Uch jadvalli `JOIN` (ikkita `JOIN`) | Kim, qaysi kitobni, qachon olgan |
| 4 | `JOIN` + `GROUP BY` | Har kitobxon nechta kitob olgan — familiyasi bilan |
| 5 | `LEFT JOIN` + `IS NULL` yoki `LEFT JOIN` + `COUNT` (0 lar ham chiqsin) | Hech qachon kitob olmagan kitobxonlar |
| 6 | Ichki so'rov o'rtacha (yoki MAX/MIN) bilan: `> (SELECT AVG …)` | Sahifasi o'rtachadan ko'p kitoblar |
| 7 | Ichki so'rov `IN`, `NOT IN` yoki `EXISTS` bilan | Kamida bitta kitobni kechiktirib qaytargan kitobxonlar |
| 8 | `CREATE VIEW` va undan `SELECT … WHERE` | `jurnal` VIEW'i (kitob, kitobxon, sana), undan noyabr oyidagilar |

4. **Indeks tajribasi (9).** O'z mavzuingizga yaqin katta jadval yarating — kamida **100 000 qator**. Qo'lda kiritilmaydi: `generate_series` bilan. Shablon (nomlarni mavzuingizga moslang):

```sql
CREATE TABLE mijoz_katta (
    id        SERIAL PRIMARY KEY,
    telefon   VARCHAR(13) NOT NULL,
    familiya  VARCHAR(40) NOT NULL,
    shahar    VARCHAR(30) NOT NULL
);
INSERT INTO mijoz_katta (telefon, familiya, shahar)
SELECT '+99890' || LPAD(n::text, 7, '0'),
       (ARRAY['Karimov', 'Aliyeva', 'Rasulov'])[n % 3 + 1],
       (ARRAY['Toshkent', 'Samarqand', 'Buxoro', 'Farg''ona'])[n % 4 + 1]
FROM generate_series(1, 200000) AS n;
ANALYZE mijoz_katta;
```

Keyin uch qadam:

```sql
SET max_parallel_workers_per_gather = 0;

EXPLAIN ANALYZE
SELECT * FROM mijoz_katta WHERE telefon = '+998900123456';   -- indekssiz: Seq Scan

CREATE INDEX idx_telefon ON mijoz_katta (telefon);

EXPLAIN ANALYZE
SELECT * FROM mijoz_katta WHERE telefon = '+998900123456';   -- indeks bilan: Index Scan
```

Ikkala **Execution Time** ni izohga yozing va necha marta tezlashganini hisoblang. (Tekshirilgan: shablon 200 000 qator yaratadi, `+998900123456` — 123456-qator; indekssiz `Rows Removed by Filter: 199999`.)

5. Har so'rovning **ustiga** savolni, **ostiga** natijani qisqa yozing:

```sql
-- 5. Savol: qaysi talabalarning hali bitta ham bahosi yo'q?
SELECT t.familiya, t.ism
FROM talaba t
LEFT JOIN baho b ON t.talaba_id = b.talaba_id
WHERE b.talaba_id IS NULL;
-- Natija: 1 qator — Usmonov Jahongir
```

(Bu — darsdagi Universitet bazasi, faqat yozish shaklini ko'rsatish uchun.)

6. Har so'rov **kamida bitta qator** qaytarsin. 5-so'rov bo'sh chiqsa — jadvalga juftsiz qator qo'shing (`INSERT`).

## Nima topshiriladi (LMS)

1. `familiya_4amaliy.sql` — 8 ta so'rov, VIEW va indeks tajribasining hamma buyruqlari; har birida `-- Savol:` va `-- Natija:` izohi.
2. 4 ta skrinshot — pgAdmin'dan, so'rov va natija bitta rasmda, Query Tool sarlavhasida baza nomi (`familiya_db`) ko'rinsin:
   - uch jadvalli JOIN (3-so'rov);
   - LEFT JOIN (5-so'rov);
   - EXPLAIN ANALYZE indekssiz — `Seq Scan` va `Execution Time` ko'rinsin;
   - EXPLAIN ANALYZE indeks bilan — `Index Scan` va `Execution Time` ko'rinsin.

## Baholash

| Mezon | Ball |
|---|---|
| 5 ta JOIN so'rovi (1–5) xatosiz ishlaydi va jadvaldagi talabni bajaradi (5 × 7) | 35 |
| 2 ta ichki so'rov (6–7) | 15 |
| VIEW (8): yaratilgan va undan so'rov | 10 |
| Indeks tajribasi: 100 000+ qator, EXPLAIN ANALYZE oldin va keyin, vaqtlar izohda | 20 |
| Skrinshotlar: o'z kompyuteringizdan, baza nomida familiya, so'rov va natija birga | 20 |
| **Jami** | **100** |

## Muhim

- Skrinshotlar o'z kompyuteringizdan bo'lsin, baza nomida familiyangiz ko'rinsin.
- Ikki talabaning so'rovlari bir xil bo'lsa (savollar va natijalar), ikkalasi ham 0 oladi. Darsdagi Universitet so'rovlarini ko'chirib topshirish ham hisobga olinmaydi.
- AI yozgan matn-hisobot qabul qilinmaydi. Topshiriladigan narsa — ishlaydigan `.sql` fayl va skrinshotlar. "Kutilgan natija" yoki "namunaviy natija" deb yozilgan, lekin bajarilmagan so'rov hisobga olinmaydi.
- O'z mavzuingiz jadvallari (2-amaliy topshirig'i) bo'lmasa — avval ularni yarating: bu ish o'sha jadvallarsiz bajarilmaydi.
- Katta jadval kompyuterda joy oladi (200 000 qator — 15–20 MB). Topshirgandan keyin o'chirsangiz bo'ladi: `DROP TABLE mijoz_katta;`
- MySQL'da bajarsangiz: `FULL JOIN` yo'q; `generate_series` yo'q — o'rniga `WITH RECURSIVE`, avval `SET SESSION cte_max_recursion_depth = 200000;`. `EXPLAIN ANALYZE` MySQL 8.0.18 dan bor, natijasi daraxt ko'rinishida: indekssiz — `Table scan`, indeks bilan — `Index lookup`. Skrinshot — MySQL Workbench'dan.
- MBBT o'rnatilmagan bo'lsa: onecompiler.com/postgresql — tepada 2-amaliydagi `CREATE TABLE` va `INSERT` lar, pastda so'rovlaringiz, Run.

## Ko'p uchraydigan xatolar

- **`column reference "…_id" is ambiguous`** — ustun ikkala jadvalda bor: jadval nomi yoki alias bilan yozing (`b.kitob_id`).
- **`invalid reference to FROM-clause entry for table "kitob"`** — alias berilgan (`FROM kitob k`), keyin to'liq nom yozilgan: `k.nomi` deb yozing.
- **`missing FROM-clause entry for table "k"`** — `k.nomi` yozilgan, lekin `k` hech qayerda e'lon qilinmagan: `JOIN kitob k ON …`.
- **Natijada qatorlar ko'payib ketdi** (har biri har biri bilan) — vergul bilan yozilgan jadvallar orasida shart yo'q yoki ON'da noto'g'ri ustunlar. ON'da FK = PK bo'lsin.
- **LEFT JOIN yozdim, lekin [null] qatorlar yo'q** — o'ng jadval sharti WHERE'da. Uni ON'ga ko'chiring.
- **LEFT JOIN + `COUNT(*)` — juftsizga 1 chiqdi** — `COUNT(o'ng_jadval.ustun)` yozing.
- **`more than one row returned by a subquery used as an expression`** — `>` dan keyingi ichki so'rov bir nechta qator qaytardi: `AVG`/`MAX` qo'shing yoki `IN` ishlating.
- **`subquery has too many columns`** — `IN (SELECT …)` ichida bitta ustun bo'lsin.
- **`relation "…" already exists`** — VIEW, jadval yoki indeks ikkinchi marta yaratilmoqda. VIEW'ni o'zgartirish: `CREATE OR REPLACE VIEW`.
- **`cannot update view`** — bir necha jadvalli VIEW'ni UPDATE qilib bo'lmaydi, asl jadvalni o'zgartiring.
- **Indeks bilan `Bitmap Heap Scan` chiqdi** — `ANALYZE jadval;` bajarilmagan. Bajarib, EXPLAIN'ni qaytaring — `Index Scan` chiqadi.
- **EXPLAIN'da `Gather`, `Parallel Seq Scan`** — `SET max_parallel_workers_per_gather = 0;` shu oynada bajarilmagan. Xato emas, lekin skrinshot uchun SET'ni bajaring.
- **`syntax error at or near "000"`** — son bo'shliq bilan yozilgan: `200 000`. To'g'risi: `200000`.

## Xohlasangiz: LeetCode

Bugungi mavzu bo'yicha bepul, "Easy" darajadagi masalalar ("SQL 50" rejasidan):
- JOIN: **1378** Replace Employee ID With The Unique Identifier (LEFT JOIN), **1068** Product Sales Analysis I, **1581** Customer Who Visited but Did Not Make Any Transactions (LEFT JOIN + IS NULL + GROUP BY), **577** Employee Bonus (LEFT JOIN va NULL);
- qiyinroq: **1280** Students and Examinations (CROSS JOIN + LEFT JOIN), **197** Rising Temperature va **1661** Average Time of Process per Machine (jadvalni o'zi bilan ulash);
- ichki so'rov: **1978** Employees Whose Manager Left the Company (`NOT IN`).

Masalani ochish: leetcode.com/problems/ + nomi, masalan leetcode.com/problems/employee-bonus. Tilni PostgreSQL yoki MySQL qilib tanlang.

"Accepted" yozuvi bor skrinshotni topshiriqqa qo'shib yuborishingiz mumkin.
