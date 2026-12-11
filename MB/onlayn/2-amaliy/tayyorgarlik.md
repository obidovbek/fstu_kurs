# MB 2-amaliy — o'qituvchi uchun tayyorgarlik matni

Bu matn sizning o'zingiz uchun, talabalarga berilmaydi. Maqsad — ertaga har bir buyruqni bemalol yozish, xato chiqqanda nima bo'lganini darhol tushuntirish va talabalarning savollariga javob bera olish.

Bugun kechqurun shunday qiling:
1. Shu matnni o'qing — 30–40 daqiqa.
2. pgAdmin'ni oching (kompyuteringizda PostgreSQL 19 va pgAdmin 9.19 o'rnatilgan, xizmati ishlab turibdi). `sinov_univer` degan baza oching va `namoyish.sql` ni blokma-blok bajaring — 20–25 daqiqa. Natijalar va xato matnlari `yoriqnoma.pdf` dagidek chiqishi kerak.
3. `sinov_univer` ni o'chirmang. Darsda yangi bazani o'z familiyangiz bilan ochasiz, sinov bazasi esa zaxira bo'ladi: biror narsa chalkashsa, tayyor natijani shu yerdan ko'rsatasiz.

Ertaga 13:00 da KT 2-amaliy bor, MB'gacha 10 daqiqa tanaffus. pgAdmin'ni va `namoyish.sql` ni KT darsidan oldin ochib qo'ying.

---

## 1. Bugungi dars nima haqida

Payshanba kuni talabalar "Universitet" uchun ER-diagramma chizishdi: Fakultet, Guruh, Talaba, Fan, Baho. Bugun shu chizma haqiqiy bazaga aylanadi.

| Savol | Javob | Darsda qayerda |
|---|---|---|
| Diagrammadagi to'rtburchak bazada nima bo'ladi? | Jadval: `CREATE TABLE` | sl. 4–6, 9–10 |
| Noto'g'ri ma'lumotni kim to'xtatadi? | Cheklovlar: PK, FK, NOT NULL, UNIQUE, CHECK | sl. 7, 12–14 |
| Ma'lumot qanday qo'shiladi, o'zgaradi, o'chadi? | INSERT, UPDATE, DELETE; tuzilmani — ALTER | sl. 11, 15–18 |

Vaqtingiz juda kam bo'lsa, mana shu beshta narsani biling — darsni o'tasiz:
1. `CREATE TABLE` jadval yaratadi. Har ustunning nomi va turi bor: son (INT), matn (VARCHAR), sana (DATE).
2. PRIMARY KEY — qatorning "pasport raqami": bo'sh bo'lmaydi, takrorlanmaydi. FOREIGN KEY (`REFERENCES`) — boshqa jadvaldagi bor qatorga ishora: yo'q guruhga talaba yozib bo'lmaydi.
3. NOT NULL — bo'sh qoldirib bo'lmaydi, UNIQUE — takrorlanmaydi, CHECK — shart (ball 0–100), DEFAULT — qiymat yozilmasa qo'yiladigan qiymat.
4. INSERT qo'shadi, UPDATE o'zgartiradi, DELETE o'chiradi. UPDATE va DELETE doim WHERE bilan, aks holda hamma qatorga tegadi. ALTER TABLE ma'lumotni emas, jadval tuzilishini (ustunlarni) o'zgartiradi.
5. Yaratish va kiritish — avval ota (fakultet), keyin bola (guruh). O'chirish — teskari tartibda.

---

## 2. SQL buyruqlari

SQL — bazaga gapiradigan til, buyruqlari inglizcha gapga o'xshaydi: `CREATE TABLE talaba` — "talaba jadvalini yarat", `DELETE FROM baho WHERE ball < 60` — "baho jadvalidan balli 60 dan pastlarini o'chir". Talabalarga ham shuni ayting: buyruqni o'qib, tarjima qilib ko'ring — yarmi tushunarli bo'ladi.

| Guruh | Buyruqlar | Nima bilan ishlaydi |
|---|---|---|
| DDL (Data Definition Language) | CREATE, ALTER, DROP | tuzilma: jadval, ustun |
| DML (Data Manipulation Language) | INSERT, UPDATE, DELETE | qatorlar |
| DQL (Data Query Language) | SELECT | o'qish (3-amaliy) |
| DCL | GRANT, REVOKE | huquqlar (5-amaliy) |
| TCL | BEGIN, COMMIT, ROLLBACK | tranzaksiyalar (5-amaliy) |

Ba'zi kitoblarda SELECT ham DML ichida beriladi — bu ham xato emas.

