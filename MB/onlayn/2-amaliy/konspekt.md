# MB 2-amaliy — Jadvallar, cheklovlar va ma'lumot kiritish

**Qachon:** shanba, 12.12.2026, 14:10–15:10 (Toshkent vaqti) · BBB: https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23046 (kurs 19). D7, D5, D3 guruhlar — seshanba 15.12, 13:00.
**Guruhlar:** D8-25 AX, D6-25 DI, D4-25 KI, D2-25 SI, D1-25 ATT, D1A-25 ATT, 2OTD2A-25 SI, 2OTD8A-25 AX, D4A-25 KI
**Materiallar:** `slaydlar.pdf` (BBB'ga yuklanadi, 22 ta), `slaydlar.pptx` (tahrirlash uchun), `namoyish.sql` (darsda bajariladigan skript), `topshiriq.md`, `yoriqnoma.pdf` (dars paytida), `tayyorgarlik.md` (bugun kechqurun o'qish uchun).
**Dasturdan:** A3 — mini-loyiha uchun jadvallarni yaratish va to'ldirish (nazariya — M6).

Dars oxirida talaba uchta narsani qila olsin:
1. ER-diagrammadagi mohiyatdan `CREATE TABLE` yozadi: ustun turlari, PK, FK.
2. Cheklovlarni (NOT NULL, UNIQUE, CHECK, DEFAULT) qo'yadi va ular noto'g'ri ma'lumotni qanday to'xtatishini ko'radi.
3. `INSERT`, `UPDATE`, `DELETE`, `ALTER TABLE` bilan ishlaydi va WHERE'siz buyruq xavfini biladi.

Bu dars 1-amaliyning davomi: o'sha darsdagi "Universitet" ER-diagrammasidagi 5 ta mohiyat (Fakultet, Guruh, Talaba, Fan, Baho) bugun haqiqiy jadvalga aylanadi. Eng muhim qism — 18–42-daqiqalardagi jonli namoyish, ayniqsa "qo'riqchilar" bloki (ataylab xato). Vaqt yetmasa nazariyani (sl. 4–6) qisqartiring, cheklovlar slaydini (sl. 7) qoldiring.

13:00 dagi KT darsidan keyin 10 daqiqa tanaffus bor — pgAdmin'ni KT darsidan oldin ochib qo'ying.

---

## Bugun kechqurun (darsdan oldin)

1. Kompyuteringizda **PostgreSQL 19 va pgAdmin 9.19** o'rnatilgan, xizmat ishlab turibdi (11.12 da tekshirildi). Zaxira: onecompiler.com/postgresql (brauzerda), lekin u har "Run" da skriptni boshidan bajaradi — jadvallar saqlanmaydi, xato buyruqni skript oxiriga qo'shib ko'rsatiladi.
2. **`namoyish.sql` ni bir marta o'zingiz bajaring** — `sinov_univer` degan bazada, blokma-blok, 20–25 daqiqa. Natijalar va xato matnlari `yoriqnoma.pdf` dagidek chiqishi kerak (skript PostgreSQL'da tekshirilgan). Sinov bazasini o'chirmang — zaxira bo'ladi; darsda yangi baza ochasiz (`karimov_univer` o'rniga o'z familiyangiz bilan).
3. `tayyorgarlik.md` ni o'qing: har buyruq nega shunday, talabalar qayerda adashadi.

## Darsdan 15 daqiqa oldin

- BBB'ga kiring, `slaydlar.pdf` ni yuklang, yozib olishni yoqing.
- pgAdmin ochiq, server'ga ulangan (parol kiritilgan). `namoyish.sql` boshqa oynada (Bloknot) ochiq — bloklarni shundan nusxalaysiz.
- Query Tool'da shriftni kattalashtiring (Ctrl + sichqoncha g'ildiragi yoki File → Preferences → Query Tool → Editor → Font size 16) — talabalar ekranda o'qiy olsin.

---

## Vaqt rejasi (60 daqiqa)

| Vaqt | Slayd | Nima qilinadi |
|---|---|---|
| 0–5 | 1–3 | Salom, reja. So'rovnoma: mohiyat nimaga aylanadi |
| 5–18 | 4–8 | SQL buyruqlari guruhlari, diagrammadan jadvalga, turlar, cheklovlar. So'rovnoma 1 |
| 18–42 | 9–18 | Namoyish: CREATE → INSERT → qo'riqchilar → ALTER → UPDATE/DELETE → ON DELETE, DROP. So'rovnoma 2, 3 |
| 42–52 | 19 | Mustaqil ish: o'z variantidan 2 ta jadval |
| 52–60 | 20–22 | Topshiriq, test savoli, xulosa |

