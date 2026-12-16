# MB 3-amaliy — SELECT: WHERE, ORDER BY, agregat funksiyalar, GROUP BY va HAVING

**Qachon:** dushanba, 14.12.2026, 14:10–15:10 (Toshkent vaqti) · BBB: https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23047 (kurs 19). D7, D5, D3 guruhlar — chorshanba 16.12, 16:30 (kurs 36, rus tilida, alohida tayyorlanadi).
**Guruhlar:** D8-25 AX, D6-25 DI, D4-25 KI, D2-25 SI, D1-25 ATT, D1A-25 ATT, 2OTD2A-25 SI, 2OTD8A-25 AX, D4A-25 KI
**Materiallar:** `slaydlar.pdf` (BBB'ga yuklanadi, 31 ta), `slaydlar.pptx` (tahrirlash uchun), `namoyish.sql` (darsdagi so'rovlar + LeetCode jadvallari), `topshiriq.md`, `yoriqnoma.pdf` (dars paytida yoningizda), `tayyorgarlik.md` (bugun kechqurun o'qish uchun).
**Dasturdan:** A4 — SELECT: WHERE, AND/OR/NOT, IN, BETWEEN, LIKE, ORDER BY, agregat funksiyalar, GROUP BY / HAVING.

Dars oxirida talaba uchta narsani qila olsin:
1. Oddiy gap bilan berilgan savolni `SELECT … FROM … WHERE … ORDER BY` ga aylantiradi; AND va OR aralashsa qavs qo'yadi, NULL'ni `IS NULL` bilan tekshiradi.
2. COUNT, SUM, AVG, MIN, MAX bilan hisoblaydi va GROUP BY bilan guruhlab hisobot chiqaradi.
3. WHERE va HAVING farqini tushunadi; LeetCode "SQL 50" ning oson masalalarini o'zi yechadi.

Bu dars 2-amaliyning davomi: jadval qurdik, endi undan savol so'raymiz. Namoyish alohida `familiya_dokon` bazasida, bitta jadvalda — onlayn do'kon buyurtmalari, 30 qator. Talabalarning jadvallari har xil, shuning uchun darsda hamma bir xil ma'lumotda ishlaydi va natijani solishtira oladi. Uyga — o'z jadvallariga 10 ta so'rov.

Darsning eng muhim joylari: qavs tuzog'i (sl. 10–11), NULL tuzog'i (sl. 14–16), GROUP BY va HAVING (sl. 21–26). Vaqt yetmasa nimani qisqartirish kerakligi pastda yozilgan.

Shu kuni 15:20 va 16:30 da D-guruhlar (kurs 36) darslari bor — oraliqda 10 daqiqa.

---

## Bugun kechqurun (darsdan oldin)

1. pgAdmin'da **`karimov_dokon`** bazasini yarating (o'z familiyangiz bilan). Darsda shu bazada ishlaysiz — talabalarga Create oynasini ochib ko'rsatasiz, xolos.
2. Shu bazada **L-blokni** bajaring (`namoyish.sql` oxirida: LeetCode masalalarining 6 ta jadvali). Darsda talabalar chatga yozgan yechimni shu jadvallarda bajarib ko'rsatasiz.
3. **`namoyish.sql` ning 1–12-bloklarini bir marta o'zingiz bajaring** (20 daqiqa), har so'rovni alohida: belgilab → F5. Har so'rov ostida kutilgan natija yozilgan — solishtiring. "XATO" deb belgilanganlari ataylab: xato chiqishi kerak. Oxirida `DROP TABLE buyurtma;` — darsda 1-blokni talabalar bilan birga qayta bajarasiz.
4. `tayyorgarlik.md` ni o'qing: har bir so'rov nima uchun shunday, talabalar qayerda adashadi, LeetCode yechimlari.

## Darsdan 15 daqiqa oldin