Uchta yozish qoidasi — talabalar shu yerda ko'p qoqiladi:
- Har buyruq nuqta-vergul (`;`) bilan tugaydi.
- Matn va sana — **bittalik** qo'shtirnoqda: `'Karimov'`, `'2006-03-15'`. Qo'sh qo'shtirnoq (`"..."`) matn emas, ustun yoki jadval nomi: `"Karimov"` yozilsa, PostgreSQL `column "Karimov" does not exist` deydi.
- Kalit so'zlarning katta-kichik harfi farq qilmaydi: `create table` = `CREATE TABLE`. Biz kalit so'zlarni katta, nomlarni kichik harf bilan yozamiz — o'qishga oson.

---

## 3. Jadval va ustun nomlari

Talabalar o'z variantida eng ko'p nomda adashadi. Qoida oddiy: **kichik lotin harflari, raqam va pastki chiziq** — `talaba`, `tugilgan_sana`, `buyurtma_id`.

- Apostrof bo'lmasin: `CREATE TABLE o'quvchi` → `unterminated quoted string at or near "'quvchi ..."`. To'g'risi: `oquvchi`.
- Bo'sh joy va chiziqcha bo'lmasin: `tugilgan sana`, `tugilgan-sana` — xato; `tugilgan_sana` — to'g'ri.
- Band so'zlar: `user`, `order`, `group`, `table` — `syntax error at or near "order"`. O'zbekcha nom bering: `buyurtma`, `guruh`.
- Katta harf: pgAdmin'da jadvalni sichqoncha bilan (Create → Table) `Talaba` deb yaratsa, pgAdmin uni qo'shtirnoq bilan saqlaydi. Keyin `SELECT * FROM talaba` → `relation "talaba" does not exist`. Shuning uchun jadvallarni oynadan emas, SQL bilan yaratamiz.

Yuqoridagi xatolarning hammasi PostgreSQL'da tekshirilgan.

---

## 4. Diagrammadan jadvalga

Qoidalar (sl. 5):
- Mohiyat → `CREATE TABLE`.
- Atribut → ustun va uning turi.
- Asosiy kalit → `PRIMARY KEY`.
- 1 : N aloqa → **"ko'p" tomondagi** jadvalga tashqi kalit ustuni. Bitta guruhda ko'p talaba — shuning uchun `guruh_id` talaba jadvaliga yoziladi, aksincha emas.
- M : N aloqa → alohida oraliq jadval. Talaba ko'p fan o'qiydi, fanni ko'p talaba o'qiydi — oraliq jadval `baho`. Kaliti ikki ustundan: `PRIMARY KEY (talaba_id, fan_id)`. Aloqaning o'z atributlari (ball, sana) shu jadvalga yoziladi.
- 1 : 1 aloqa (masalan, talaba — talabalik guvohnomasi) → tashqi kalit + `UNIQUE`. Bugun yo'q, so'rashsa — shu.

**Nega "ko'p" tomonga?** Talaba jadvalidagi `guruh_id` da har talabaning bitta qiymati bor. Teskarisi — guruh jadvaliga `talaba_id` qo'ysak, bitta guruh qatoriga 25 ta talabani sig'dirib bo'lmaydi.

**Nega bahoni talaba jadvalining ustuni qilmaymiz** (`mb_ball`, `kt_ball` ...)? Yangi fan qo'shilsa, jadvalni o'zgartirish kerak bo'ladi; talaba o'qimaydigan fanning ustuni bo'sh qoladi. Oraliq jadvalda har baho — bitta qator: fan qo'shilsa, faqat qator qo'shiladi. Bu 1-ma'ruzadagi normallashtirish.

---

## 5. Ustun turlari

| Tur | Qachon | Eslatma |
|---|---|---|
| INT | id, oddiy son | taxminan ±2 milliard |
| SMALLINT | kichik son: kurs, ball, kredit | −32768 … 32767 |
| NUMERIC(12,2) | pul, aniq kasr | 12 ta raqam, shundan 2 tasi verguldan keyin |
| VARCHAR(n) | matn, n belgigacha | uzunrog'i — xato |
| TEXT | uzun matn | uzunlik cheklanmaydi |
| DATE | sana | doim `'yil-oy-kun'` |
| TIMESTAMP | sana va vaqt | `'2026-12-12 14:10'` |
| BOOLEAN | ha / yo'q | `TRUE`, `FALSE` |
| SERIAL | avtomatik raqam | id uchun, INSERT'da yozilmaydi |

To'rt narsani alohida tushuntiring.

**Telefon — matn.** `+998901112233` da + bor, raqam 0 bilan boshlanishi mumkin, telefon bilan hisob qilinmaydi. Son turida + va boshidagi 0 yo'qoladi. Pasport seriyasi, pochta indeksi, karta raqami ham — matn.

**Pul — NUMERIC, FLOAT emas.** FLOAT ba'zi kasrlarni aniq saqlay olmaydi. Ko'rsatish mumkin (Query Tool'da):

```sql
SELECT 0.1::float + 0.2::float     AS float_natija,
       0.1::numeric + 0.2::numeric AS numeric_natija;