So'rovnoma javoblari: sl. 3 — **B**, sl. 8 — **B**, sl. 14 — **B**, sl. 18 — **C**, sl. 21 — **B**.

---

## 0–5 · Kirish (sl. 1–3)

- "Payshanba kuni bazaning chizmasini chizdik — ER-diagramma. Bugun shu chizmadan haqiqiy jadvallar quramiz, ularga ma'lumot kiritamiz va baza noto'g'ri ma'lumotni qanday qaytarishini ko'ramiz."
- "pgAdmin yoki boshqa MBBT bo'lsa — men bilan birga yozing. Bo'lmasa — onecompiler.com/postgresql ni oching, u brauzerda ishlaydi."

So'rovnoma (sl. 3): javob **B** (jadvalga). "Mohiyat — jadval, atribut — ustun, bitta yozuv — qator."

## 5–18 · Nazariya (sl. 4–8)

- **sl. 4 — SQL buyruqlari:** "SQL buyruqlari uch guruh. Birinchisi jadvalning tuzilishini quradi — CREATE, ALTER, DROP. Ikkinchisi ichidagi ma'lumot bilan ishlaydi — INSERT, UPDATE, DELETE. Uchinchisi o'qiydi — SELECT, dushanbadagi darsning mavzusi." O'xshatish: "Avval javon yasaymiz (DDL), keyin unga kitob teramiz (DML), keyin kitob qidiramiz (SELECT)."
- **sl. 5 — diagrammadan jadvalga:** 1-amaliydagi diagramma. "Har mohiyat — bitta CREATE TABLE. Har atribut — ustun va uning turi. PK — PRIMARY KEY. 1:N aloqa — 'ko'p' tomondagi jadvalda FK, ya'ni REFERENCES. M:N — oraliq jadval, bizda Baho."
- **sl. 6 — turlar:** "Har ustunning turi bor: son, matn, sana. Tur noto'g'ri bo'lsa, keyin hisob ham noto'g'ri." Ikki qoidani alohida ayting: telefon — matn (VARCHAR), chunki boshida + va 0 bor, u bilan hisob qilinmaydi; pul — NUMERIC, FLOAT emas (FLOAT tiyinlarni yo'qotishi mumkin).
- **sl. 7 — cheklovlar:** "Cheklov — bazaning qo'riqchisi. U noto'g'ri ma'lumotni eshikdan kiritmaydi." Har birini bitta misol bilan: NOT NULL — familiyasiz talaba bo'lmaydi; UNIQUE — ikki talabaning telefoni bir xil emas; CHECK — ball 0 dan 100 gacha; DEFAULT — sana yozilmasa, bugungi sana; FK — yo'q guruhga talaba yozilmaydi.
- So'rovnoma 1 (sl. 8): javob **B** (VARCHAR(13)).

## 18–42 · Namoyish (sl. 9–18)

Ekranni ulashing (pgAdmin oynasi). `namoyish.sql` dagi bloklarni bittadan Query Tool'ga qo'yib, belgilab, **F5**. Har blokdan keyin: "Kim bajardi — chatga '+'."

**0-qadam. Baza** (sl. 9)
1. Servers → PostgreSQL → **Databases** → o'ng tugma → **Create → Database** → nomi `karimov_univer` (o'z familiyangiz bilan, kichik harf) → Save.
2. Shu bazani tanlang → **Tools → Query Tool**. Yuqorida baza nomi ko'rinadi — "shu bazada ishlayapmiz".

**1-qadam. Ota jadvallar** (sl. 9, `namoyish.sql` 1-blok)
- `fakultet` va `guruh` ni yarating. Har qatorni o'qib bering: "fakultet_id — butun son, asosiy kalit. nomi — 100 belgigacha matn, bo'sh bo'lmaydi va takrorlanmaydi."
- Natija: pastda Messages — `CREATE TABLE`. Chapda ko'rinmasa: **Tables → o'ng tugma → Refresh**.

Aytiladi: "Guruh fakultetga bog'langan — shuning uchun avval fakultet. Ota bo'lmasa, bola yozilmaydi."

**2-qadam. Talaba, Fan, Baho** (sl. 10, 2-blok)
- `baho` jadvalida ikki narsani ko'rsating: `PRIMARY KEY (talaba_id, fan_id)` — "bitta talaba bitta fandan bitta baho oladi"; `ON DELETE CASCADE` — "talaba o'chsa, uning baholari ham o'chadi, buni 7-blokda ko'ramiz".