- BBB'ga kiring, `slaydlar.pdf` ni yuklang, yozib olishni yoqing.
- pgAdmin ochiq: `karimov_dokon` → **Tools → Query Tool**, shrift 16 (Ctrl + sichqoncha g'ildiragi). `namoyish.sql` Bloknotda ochiq.
- 1-blok (CREATE + 30 qator INSERT, 3 987 belgi) nusxalashga tayyor. BBB chatiga sig'adi; chat qabul qilmasa — **Umumiy qaydlar** (Shared notes) ga joylang.
- So'rovnomalar uchun BBB'da **Polling → A/B/C/D** shabloni (4 marta kerak bo'ladi).

---

## Vaqt rejasi (60 daqiqa)

| Vaqt | Slayd | Nima qilinadi |
|---|---|---|
| 0–4 | 1–4 | Uzum'dagi filtr = SQL, reja, so'rovning qismlari |
| 4–9 | 5–6 | Baza va 1-blok (hamma birga), SELECT, AS, DISTINCT |
| 9–18 | 7–11 | WHERE, AND/OR/NOT, LeetCode 1757, so'rovnoma 1, qavs |
| 18–28 | 12–17 | IN, BETWEEN, LIKE, so'rovnoma 2, NULL va NULL tuzog'i, LeetCode 584 |
| 28–32 | 18–19 | ORDER BY, LIMIT, LeetCode 620 |
| 32–44 | 20–26 | Agregat, GROUP BY, ataylab xato, HAVING, so'rovnoma 3, hammasi bitta so'rovda |
| 44–53 | 27–28 | LeetCode mustaqil: 1729, 596, 2356 va javoblar |
| 53–60 | 29–31 | Tipik xatolar, test savoli, xulosa, uyga vazifa |

So'rovnoma javoblari: sl. 10 — **C**, sl. 14 — **B**, sl. 25 — **D**, sl. 30 — **A**.

---

## 0–4 · Kirish (sl. 1–4)

- sl. 1: "O'tgan darsda jadval qurdik, ma'lumot kiritdik. Ma'lumot undan javob olish uchun yig'iladi. Bugun bazaga savol berishni o'rganamiz."
- sl. 2 — **ilmoq**: "Uzum yoki boshqa do'kon ilovasida oxirgi marta nimani qidirdingiz, qaysi filtrni bosdingiz? Chatga yozing." 2–3 javobni o'qing va jadvaldagi qatorga bog'lang: narx filtri — BETWEEN, brend — IN, "avval arzonlari" — ORDER BY. "Har bir tugma — bazaga ketadigan so'rovning bir bo'lagi."
- sl. 3: reja — uch narsa. "Dars yozib olinmoqda."
- sl. 4: "Savolni avval o'zbekchada o'qing, keyin bo'laklarga ajrating: nimani ko'rsatay — SELECT, qaysi jadvaldan — FROM, qaysi qatorlarni — WHERE, qanday tartibda — ORDER BY, nechtasini — LIMIT." Yozilish tartibi qat'iy, majburiysi faqat SELECT va FROM.

## 4–9 · Baza va birinchi so'rovlar (sl. 5–6)

Ekranni ulashing (pgAdmin oynasi).

**0-qadam. Baza** (sl. 5). Talabalar: Databases → o'ng tugma → **Create → Database** → `familiya_dokon` → Save → Tools → **Query Tool**. Siz oynani ochib ko'rsatasiz va Cancel bosasiz: "Men bazani oldindan ochib qo'ydim." Nega alohida baza: "1-blokda `buyurtma` jadvali yaratiladi. Kimningdir uy vazifasida xuddi shunday nomli jadval bor — alohida bazada unga tegmaydi."

**1-blok.** Chatga tashlang. "Nusxalang, Query Tool'ga qo'ying, F5. Pastda `INSERT 0 30` chiqsa — chatga '+'." 2 daqiqadan ko'p kutmang: "Ulgurmaganlar hozir ekranimga qarab turing, keyin yozib olishdan ko'rasiz." onecompiler'dagilar: 1-blok tepada, so'rov pastida, Run.

**2-blok** (sl. 6):
- `SELECT * FROM buyurtma;` — 30 qator, 11 ustun. "`*` — hamma ustun. Katta jadvalda bunday qilmang — keraklisini yozing."
- `narx * soni AS summa` — "summa bazada saqlanmaydi, har safar hisoblanadi, Excel'dagi formuladek. Guruch 2 qop — 190 000."
- `SELECT DISTINCT shahar` — 6 qator. "Tartib sizda boshqacha chiqishi mumkin — ORDER BY yozilmasa, tartib kafolatlanmaydi."

## 9–18 · WHERE va mantiq (sl. 7–11)

**3-blok** (sl. 7):
- Samarqand → 5 qator.
- `narx >= 5000000` → 5 qator. Galaxy S24 bekor bo'lgan, lekin chiqdi: "WHERE faqat siz aytgan shartni tekshiradi."
- `sana = '2026-11-11'` → 5 qator, hammasi SALE11: "11.11 — chegirmalar kuni."
- Qoida: matn va sana — 'bittalik qo'shtirnoqda', son — qo'shtirnoqsiz. Apostrof — 2-amaliydagidek: `'Farg''ona'`.

**4-blok** (sl. 8): AND → 5, OR → 11, NOT → 27 (`NOT holat = 'bekor'` va `holat <> 'bekor'` bir xil). Kuryer kechikkan buyurtmalar: "Bugun 14-dekabr. 8-dekabr va undan oldin berilgan, hali kutilayotgan buyurtmalar — operator ularga qo'ng'iroq qiladi." → 3 qator (24, 25, 26).

**LeetCode 1757** (sl. 9). "Birinchi masalani birga yechamiz. Chatga yozing — 1 daqiqa." Birinchi to'g'ri javobni L-blokdagi `products` jadvalida bajaring → 1 va 3. "LeetCode'da ham xuddi shunday yozasiz, MySQL yoki PostgreSQL ni tanlab, Submit bosasiz." 1-amaliydan keyin uyda yechganlar bo'lsa — maqtang.

**So'rovnoma 1** (sl. 10): javob **C**. Keyin 5-blokni bajaring: A — 11 qator, B — 0, C — 5, IN bilan — 5.

**sl. 11 — qavs:** "A natijasida 45 000 so'mlik paypoq bor. U 1 milliondan qimmatmi? Yo'q. Nega chiqdi?" Javob: "Matematikadagidek: 2 + 3 × 4 = 14, chunki avval ko'paytirish. SQL'da AND — ko'paytirish, OR — qo'shish." B — 0 qator: "bitta buyurtma ikki shaharga bormaydi". Qoida: AND va OR aralashsa — qavs yoki IN.

## 18–28 · IN, BETWEEN, LIKE, NULL (sl. 12–17)

**6-blok** (sl. 12–13):
- IN → 13 (vodiy). "IN — bir nechta OR'ning qisqasi."
- BETWEEN 100 000 va 500 000 → 6 qator; 500 000 so'mlik dazmol ham chiqdi — "chegaralar kiradi". Noyabr → 18.
- `LIKE 'Samsung%'` → 4 qator, ichida kir yuvish mashinasi: "Telefon qidirdik, kir yuvish mashinasi chiqdi. LIKE so'zni ko'radi, ma'noni emas." `AND kategoriya = 'Telefon'` → 3. `'%Galaxy%'` → 3.
- `LIKE 'samsung%'` → 0 qator, `ILIKE` → 4. "PostgreSQL'da LIKE harfni farqlaydi, MySQL'da farqlamaydi."
- `'Farg'ona'` → `syntax error at or near "ona"`. "Apostrof matnni yopib qo'ydi."

**So'rovnoma 2** (sl. 14): javob **B** (0 ta, xato ham yo'q). Keyin 7-blok: `= NULL` → 0, `IS NULL` → 21, `IS NOT NULL` → 9, `SELECT NULL = NULL;` → `[null]`.

**sl. 15 — NULL:** "NULL — 0 ham emas, bo'sh matn ham emas. Jurnaldagi bo'sh katak: 0 ball olgan talaba bilan hali baholanmagan talaba — boshqa-boshqa narsa. NULL bilan har qanday taqqoslash 'bilmayman' beradi, WHERE esa faqat 'ha' bo'lganini o'tkazadi."

**sl. 16 — NULL tuzog'i:** savolni o'qing, "Nechta chiqadi?" deb so'rang (30 − 4 = 26). Bajaring → **5 qator**. Pauza. "21 ta promokodsiz buyurtma qayerda?" → `OR promokod IS NULL` → 26.

**LeetCode 584** (sl. 17): chatga, 2 daqiqa. Ko'pchilik `WHERE referee_id <> 2` yozadi — bajaring: faqat Zack. Keyin to'g'risi: Will, Jane, Bill, Zack. "Bu 'Easy' masala, lekin ko'p odam birinchi urinishda aynan NULL'da yiqiladi."

## 28–32 · ORDER BY va LIMIT (sl. 18–19)

**8-blok** (sl. 18): eng qimmat 3 ta yetkazilgan: iPhone 15, Lenovo noutbuk, kir yuvish mashinasi. `ORDER BY shahar, narx DESC` — avval shahar, ichida narx. "LIMIT oxirida: avval saralanadi, keyin kesiladi."

**LeetCode 620** (sl. 19): `%` — bo'linmaning qoldig'i. Chatga 2 daqiqa → 5 House card 9.1, 1 War 8.9. Vaqt kam bo'lsa — uyga (javobi sl. 28 da).

## 32–44 · Agregat, GROUP BY, HAVING (sl. 20–26)

**9-blok** (sl. 20): 30 | 56 104 000 | 1 860 367 | 32 000 | 11 900 000. COUNT turlari: 30 | 9 | 12 | 6. `narx < 1000000` → 20. "O'rtacha narx 1,86 million, lekin 30 tadan 20 tasi bir milliondan arzon. Bitta iPhone o'rtachani tortib ketdi. 'O'rtacha maosh' ham shunday."

**10-blok** (sl. 21–23):
- To'lov: Payme 11 — 38 297 000, Click 11 — 16 959 000, Naqd 8 — 848 000. "Soni bo'yicha durang, puli bo'yicha Payme ikki barobardan ko'p. Nimani o'lchasangiz, g'olib shunga qarab o'zgaradi."
- Shahar: Toshkent 9, Farg'ona 5, Samarqand 5, Andijon 4, Namangan 4, Buxoro 3.
- Kategoriya (faqat yetkazilgan): Telefon 18 190 000, Maishiy texnika 13 250 000, Elektronika 7 520 000, Kiyim 2 094 000, Oziq-ovqat 426 000, Kitob 329 000. "Avval WHERE bekor va kutilayotganlarni chiqaradi, keyin GROUP BY qolganini uyumlaydi."
- **Ataylab xato** (sl. 23): `GROUP BY shahar` + SELECT'da mahsulot → `must appear in the GROUP BY clause…`. Avval chatga so'rang: "Nima bo'ladi?" Keyin: "Toshkent uyumida 9 xil mahsulot. Natijada Toshkentga bitta qator tegadi — qaysi mahsulotni yozay? Baza taxmin qilmaydi."

**11-blok** (sl. 24): doimiy mijozlar → Aziz K. 4, Dilnoza R. 3, Jasur T. 3, Kamola H. 3, Madina Y. 3. `WHERE COUNT(*) >= 3` → `aggregate functions are not allowed in WHERE`. O'xshatish — slayddagi olma va savat.

**So'rovnoma 3** (sl. 25): javob **D** (HAVING).

**12-blok** (sl. 26): Toshkent 5 — 15 260 000, Samarqand 5 — 9 844 000, Farg'ona 3 — 6 979 000, Buxoro 3 — 6 061 000. "Buxoro ro'yxatga bitta muzlatkich bilan kirdi." Jadvaldagi raqamlarni yuqoridan pastga o'qing: baza so'rovni FROM'dan boshlaydi, SELECT — beshinchi. Keyin `WHERE summa > 1000000` → `column "summa" does not exist`; to'g'risi — `WHERE narx * soni > 1000000` → 10 qator.

## 44–53 · LeetCode mustaqil (sl. 27–28)

- "5 daqiqa. Uchalasi ham GROUP BY bilan. Chatga: A – …, B – …, C – …"
- 2–3 javobni L-blok jadvallarida bajaring. Ko'p uchraydigan xatolar:
  - 1729: ORDER BY unutilgan (LeetCode tartibni ham tekshiradi);
  - 596: `HAVING COUNT(*) > 5` — "kamida 5" bu `>= 5`; `WHERE COUNT(...)` — xato;
  - 2356: DISTINCT'siz `COUNT(subject_id)` → 1-o'qituvchiga 3 chiqadi, kerak — 2.
- sl. 28: javoblar. "Skrinshot qilib oling."
- Vaqt ortsa: 182 (takroriy email) yoki 1148 (o'z maqolasini ko'rganlar) — `tayyorgarlik.md` da.

## 53–60 · Xatolar, test, xulosa (sl. 29–31)

- sl. 29: bir daqiqa. "Uy vazifasida xato chiqsa — shu jadvalga qarang."
- sl. 30: javob **A**. "Bajarilish tartibi boshqa (sl. 26), lekin savol yozilish tartibi haqida."
- sl. 31: xulosa — to'rt qator. Uyga: o'z bazasida 10 ta so'rov, `familiya_3amaliy.sql` + 4 ta skrinshot, muddat — **chorshanba, 16.12, 23:59** (`topshiriq.md`; kerak bo'lsa o'zgartiring). Keyingi amaliyot — **seshanba, 15.12, 14:10: JOIN**.
- Yozib olishni to'xtating.

---

## Vaqt yetmasa

Qisqartiriladi: sl. 9 (1757 — javobni o'zingiz ko'rsating), sl. 13 (faqat `'Samsung%'`), sl. 17 va 19 (LeetCode 584, 620 — uyga, javoblar sl. 28 da), sl. 22 (bitta jadval), sl. 27–28 (uyga), sl. 29.
Qoldiriladi: sl. 5–8, 10–11, 14–16, 18, 20–21, 23–26, 31.

30 daqiqalik variant: sl. 1–2 → 5–8 → 10–11 → 14–16 → 18 → 20–21 → 24 → 26 → 31.

---

## Tipik xatolar va tuzatish

| Talaba aytadi / xato | Sabab | Nima qilish kerak |
|---|---|---|
| `relation "buyurtma" does not exist` | Query Tool boshqa bazada ochilgan (ko'pincha `postgres`) | Query Tool sarlavhasida baza nomini tekshirish: `familiya_dokon` → Tools → Query Tool |
| `relation "buyurtma" already exists` | 1-blok ikkinchi marta bajarildi | Hech narsa qilmang, jadval bor. Qayta qurish kerak bo'lsa — B reja |
| `syntax error at or near "ona"` | `'Farg'ona'` — apostrof matnni yopdi | `'Farg''ona'` |
| `syntax error at or near "000"` | Son bo'shliq bilan: `narx > 1 000 000` | `1000000` — bo'shliqsiz |
| `column "Toshkent" does not exist` | Matn qo'sh qo'shtirnoqda | `'Toshkent'` |
| Qator chiqmadi, xato yo'q | `= NULL`; yoki harf mos emas: `'telefon'` ≠ `'Telefon'` | `IS NULL`; matnni jadvaldagidek yozish yoki `ILIKE` |
| "Toshkentdagi arzon narsalar ham chiqdi" | `A OR B AND C`, qavssiz | `(A OR B) AND C` yoki `IN` |
| "Promokodsizlar chiqmadi" | `promokod <> 'YANGI10'` NULL'ni o'tkazmaydi | `… OR promokod IS NULL` |
| `must appear in the GROUP BY clause` | SELECT'dagi ustun GROUP BY'da ham, agregatda ham emas | GROUP BY'ga qo'shish yoki SELECT'dan olib tashlash |
| `aggregate functions are not allowed in WHERE` | COUNT/SUM sharti WHERE'da | HAVING'ga ko'chirish |
| `column "summa" does not exist` | SELECT'dagi nom WHERE yoki HAVING'da ishlatilgan | Ifodaning o'zi: `narx * soni > 1000000` |
| `function sum(character varying) does not exist` | O'z jadvalida narx VARCHAR qilib yaratilgan | `ALTER TABLE … ALTER COLUMN narx TYPE NUMERIC(12,2) USING narx::numeric` |
| "Natija tartibi sizdagidan boshqacha" | ORDER BY yozilmagan | ORDER BY qo'shish |

**B reja (namoyishda chalkashib ketsa):** `DROP TABLE IF EXISTS buyurtma;` → 1-blokdan qayta. LeetCode jadvallari buzilsa — fayl oxiridagi `DROP TABLE IF EXISTS products, customer, cinema, followers, courses, teacher;`, keyin L-blok qaytadan. pgAdmin umuman ishlamasa — onecompiler.com/postgresql: 1-blok tepada, so'rov pastida, Run.

## Manbalar

- `MB/4-dars/4-Amaliy.pdf` — eski qo'llanma (SELECT, WHERE, agregat, GROUP BY). Undagi xatolar bu materiallarda tuzatilgan: `&&` va `||` mantiqiy amal sifatida (MySQL'ning eski yozuvi; PostgreSQL'da `||` — matnlarni ulash), "0 = FALSE" kabi MySQL'ga xos gaplar, sanani `'02/03/1970'` ko'rinishida yozish (sozlamaga qarab 2-mart yoki 3-fevral bo'lib o'qiladi).
- `MB/4-dars/topshiriq.txt` — eski topshiriq. ANY/ALL ichki so'rov bilan ishlaydi — 4-amaliy (JOIN va ichki so'rovlar) mavzusi, bugungi topshiriqdan olib tashlandi.
- `MB/6-dars/6. SELECT va so'rovlarni optimallashtirish.pdf` — nazariya.
- LeetCode: recyclable-and-low-fat-products (1757), find-customer-referee (584), not-boring-movies (620), find-followers-count (1729), classes-more-than-5-students (596), number-of-unique-subjects-taught-by-each-teacher (2356). Shartlar va misol ma'lumotlari doocs/leetcode nusxasidan olindi, yechimlar 2026-12-13 da PostgreSQL 19 (PGlite) da tekshirildi.