-- float_natija: 0.30000000000000004   numeric_natija: 0.3
```

**Sana — faqat `'yil-oy-kun'`.** `'15.03.2006'` har kompyuterda har xil ishlaydi. Sizning PostgreSQL'ingizda sana tartibi `DMY` (kun-oy-yil): u buni 15-mart deb oladi va xato bermaydi. AQSh sozlamasidagi kompyuterda (`MDY`) xuddi shu qator `date/time field value out of range` beradi, `'03.04.2006'` esa xatosiz 4-mart bo'lib yoziladi (sizda — 3-aprel). Shuning uchun darsda `'15.03.2006'` ni namoyish qilmang — sizda xato chiqmaydi. Shunchaki ayting: "Doim yil-oy-kun, shunda hamma joyda bir xil."

**SERIAL.** Haqiqiy loyihada id'ni baza o'zi beradi: `talaba_id SERIAL PRIMARY KEY`, INSERT'da id yozilmaydi. Darsda INT olib, id'ni qo'lda yozamiz — ekranda qaysi qator qaysi ekani ko'rinib tursin. Talaba SERIAL ishlatsa, bitta tuzoq bor: id'ni bir marta qo'lda yozib, keyingisida yozmasa — `duplicate key value violates unique constraint "..._pkey"`, `Key (id)=(1) already exists`. Hisoblagich qo'lda yozilgan qiymatni bilmaydi va 1 dan boshlaydi. Qoida: SERIAL bo'lsa, id umuman yozilmaydi. (Zamonaviy yozuvi — `INT GENERATED ALWAYS AS IDENTITY`, ma'nosi xuddi shu.)

---

## 6. Cheklovlar — bazaning qo'riqchilari

Cheklov — eshikdagi qo'riqchi: noto'g'ri ma'lumot bazaga umuman kirmaydi. Excel'ga 120 ball yozsangiz — yozildi; bazada — xato.

| Cheklov | Hayotdagi o'xshashi | Darsdagi misol |
|---|---|---|
| PRIMARY KEY | pasport raqami | `talaba_id` |
| FOREIGN KEY | "faqat ro'yxatdagi guruhlar" | `talaba.guruh_id` → `guruh` |
| NOT NULL | anketadagi yulduzcha (*) — majburiy maydon | `familiya` |
| UNIQUE | bitta telefon — bitta odamniki | `telefon` |
| CHECK | qoida: "ball 0 dan 100 gacha" | `ball` |
| DEFAULT | blankada oldindan yozilgan qiymat | `sana` — bugun, `kredit` — 6 |

**NULL** — "qiymat yo'q", nol ham, bo'sh matn ham emas. Uchta nozik joy (so'rashsa):
- UNIQUE ustunda bir nechta NULL bo'lishi mumkin: telefoni yo'q ikki talaba — xato emas.
- CHECK NULL'ni o'tkazib yuboradi ("qiymat yo'q — shart buzilmadi"). Shuning uchun `ball` da NOT NULL ham bor.
- Tashqi kalit NULL bo'lishi mumkin ("hali guruhga biriktirilmagan"). Bizda `guruh_id ... NOT NULL` — har talaba qaysidir guruhda.

**Cheklov nomlari.** PostgreSQL har cheklovga o'zi nom beradi va xato xabarida shu nom chiqadi:

| Nom | Cheklov | Misol |
|---|---|---|
| `jadval_pkey` | PRIMARY KEY | `baho_pkey` |
| `jadval_ustun_key` | UNIQUE | `talaba_telefon_key` |
| `jadval_ustun_fkey` | FOREIGN KEY | `talaba_guruh_id_fkey` |
| `jadval_ustun_check` | CHECK | `baho_ball_check` |

Nomni o'zingiz ham berishingiz mumkin — xato o'qishga osonroq bo'ladi:

```sql
ball SMALLINT NOT NULL CONSTRAINT ball_0_100 CHECK (ball BETWEEN 0 AND 100)
-- ERROR: new row for relation "baho" violates check constraint "ball_0_100"
```

**Ikki xil yozuv.** Cheklovni ustun yonida ham, jadval oxirida ham yozish mumkin:

```sql
guruh_id INT NOT NULL REFERENCES guruh (guruh_id)     -- ustun yonida
FOREIGN KEY (guruh_id) REFERENCES guruh (guruh_id)    -- jadval oxirida
```

Ikki ustunli kalit faqat oxirida yoziladi: `PRIMARY KEY (talaba_id, fan_id)`. MySQL'dagi talabalarga — faqat ikkinchi yozuv (9-bo'limga qarang).

---

## 7. Namoyish — har blok nega shunday

Umumiy qoida: blokni belgilaysiz → **F5**. Hech narsa belgilanmasa, F5 oynadagi **hamma** matnni bajaradi. pgAdmin 9 da yana bir qulaylik bor: **Alt+F5** — kursor turgan bitta buyruqni bajaradi, belgilash shart emas. "Qo'riqchilar" blokida juda qo'l keladi.

**0. Baza.** Databases → Create → Database. Nomi kichik harf bilan, familiya qo'shib: `karimov_univer`. Nega alohida baza? Har loyiha o'z bazasida — jadval nomlari to'qnashmaydi. Query Tool'ni aynan shu baza ustida oching: yorlig'ida baza nomi ko'rinadi (`karimov_univer/postgres@...`). Talaba jadvalni boshqa bazada (masalan, `postgres` da) yaratib qo'ysa, keyin uni topa olmaydi — `relation does not exist`.

**1-blok — ota jadvallar.** Avval fakultet, keyin guruh. Teskari tartibda `relation "fakultet" does not exist` chiqadi: guruh hali yo'q jadvalga ishora qilyapti. Messages oynasida `CREATE TABLE` va `Query returned successfully` — hammasi joyida. Chapdagi daraxtda ko'rinmasa — Tables → o'ng tugma → Refresh. Bu darsda eng ko'p beriladigan savol bo'ladi.

`kurs SMALLINT NOT NULL CHECK (kurs BETWEEN 1 AND 4)` — bakalavriatda 4 kurs. BETWEEN chegaralarni ham oladi: 1 va 4 ham mumkin.

**2-blok — talaba, fan, baho.** Uch joyga to'xtaling:
- `telefon VARCHAR(13) UNIQUE` — `+998901112233` roppa-rosa 13 belgi.
- `kredit ... DEFAULT 6` — fan qo'shilganda kredit yozilmasa, 6 qo'yiladi.
- `baho`: `PRIMARY KEY (talaba_id, fan_id)` — bitta talaba bitta fandan bitta baho oladi. `ON DELETE CASCADE` — talaba o'chirilsa, baholari ham o'chadi (7-blokda ko'rinadi). `fan_id` da CASCADE yo'q: bahosi bor fanni o'chirib bo'lmaydi.

**3-blok — INSERT.** Tartib: fakultet → guruh → talaba → fan → baho.
- Ustunlar ro'yxatini yozish odati: `INSERT INTO talaba (talaba_id, familiya, ...) VALUES (...)`. Ro'yxatsiz ham bo'ladi, lekin unda qiymatlar jadvaldagi ustunlar tartibida va to'liq bo'lishi kerak; ALTER'dan keyin bunday INSERT buziladi.
- Bitta INSERT bilan bir nechta qator: qavslar vergul bilan, oxirida nuqta-vergul.
- `'G''ulomov'` — ikki apostrof matn ichida bitta apostrof bo'ladi. Ekranda `G'ulomov` chiqadi.
- `NULL` qo'shtirnoqsiz yoziladi. `'NULL'` — bu to'rt harfli matn.
- `INSERT INTO fan (fan_id, nomi) VALUES (3, 'Oliy matematika');` → `SELECT * FROM fan;` → kredit 6.
- `INSERT INTO baho (talaba_id, fan_id, ball) VALUES (4, 1, 77);` → sana — bugungi kun (darsda 2026-12-12, kechqurungi sinovda 2026-12-11).
- pgAdmin bir nechta SELECT'ni birga bajarsa, Data Output'da faqat oxirgisining natijasi ko'rinadi. SELECT'larni bittadan bajaring.

