# 3-amaliy mashg'ulot topshirig'i

**Mavzu:** SELECT so'rovlari: WHERE, ORDER BY, agregat funksiyalar, GROUP BY va HAVING
**Muddat:** chorshanba, 16-dekabr 2026, 23:59
**Baho:** 100 ball

## Variant

Predmet sohangiz — 1–2-amaliydagi mavzu: jurnaldagi tartib raqamingiz bo'yicha. Raqamingiz 30 dan katta bo'lsa, 30 ni ayiring (31 → 1, 35 → 5). So'rovlar 2-amaliy topshirig'ida o'z mavzuingiz bo'yicha yaratgan jadvallaringizga yoziladi.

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

1. `familiya_db` bazangizni oching (pgAdmin → baza → Query Tool). Darsdagi Universitet bazasi (`familiya_univer2`, 2-amaliy namoyishidagi `familiya_univer` ham) bu topshiriqqa **kirmaydi** — so'rovlar o'z mavzuingiz jadvallarida.
2. Avval o'zingizga 10 ta savol tuzing — o'z sohangiz bo'yicha, oddiy o'zbek tilida, xuddi rahbaringiz so'raganday: "Qaysi mijozlar 3 martadan ko'p kelgan?", "O'tgan oy nechta kredit berildi?" Keyin har savolga bitta SELECT yozing. Darsdagidek: avval jadvalga qarang, natija qanday bo'lishini tasavvur qiling, keyin yozing.
3. 10 ta so'rovning har biri quyidagi ro'yxatdagi bittadan bandni ishlatsin (boshqa bandlar ham qo'shilaversin):

| № | So'rovda albatta bo'lsin | Savolga misol ("Kutubxona" mavzusi uchun) |
|---|---|---|
| 1 | Hisoblangan ustun va `AS` | Har bir kitob necha kun kechiktirilgan (`qaytardi - muddat AS kechikish`) |
| 2 | `WHERE` da ikki shart, `AND` | 2020-yildan keyin chiqqan va 5 nusxadan kam qolgan kitoblar |
| 3 | `OR` (qavs bilan, `AND` bilan birga) yoki `NOT` | Badiiy yoki tarix bo'limidagi, 2000-yildan keyin chiqqan kitoblar |
| 4 | `IN` yoki `NOT IN` | Toshkent, Samarqand va Buxoro filiallaridagi kitobxonlar |
| 5 | `BETWEEN` (son yoki sana) | Noyabr oyida olingan kitoblar |
| 6 | `LIKE` (`%` yoki `_` bilan) | Nomi "O'zbek" bilan boshlanadigan kitoblar |
| 7 | `IS NULL` yoki `IS NOT NULL` | Hali qaytarilmagan kitoblar (qaytarilgan sanasi yo'q) |
| 8 | `ORDER BY` + `LIMIT` | Eng ko'p o'qilgan 3 ta kitob |
| 9 | Agregatlar: `COUNT`, `SUM` yoki `AVG`, `MIN`, `MAX` dan kamida uchtasi bitta so'rovda | Kitoblar soni, o'rtacha sahifa, eng eski va eng yangi nashr yili |
| 10 | `GROUP BY` + `HAVING` (+ `ORDER BY`) | 10 tadan ortiq kitob olgan kitobxonlar, ko'pidan boshlab |

4. Har so'rovning **ustiga** savolni, **ostiga** natijani qisqa yozing:

```sql
-- 10. Savol: qaysi talabalarning o'rtacha bali 90 va undan yuqori? Kuchlisidan boshlab.
SELECT talaba_id, ROUND(AVG(ball), 1) AS ortacha
FROM baho
GROUP BY talaba_id
HAVING AVG(ball) >= 90
ORDER BY ortacha DESC;
-- Natija: 3 qator, eng yuqorisi 7-talaba — 94.0
```

(Bu — darsdagi Universitet bazasi, faqat yozish shaklini ko'rsatish uchun.)

5. Har so'rov **kamida bitta qator** qaytarsin. Bo'sh chiqsa — shartni o'zgartiring yoki jadvalga ma'lumot qo'shing (`INSERT`). Jadvalda NULL bo'lmasa, bitta qatorni o'zgartiring: `UPDATE ... SET telefon = NULL WHERE ...;` (ustun `NOT NULL` bo'lmasa). Sana ustuni bo'lmasa, `BETWEEN` ni son bilan yozing.

## Nima topshiriladi (LMS)

1. `familiya_3amaliy.sql` — 10 ta so'rov, har birida `-- Savol:` va `-- Natija:` izohi.
2. 4 ta skrinshot — pgAdmin'dan, so'rov va natija bitta rasmda, Query Tool sarlavhasida baza nomi (`familiya_db`) ko'rinsin:
   - `LIKE` yoki `BETWEEN` so'rovi;
   - `ORDER BY` + `LIMIT`;
   - agregatlar (9-so'rov);
   - `GROUP BY` + `HAVING` (10-so'rov).

## Baholash

| Mezon | Ball |
|---|---|
| 10 ta so'rov xatosiz ishlaydi va jadvaldagi bandni ishlatadi (10 × 5) | 50 |
| Savol va so'rov bir-biriga mos: so'rov aynan yozilgan savolga javob beradi | 15 |
| Mantiq to'g'ri: AND/OR qavsi, NULL — `IS NULL` bilan, GROUP BY qoidasi, HAVING va WHERE o'z joyida | 15 |
| Skrinshotlar: o'z kompyuteringizdan, baza nomida familiya, so'rov va natija birga | 20 |
| **Jami** | **100** |

## Muhim

- Skrinshotlar o'z kompyuteringizdan bo'lsin, baza nomida familiyangiz ko'rinsin.
- Ikki talabaning so'rovlari bir xil bo'lsa (savollar va natijalar), ikkalasi ham 0 oladi. Darsdagi Universitet so'rovlarini ko'chirib topshirish ham hisobga olinmaydi.
- AI yozgan matn-hisobot qabul qilinmaydi. Topshiriladigan narsa — ishlaydigan `.sql` fayl va skrinshotlar. "Kutilgan natija" yoki "namunaviy natija" deb yozilgan, lekin bajarilmagan so'rov hisobga olinmaydi.
- O'z mavzuingiz jadvallari (2-amaliy topshirig'i) bo'lmasa — avval ularni yarating: bu ish o'sha jadvallarsiz bajarilmaydi.
- MySQL'da bajarsangiz ham bo'ladi: `ILIKE` yo'q (MySQL'da oddiy `LIKE` ham katta-kichik harfni farqlamaydi); matn uzunligi — `CHAR_LENGTH` (`LENGTH` o'zbekcha harflarda baytlarni sanaydi). MySQL ba'zan GROUP BY qoidasini buzgan so'rovni ham bajaradi — baribir qoidaga amal qiling. Skrinshot — MySQL Workbench'dan.
- MBBT o'rnatilmagan bo'lsa: onecompiler.com/postgresql — tepada 2-amaliydagi `CREATE TABLE` va `INSERT` lar, pastda so'rovlaringiz, Run. Natija ekranini skrinshot qiling.

## Ko'p uchraydigan xatolar

- **Xato yo'q, lekin natija bo'sh** — `= NULL` yozilgan (`IS NULL` kerak) yoki matn jadvaldagidek emas: `'toshkent'` va `'Toshkent'` — har xil qiymat.
- **`syntax error at or near "000"`** — son bo'shliq bilan yozilgan: `1 000 000`. To'g'risi: `1000000`.
- **`operator does not exist: date >= integer`** — sana qo'shtirnoqsiz yozilgan. To'g'risi: `'2026-11-01'` (yil-oy-kun).
- **`must appear in the GROUP BY clause or be used in an aggregate function`** — SELECT'dagi ustun GROUP BY'da ham, COUNT/SUM ichida ham emas.
- **`aggregate functions are not allowed in WHERE`** — `COUNT(*) > 3` kabi shart HAVING'ga yoziladi.
- **`column "summa" does not exist`** — SELECT'da `AS` bilan bergan nomingiz WHERE va HAVING'da ishlamaydi: ifodaning o'zini yozing. ORDER BY'da esa ishlaydi.
- **`function sum(character varying) does not exist`** — narx matn (VARCHAR) qilib yaratilgan. Tuzatish: `ALTER TABLE jadval ALTER COLUMN narx TYPE NUMERIC(12,2) USING narx::numeric;`
- **AND va OR aralash, natijada ortiqcha qatorlar** — qavs qo'ying: `(A OR B) AND C`.

## Xohlasangiz: LeetCode

Bugungi mavzu bo'yicha bepul, "Easy" darajadagi masalalar (ko'pi "SQL 50" rejasidan):
- WHERE: **1757** Recyclable and Low Fat Products, **584** Find Customer Referee (NULL'ga e'tibor bering), **620** Not Boring Movies;
- GROUP BY: **1729** Find Followers Count, **596** Classes With at Least 5 Students (HAVING), **2356** Number of Unique Subjects Taught by Each Teacher (`COUNT(DISTINCT …)`);
- qo'shimcha: **1148** Article Views I, **1683** Invalid Tweets, **182** Duplicate Emails, **586** Customer Placing the Largest Number of Orders.

Masalani ochish: leetcode.com/problems/ + nomi, masalan leetcode.com/problems/find-customer-referee. Tilni PostgreSQL yoki MySQL qilib tanlang.

"Accepted" yozuvi bor skrinshotni topshiriqqa qo'shib yuborishingiz mumkin.