**3-qadam. INSERT** (sl. 11, 3-blok)
- Fakultet, guruh, talaba, fan, baho — shu tartibda.
- `'G''ulomov'` va `'Ma''lumotlar bazasi'` ga to'xtaling: "Matn bittalik qo'shtirnoq ichida. O'zbekcha o' va g' dagi apostrof matnni yopib qo'yadi, shuning uchun uni ikki marta yozamiz. Bu xatoni hammangiz qilasiz."
- `INSERT INTO fan (fan_id, nomi) VALUES (3, 'Oliy matematika');` — kredit yozilmadi. `SELECT * FROM fan;` — kredit 6 (DEFAULT).
- `SELECT * FROM talaba;` — 5 qator. Yusupovada telefon bo'sh — `[null]`.

**4-qadam. Qo'riqchilar** (sl. 12–13, 4-blok) — darsning eng muhim joyi
Har buyruqni alohida bajaring. Avval chatga so'rang: "Nima bo'ladi deb o'ylaysiz?" — keyin F5.
1. Familiya NULL → `null value in column "familiya" ... violates not-null constraint`.
2. Karimovning telefoni yana → `duplicate key value violates unique constraint "talaba_telefon_key"`.
3. 120 ball → `violates check constraint "baho_ball_check"`.
4. 99-guruh → `violates foreign key constraint "talaba_guruh_id_fkey"`, DETAIL: `Key (guruh_id)=(99) is not present in table "guruh"`.
5. Karimovga MB'dan yana baho → `duplicate key value violates unique constraint "baho_pkey"`.
6. To'g'ri varianti — o'tadi.

Aytiladi: "Xato — yomon belgi emas. Bu baza o'zini himoya qilyapti. Excel'da 120 ball yozsangiz, hech kim to'xtatmaydi."
Xato xabarini o'qishni o'rgating: ERROR — nima buzildi, DETAIL — qaysi qiymat. Ruscha chiqsa ham ma'nosi bir xil.

So'rovnoma 2 (sl. 14): javob **B** (FK xato beradi).

**5-qadam. ALTER TABLE** (sl. 15, 5-blok)
- `ADD COLUMN email`, `ALTER COLUMN telefon TYPE VARCHAR(20)`, `RENAME COLUMN email TO pochta`, `DROP COLUMN pochta`. Har biridan keyin chapda talaba → Columns → Refresh, yoki `SELECT * FROM talaba;`.
- Jadval nomini o'zgartirish — sinov jadvalida: `CREATE TABLE sinov`, `RENAME TO sinov_eski`, `DROP TABLE sinov_eski`.

Aytiladi: "ALTER — jadvalning tuzilishini o'zgartiradi, UPDATE — ichidagi ma'lumotni. Testda shu ikkisini ko'p adashtirishadi."

**6-qadam. UPDATE va DELETE** (sl. 16, 6-blok)
- Yusupovaga telefon yozamiz, Oliy matematika baholariga +5, 60 dan past baholarni o'chiramiz. Messages'da `UPDATE 1`, `DELETE 1` — nechta qatorga tegdi.
- WHERE'siz buyruqni **bajarmang**, faqat slayddagi ogohlantirishni ko'rsating: "`UPDATE talaba SET guruh_id = 2;` — hamma talaba 2-guruhga o'tib ketadi. Ortga qaytarib bo'lmaydi."
- `SELECT * FROM baho;` — o'zgargan qator oxiriga tushadi. So'rashsa: "ORDER BY yozilmasa, tartib kafolatlanmaydi — dushanba kuni ko'ramiz."

**7-qadam. Bog'langan ma'lumotni o'chirish va DROP** (sl. 17, 7–8-blok)
1. `DELETE FROM guruh WHERE guruh_id = 3;` → xato: guruhda Yusupova bor. "Ota o'chmaydi, bolasi bor."
2. Yusupovaning bahosi bor (`SELECT ... WHERE talaba_id = 4` — 1 qator). Talabani o'chiramiz → baholari ham o'chdi (0 qator) — ON DELETE CASCADE.
3. Endi guruhni o'chirsa bo'ladi — `DELETE 1`.
4. `DROP TABLE guruh;` → xato: talaba jadvali bog'langan. "O'chirish tartibi teskari: avval bola, keyin ota." To'g'ri tartibni slayddan o'qing, **bajarmang**.

So'rovnoma 3 (sl. 18): javob **C** (hamma talabalar 2-guruhga o'tadi).

Vaqt ortsa: bazani o'ng tugma → **ERD For Database** — pgAdmin 5 ta jadvalni va bog'lanishlarni o'zi chizib beradi. "Payshanba kuni qo'lda chizgan diagramma bilan solishtiring — bir xil bo'lishi kerak."