Kutilgan natija: talaba — 5 qator (Yusupovaning telefoni `[null]`), fan — 3 qator (kredit 6, 5, 6), baho — 7 qator.

**4-blok — qo'riqchilar.** Darsning eng muhim joyi. Har buyruqdan oldin chatga savol bering: "Nima bo'ladi?" Javoblarni kutib, keyin bajaring. Beshta xato, oltinchisi — to'g'ri buyruq. Xatolarning aniq matni — sl. 12 va `yoriqnoma.pdf`.
- Har buyruqda faqat **bitta** qoida buziladi — ataylab shunday tuzilgan, xabarlar aralashmasin. Masalan, 2-xatoda `talaba_id` 6 — bunday talaba yo'q, PK xato bermaydi, faqat telefon takrorlanadi.
- Blokni butunlay belgilab F5 bossangiz, birinchi xatoda hammasi to'xtaydi: qolgan to'rttasi ko'rinmaydi, to'g'ri INSERT ham bajarilmaydi. Faqat bittadan.
- Xatodan keyin baza buzilmaydi, keyingi buyruq odatdagidek ishlaydi (pgAdmin'da Auto commit yoqilgan — bu standart sozlama).

**5-blok — ALTER TABLE.**
- `ADD COLUMN email` — eski qatorlarda email NULL bo'ladi. Shuning uchun to'ldirilgan jadvalga NOT NULL ustun qo'shib bo'lmaydi: `column "email" of relation "talaba" contains null values`. Yo'li: `ADD COLUMN email VARCHAR(60) NOT NULL DEFAULT 'yoq'` — eski qatorlarga DEFAULT yoziladi.
- `ALTER COLUMN telefon TYPE VARCHAR(20)` — kengaytirish xavfsiz. Qisqartirish (`VARCHAR(5)`) — `value too long for type character varying(5)`.
- `DROP COLUMN` ustundagi hamma ma'lumot bilan ketadi, qaytmaydi.
- Jadval nomini o'zgartirishni `sinov` jadvalida ko'rsatamiz — asosiy jadvallar buzilmasin.

**6-blok — UPDATE, DELETE.**
- `SET ball = ball + 5` — eski qiymatga qo'shish: o'ng tomon eski qiymat bilan hisoblanadi.
- Messages'da `UPDATE 1`, `DELETE 1` — nechta qatorga tegdi. `UPDATE 0` chiqsa — WHERE hech qaysi qatorga mos kelmadi; bu xato emas.
- Yaxshi odat, talabalarga ham ayting: avval xuddi shu WHERE bilan SELECT qilib, qaysi qatorlar ekanini ko'ring, keyin `SELECT *` ni UPDATE yoki DELETE ga almashtiring.
- WHERE'siz buyruqni darsda bajarmang. Tasodifan bajarilsa — B reja (12-bo'lim), 2–3 daqiqa.
- `SELECT * FROM baho;` — 6 qator, o'zgargan qator `(3, 3, 70)` oxiriga tushadi. ORDER BY yozilmasa, tartib kafolatlanmaydi — dushanba kuni ko'ramiz.

**7-blok — bog'langan ma'lumot.**
- `DELETE FROM guruh WHERE guruh_id = 3;` → xato: 3-guruhda Yusupova o'qiydi. ON DELETE yozilmagan tashqi kalit: "bolasi bor otani o'chirma".
- Yusupovani o'chiramiz — baho jadvalidagi uning qatori ham o'chadi (CASCADE). Oldin va keyin `SELECT * FROM baho WHERE talaba_id = 4;` — avval 1 qator, keyin 0.
- Endi guruh bo'sh — `DELETE 1`.

Qaysi biri qachon kerak: talaba o'chsa, uning baholari kerak emas — CASCADE. Guruh o'chsa, talabalar o'chib ketmasin — xato bergani yaxshi. O'qituvchi ishdan ketsa, fan qoladi, o'qituvchisi bo'sh — SET NULL.

**8-blok — DROP.** `DROP TABLE guruh;` → `cannot drop table guruh because other objects depend on it`, HINT: `Use DROP ... CASCADE`.

Ehtiyot bo'ling: `DROP TABLE guruh CASCADE` talaba jadvalini o'chirmaydi — faqat bog'lanishni (`talaba_guruh_id_fkey`) olib tashlaydi. Talaba qoladi, lekin endi guruh tekshirilmaydi. To'g'ri tartib: baho → talaba → fan → guruh → fakultet. Darsda bajarmang — jadvallar 3-amaliyda kerak bo'ladi.

---

## 8. Xato xabarini o'qish

pgAdmin'da xato Messages oynasida chiqadi:

```
ERROR:  insert or update on table "talaba" violates foreign key constraint "talaba_guruh_id_fkey"
DETAIL:  Key (guruh_id)=(99) is not present in table "guruh".
SQL state: 23503
```

- **ERROR** — nima buzildi: jadval va cheklov nomi.
- **DETAIL** — qaysi qiymat aybdor.
- **HINT** — maslahat (har doim chiqmaydi).
- **LINE** va `^` — sintaksis xatolarida qator va joy. Xato ko'pincha `^` dan **oldingi** joyda: tushib qolgan vergul, yopilmagan qavs yoki qo'shtirnoq. Masalan, `familiya VARCHAR(40) NOT NULL` dan keyin vergul unutilsa, xabar keyingi qatorni ko'rsatadi: `syntax error at or near "ism"`. Oxirgi ustundan keyin ortiqcha vergul qo'yilsa — `syntax error at or near ")"`.

Eng ko'p uchraydigan SQL state kodlari:

| Kod | Ma'nosi |
|---|---|
| 42601 | sintaksis: vergul, qavs, qo'shtirnoq, band so'z |
| 42P01 | jadval yo'q (`relation ... does not exist`) |
| 42703 | ustun yo'q (`column ... does not exist`) — ko'pincha qo'sh qo'shtirnoqdagi matn |
| 42P07 | jadval allaqachon bor |
| 23502 | NOT NULL |
| 23505 | UNIQUE yoki PRIMARY KEY takrori |
| 23514 | CHECK |
| 23503 | FOREIGN KEY |
| 22001 | matn VARCHAR uzunligidan oshdi |
| 2BP01 | DROP: boshqa obyektlar bog'langan |