## 42–52 · Mustaqil ish (sl. 19)

- "1-amaliydagi diagrammangizni oching. `familiya_db` → Query Tool. Bitta ota jadval (masalan, Mijoz) va unga bog'langan bitta bola jadval (masalan, Buyurtma) yarating, har biriga 2 qator kiriting."
- "Tayyor bo'lsangiz chatga yozing: ikkala jadval nomi va FK qatori (REFERENCES ... )."
- 1–2 talabaga taqdimotchi huquqini bering — skriptini ko'rsatsin. Xatoni ovoz chiqarib birga o'qing: "ERROR nima deyapti? Qaysi qatorda?"
- Variant raqami esdan chiqqanlar uchun: 30 ta mavzu ro'yxati `topshiriq.md` da (31 → 1).

## 52–60 · Topshiriq va xulosa (sl. 20–22)

- sl. 20: .sql fayl + 4 ta skrinshot. Muddat: **dushanba, 14.12, 12:00** — "14:10 dagi darsda shu jadvallaringizga SELECT yozamiz. Jadvalsiz kelsangiz, ishlay olmaysiz."
- Test savoli (sl. 21): javob **B** (ALTER TABLE).
- sl. 22: uchta xulosa, keyingi dars — dushanba, 14.12, 14:10 — 3-amaliy (SELECT, WHERE, ORDER BY, GROUP BY).
- Yozib olishni to'xtating.

---

## Tipik xatolar va tuzatish

| Talaba aytadi / xato | Sabab | Nima qilish kerak |
|---|---|---|
| `syntax error at or near "..."` | Vergul tushib qolgan yoki ortiqcha, qavs yopilmagan | Ko'rsatilgan so'zdan oldingi qatorni tekshirish; oxirgi ustundan keyin vergul bo'lmaydi |
| `syntax error at or near "ulomov"` | Apostrof matnni yopib qo'ydi: `'G'ulomov'` | Ikki marta: `'G''ulomov'` |
| `column "Karimov" does not exist` | Matn qo'sh qo'shtirnoqda: `"Karimov"` | Matn — bittalik qo'shtirnoqda: `'Karimov'` |
| `relation "talaba" does not exist` | Jadval boshqa bazada yaratilgan yoki hali yaratilmagan | Query Tool yuqorisida baza nomini tekshirish |
| `relation "talaba" already exists` | CREATE ikkinchi marta bajarildi | Normal, jadval bor. Qayta qurish kerak bo'lsa — B reja |
| `violates foreign key constraint` (INSERT'da) | Ota jadvalda bunday id yo'q yoki tartib noto'g'ri | Avval ota jadvalga kiritish |
| `date/time field value out of range: "15.03.2006"` | Sana kun.oy.yil ko'rinishida. Kompyuter sozlamasiga qarab xato beradi yoki kun va oy almashib ketadi (sizning PostgreSQL'da DMY — xato chiqmaydi, darsda namoyish qilmang) | Doim `'2006-03-15'` (yil-oy-kun) |
| `value too long for type character varying(13)` | Matn VARCHAR uzunligidan uzun | Uzunlikni oshirish (ALTER ... TYPE) yoki qisqa yozish |
| "Hammasini birdan bajardim, hech narsa yaratilmadi" | Bitta buyruq xato bo'lsa, pgAdmin butun paketni bekor qiladi | Bloklab bajarish; xatoni tuzatib qayta |
| "Jadval chapda ko'rinmayapti" | Daraxt yangilanmagan | Tables → o'ng tugma → Refresh |
| "UPDATE hamma qatorni o'zgartirib yubordi" | WHERE yozilmagan | Qayta tiklab bo'lmaydi: ma'lumotni qayta kiritish. Keyin doim WHERE |

**B reja (namoyishda chalkashib ketsa):** `DROP TABLE IF EXISTS baho, talaba, fan, guruh, fakultet CASCADE;` — keyin 1-blokdan qayta. Talabalarga: "Hayotda shunday bo'ladi, shuning uchun skript faylda saqlanadi — hammasini bir daqiqada qayta quramiz."

## Manbalar
- `MB/3-dars/3-Amaliy.pdf` — eski qo'llanma: CREATE, ALTER, DROP, INSERT, UPDATE, DELETE ("Imtihon" bazasi). Undagi xatolar (CREARE, `int(10)`, qiymatlar teskari qo'shtirnoqda, "faqat bo'sh jadvalni o'chirish mumkin", `&` o'rniga AND) bu materiallarda tuzatilgan.
- `MB/5-dars/5-maruza.pdf` — M6 nazariyasi.
- `MB/2-dars/topshiriq.txt` — 30 ta predmet soha.