**Ruscha xabarlar.** Sizning PostgreSQL'ingizda xabarlar inglizcha (o'rnatishda English_United Kingdom tanlangan). Ruscha Windows'da o'rnatgan talabalarda xabar ruscha chiqishi mumkin. Kalit so'zlar:

| Ruscha | Inglizcha | Ma'nosi |
|---|---|---|
| ОШИБКА / ПОДРОБНОСТИ / ПОДСКАЗКА | ERROR / DETAIL / HINT | xato / tafsilot / maslahat |
| ошибка синтаксиса (примерное положение: ...) | syntax error at or near | sintaksis |
| нарушает ограничение NOT NULL | violates not-null constraint | NOT NULL |
| повторяющееся значение ключа нарушает ограничение уникальности | duplicate key value violates unique constraint | UNIQUE yoki PK |
| нарушает ограничение-проверку | violates check constraint | CHECK |
| нарушает ограничение внешнего ключа | violates foreign key constraint | FOREIGN KEY |
| отношение "..." не существует | relation "..." does not exist | jadval yo'q |

---

## 9. pgAdmin, MySQL, DBeaver, onecompiler — farqlar

**pgAdmin (sizda 9.19)**
- F5 — belgilangan matnni bajaradi (belgilanmasa — hammasini). Alt+F5 — kursor turgan buyruqni.
- Bir martada yuborilgan buyruqlar — bitta paket: bittasi xato bo'lsa, oldingilari ham bekor bo'ladi, jadvallar yaratilmay qoladi. "Hammasini birdan bajardim, hech narsa yo'q" degan talabaga — shu javob.
- Data Output — faqat oxirgi SELECT natijasi. Messages — xabarlar va nechta qatorga tegilgani.
- NULL `[null]` bo'lib ko'rinadi.
- Chapdagi daraxt o'zi yangilanmaydi — Refresh.
- Auto commit yoqilgan (standart). Kimdir uni o'chirib qo'ygan bo'lsa, xatodan keyin har buyruq `current transaction is aborted, commands ignored until end of transaction block` beradi — Rollback tugmasi yoki `ROLLBACK;` buyrug'i.
- Jadvalni sichqoncha bilan ochsa, o'ngdagi **SQL** yorlig'ida pgAdmin yozgan `CREATE TABLE` ko'rinadi — talabalarga o'z kodini solishtirish uchun foydali.
- ERD: baza → o'ng tugma → **ERD For Database** (pgAdmin 9 da bor).

**MySQL (Workbench).** Topshiriqni MySQL'da qilish mumkin, farqlari:

| PostgreSQL | MySQL 8 |
|---|---|
| `SERIAL` | `INT AUTO_INCREMENT` |
| `ALTER COLUMN telefon TYPE VARCHAR(20)` | `MODIFY COLUMN telefon VARCHAR(20)` |
| `guruh_id INT REFERENCES guruh (guruh_id)` — ustun yonida | MySQL buni xatosiz qabul qiladi-yu, **bog'lanish yaratmaydi**. Faqat alohida qatorda: `FOREIGN KEY (guruh_id) REFERENCES guruh (guruh_id)` |
| CHECK | 8.0.16 dan ishlaydi; eskisida jimgina e'tiborsiz |
| `"Karimov"` — ustun nomi | `"Karimov"` — matn sifatida o'tadi |
| F5 | Ctrl+Shift+Enter — hammasi yoki belgilangani, Ctrl+Enter — kursor turgan buyruq |

MySQL xabarlari (skrinshotlarni tekshirganda kerak bo'ladi):

| Cheklov | MySQL xabari |
|---|---|
| NOT NULL | `Error Code: 1048. Column 'familiya' cannot be null` |
| UNIQUE / PK | `Error Code: 1062. Duplicate entry '...' for key '...'` |
| CHECK | `Error Code: 3819. Check constraint 'baho_chk_1' is violated.` |
| FK (INSERT) | `Error Code: 1452. Cannot add or update a child row: a foreign key constraint fails` |
| FK (otani o'chirish) | `Error Code: 1451. Cannot delete or update a parent row: a foreign key constraint fails` |

Workbench'da "Safe Updates" yoqilgan bo'ladi: kalit bo'lmagan ustun bo'yicha UPDATE/DELETE (masalan, `DELETE FROM baho WHERE ball < 60;`) `Error Code: 1175. You are using safe update mode` beradi. Yo'li: `SET SQL_SAFE_UPDATES = 0;` yoki Edit → Preferences → SQL Editor → Safe Updates belgisini olib, qayta ulanish.

**DBeaver.** Ctrl+Enter — kursor turgan buyruq, Alt+X — butun skript. ERD — jadval yoki sxemani ochib, ER Diagram yorlig'i.

**onecompiler.com/postgresql.** O'rnatish shart emas, lekin har "Run" skriptni boshidan bajaradi — oldingi Run'dagi jadvallar qolmaydi. Xatoni ko'rsatish uchun xato buyruq skript oxiriga qo'shiladi. pgAdmin daraxti va ERD bo'lmaydi — topshiriqda daraxt o'rniga shu so'rov natijasi, ERD o'rniga 1-amaliydagi diagramma qabul qilinadi (`topshiriq.md` da yozilgan):

```sql
SELECT table_name FROM information_schema.tables WHERE table_schema = 'public';
```

---

## 10. Mustaqil ish va topshiriq

Mustaqil ishda (sl. 19) talaba ikkita jadval yozadi: ota va unga bog'langan bola. Ko'p uchraydigan holatlar:
- Variant raqamini bilmaydi — `topshiriq.md` dagi jadval (jurnal raqami; 30 dan katta bo'lsa, 30 ayriladi).
- 1-amaliyda diagramma chizmagan — "Hozir ikkita mohiyat toping: kim yoki nima, va unga tegishli narsa. Mijoz — Buyurtma, Kitobxon — Berilish."

Talaba "qaysi jadvallar bo'ladi?" desa, namuna (oraliq M:N jadval — qalin):

| № | Mavzu | Jadvallar |
|---|---|---|
| 1 | Sug'urta kompaniyasi | mijoz, agent, sugurta_turi, polis, tolov |
| 2 | Mehmonxona | mehmon, xona_turi, xona, **bron** (mehmon ↔ xona), xizmat |
| 14 | Sayohat agentligi | mijoz, menejer, tur, mehmonxona, **shartnoma** (mijoz ↔ tur) |
| 18 | Kutubxona | kitobxon, kitob, muallif, **kitob_muallif**, berilish |
| 19 | Avtomobil ijarasi | mijoz, model, avtomobil, **ijara** (mijoz ↔ avtomobil), tolov |
| 23 | Pullik klinika | bemor, mutaxassislik, shifokor, **qabul** (bemor ↔ shifokor), xizmat |
| 26 | Onlayn do'kon | mijoz, kategoriya, mahsulot, buyurtma, **buyurtma_tarkibi** (buyurtma ↔ mahsulot, soni) |

**Tekshirish** (muddat — dushanba 12:00, dars — 14:10). Nimaga qarash kerak:
1. Skript ishlaydimi. Shubhali bo'lsa, pgAdmin'da yangi bazada bajarib ko'ring — 1–2 daqiqa.
2. Jadvallar o'z variantidanmi. Namoyishdagi `fakultet / guruh / talaba` ni ko'chirib qo'yganlar ko'p bo'ladi. 10-variant ("Talabalar uchun fakultetlarni aniqlash") bundan mustasno, lekin uning ma'lumotlari ham o'ziniki bo'lishi kerak.
3. FK bormi, M:N oraliq jadval bormi, cheklovlarning yonida izoh bormi.
4. Skrinshotdagi `SELECT` natijasi `.sql` fayldagi INSERT'larga mos keladimi. Mos kelmasa — skript boshqa joyda yozilgan.
5. Skrinshotlarda baza nomida familiya bormi.

Ko'chirma belgilari: ikki faylda bir xil ismlar, telefonlar va izohlar; namoyishdagi Karimov, Rahimova, `+998901112233` o'zgarmagan holda; skrinshotsiz, faqat matnli hisobot.

LMS'ga topshiriq hali joylanmagan (matni — `topshiriq.md`). Ruxsat bersangiz, joriy hafta bo'limiga joylanadi.

---

## 11. Talabalar beradigan savollar va javoblar

**"Nega id'ni o'zimiz yozyapmiz?"** — Darsda qaysi qator qaysi ekani ko'rinib tursin. Hayotda SERIAL ishlatiladi, id'ni baza o'zi beradi (5-bo'lim).

**"Familiya 40 belgidan uzun bo'lsa-chi?"** — `value too long for type character varying(40)`. ALTER bilan kengaytiramiz: `ALTER TABLE talaba ALTER COLUMN familiya TYPE VARCHAR(60);`

**"VARCHAR bilan TEXT farqi?"** — PostgreSQL'da tezlikda farq yo'q. VARCHAR(n) uzunlikni qo'shimcha tekshiradi.

**"Ikki talabaning telefoni yo'q (NULL) — UNIQUE buziladimi?"** — Yo'q, NULL'lar takror hisoblanmaydi.

**"DELETE bilan DROP farqi?"** — DELETE qatorlarni o'chiradi, jadval bo'sh holda qoladi. DROP jadvalning o'zini o'chiradi. (TRUNCATE — hamma qatorni bir zumda o'chiradi, WHERE'siz.)

**"ALTER bilan UPDATE farqi?"** — ALTER — tuzilma (ustunlar), UPDATE — ma'lumot (qatorlar). Testda ko'p chalkashtirishadi.

**"O'chirilgan ma'lumotni qaytarsa bo'ladimi?"** — Yo'q. Shuning uchun skript faylda saqlanadi va bazadan zaxira nusxa olinadi (5-amaliy).

**"Ustunlar tartibini o'zgartirsa bo'ladimi?"** — PostgreSQL'da faqat jadvalni qayta yaratib. Kerak ham emas: SELECT'da ustunlarni xohlagan tartibda chiqarish mumkin.

**"Jadvalni sichqoncha bilan yaratsa bo'ladimi?"** — Bo'ladi (Create → Table), lekin biz SQL o'rganyapmiz, topshiriqda `.sql` fayl kerak. Nomni kichik harf bilan yozsin (3-bo'lim).

**"Xatodan keyin baza buzildimi?"** — Yo'q. Xato buyruq bajarilmaydi, qolgani joyida.

**"CASCADE xavflimi?"** — Ha, ehtiyotkorlik bilan qo'yiladi. Baholar uchun qulay; guruh uchun xavfli — bitta DELETE butun guruh talabalarini o'chirib yuboradi.

**"MySQL'da qilsam bo'ladimi?"** — Ha, farqlari 9-bo'limda. Eng muhimi — tashqi kalitni alohida `FOREIGN KEY (...) REFERENCES ...` qatorida yozish.

**"Excel'dan farqi nima?"** — Baza noto'g'ri ma'lumotni kiritmaydi (cheklovlar), jadvallar bir-biriga bog'langan, bir vaqtda ko'p odam ishlaydi va millionlab qatorni ko'taradi.

Javobini bilmagan savolga: "Yaxshi savol, hozir sinab ko'ramiz" — va Query Tool'da sinab ko'ring. Bu eng yaxshi javob. Yoki: "Aniq javobni dushanba kuni aytaman, eslatib qo'ying."

---

## 12. Biror narsa ishlamay qolsa

- **pgAdmin serverga ulanmasa** ("connection failed"): Win+R → `services.msc` → `postgresql-x64-19` → Start. Parol — PostgreSQL'ni o'rnatishda bergan parolingiz.
- **Namoyish chalkashib ketsa** — B reja: `DROP TABLE IF EXISTS baho, talaba, fan, guruh, fakultet CASCADE;`, keyin 1-blokdan qayta, 2–3 daqiqa. Yoki `sinov_univer` bazasidagi tayyor natijani ko'rsating.
- **pgAdmin qotib qolsa** — yopib, qayta oching. Bo'lmasa — onecompiler.com/postgresql ga `namoyish.sql` dan bloklarni qo'yib davom eting (u yerda har safar boshidan bajariladi).
- **Talabalarda MBBT yo'q** — onecompiler. Mustaqil ishni ham shu yerda qilishsin.
- **Vaqt yetmasa** — sl. 4–6 ni qisqartiring, ALTER blokidan ikkita buyruq ko'rsating, 8-blokni og'zaki aytib o'ting. Qo'riqchilar blokini qisqartirmang.
- **Ekran ulashish ishlamasa** — slaydlar bilan davom eting: sl. 9–17 da hamma kod va kutilgan natija bor.

---

## Lug'at: o'zbekcha — inglizcha — ruscha

| O'zbekcha | Inglizcha | Ruscha |
|---|---|---|
| ma'lumotlar bazasini boshqarish tizimi (MBBT) | DBMS | СУБД |
| jadval | table | таблица |
| ustun | column | столбец |
| qator, yozuv | row, record | строка, запись |
| ma'lumot turi | data type | тип данных |
| asosiy kalit | primary key | первичный ключ |
| tashqi kalit | foreign key | внешний ключ |
| tarkibiy kalit | composite key | составной ключ |
| oraliq jadval | junction table | связующая таблица |
| cheklov | constraint | ограничение |
| bo'sh qiymat | NULL | NULL, пустое значение |
| standart qiymat | default value | значение по умолчанию |
| yagonalik | unique | уникальность |
| bog'lanish yaxlitligi | referential integrity | ссылочная целостность |
| kaskadli o'chirish | cascade delete | каскадное удаление |
| ma'lumotlarni aniqlash tili | DDL | язык определения данных |
| ma'lumotlarni boshqarish tili | DML | язык манипулирования данными |
| so'rov | query | запрос |
| tranzaksiya | transaction | транзакция |
| sxema | schema | схема |
