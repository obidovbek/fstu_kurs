# MB 4-amaliy — JOIN, ichki so'rovlar, VIEW va indeks (Universitet bazasida)

**Qachon:** seshanba, 15.12.2026, 14:10–15:10 (Toshkent vaqti) · BBB: https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23048 (kurs 19).
**Guruhlar:** D8-25 AX, D6-25 DI, D4-25 KI, D2-25 SI, D1-25 ATT, D1A-25 ATT, 2OTD2A-25 SI, 2OTD8A-25 AX, D4A-25 KI
**Materiallar (shu papkada):** `slaydlar.pdf` (43 ta, BBB'ga yuklanadi), `slaydlar.pptx` (tahrirlash uchun), `namoyish.sql` (1–7-bloklar, har so'rov ostida natija va slayd raqami), `pgadmin.md` (xuddi shu so'rovlar, natijasi jadval ko'rinishida — kechqurun ketma-ket bajarib chiqish uchun), `yoriqnoma.pdf` (dars paytida yoningizda), `topshiriq.md` (uy vazifasi), `tayyorgarlik.md` (nazariya, o'zingiz uchun).
**Dasturdan:** A5 — JOIN (INNER, LEFT, RIGHT, FULL), ichki so'rovlar; A6 — VIEW, indeks, so'rov rejasi (EXPLAIN).

## Kechagi darsdan davomi

- **Baza o'sha — kechagi `familiya_univer2`:** fakultet, guruh, talaba, fan, baho. Bugun 2-blok bilan ikkita qator qo'shiladi: yangi fan **Dasturlash asoslari** (imtihoni hali bo'lmagan) va boshqa OTMdan ko'chib kelgan **Usmonov Jahongir** (SI-25, bahosi hali yo'q). Ikkalasi LEFT JOIN uchun kerak: jufti yo'q qatorlar.
- **Kechagi muammodan boshlaymiz:** natijada raqamlar edi (`talaba_id = 8`, `fan_id = 1`). Bugun — ism va fan nomi.
- **Har misol ikki slaydda (A va B)** — kechagidek. A: 1) ma'lumot — kerakli jadvallar, kerakli qatorlar sariq; 2) kerakli natija; 3) "Qanday yozamiz?" — bo'sh. B: xuddi shu, so'rov va izoh bilan.
- **Murakkab joyda misol ko'proq:** INNER JOIN — 6 misol va 4 ta ataylab xato, LEFT JOIN — 4 misol va 2 ta tuzoq (COUNT, WHERE), ichki so'rov — 3 misol va "bitta savol — uch yechim".
- **Oxirida katta jadval:** 1 000 000 qator, indekssiz va indeks bilan qidiruv — EXPLAIN ANALYZE'da farq yuzlab marta.
- **LeetCode darsda yo'q** — uyga, xohlovchilarga (sl. 43).

Dars oxirida talaba uchta narsani qila olsin:
1. Ikki-uch jadvalni `JOIN … ON` bilan ulaydi (FK = PK), qisqa nom (alias) ishlatadi, "ambiguous" xatosini tuzatadi.
2. `LEFT JOIN` bilan jufti yo'qlarni topadi (`IS NULL`), `COUNT(*)` va `COUNT(ustun)` farqini biladi.
3. Ichki so'rov yozadi (`> (SELECT AVG …)`, `IN (SELECT …)`), VIEW yaratadi, indeksdan oldin va keyin `EXPLAIN ANALYZE` ni solishtiradi.

Eng muhim joylar: JOIN qanday ishlaydi (sl. 4), uch jadval (sl. 8–9), LEFT JOIN (sl. 19–23), ichki so'rov (sl. 29–30), indeks (sl. 38–39).

Shu kuni 15:20 da KT 3-amaliy (kurs 22) — oraliqda 10 daqiqa. pgAdmin'ni yopib, Packet Tracer'ni oldindan ochib qo'ying.

---

## A va B slaydlar bilan qanday ishlanadi

1. **A slayd.** Sarlavhadagi savolni o'qing. "1. Ma'lumot"ga ishora qiling: "Sariq — ulanadigan ustunlar yoki kerakli qatorlar." "2. Kerakli natija": "Mana shu chiqishi kerak. Qaysi jadvallar kerak? Nechta JOIN?"
2. **Kuting.** Chatga yozdiriladigan joylar — 6 ta (rejada "chatga"), har biri 30–40 soniya. Qolganlarida 10 soniya jim turing va B'ga o'ting.
3. **B slayd.** So'rovni band-band o'qing: FROM — birinchi jadval, JOIN — qaysi jadval qo'shiladi, ON — qaysi ustunlar bo'yicha juftlanadi (ko'k). Chatdagi birinchi to'g'ri javob egasini ismi bilan ayting.

**pgAdmin'ga 7 marta o'tasiz:** sl. 2 (2-blok), sl. 7 (ambiguous), sl. 18 (39 qator), sl. 20 (JOIN 12 → LEFT JOIN 13), sl. 30 (ichki so'rov), sl. 34–35 (VIEW va UPDATE), sl. 36–40 (katta jadval va indeks — eng uzuni, 8–10 daqiqa). Qolgan natijalar slaydda — pgAdmin'dagi bilan aynan bir xil (hammasi PostgreSQL'da tekshirilgan). Vaqt ortsa, istalgan B slayddagi so'rovni `namoyish.sql` dan olib bajaring — har so'rov ostida slayd raqami bor.

---

## Bugun kechqurun (darsdan oldin)

1. **Sinov bazasida mashq qiling, darsdagisiga tegmang.** pgAdmin → Databases → Create → Database → `karimov_sinov4` → Save → Tools → Query Tool.
2. `namoyish.sql` ning 1-blokini bajaring (`INSERT 0 24`), keyin 2-blokni (`INSERT 0 1`). Tekshirish → `3 | 3 | 13 | 4 | 24`.
3. **3–7-bloklarni bittadan bajaring** (25 daqiqa): so'rovni belgilang → F5, natijani izohdagi bilan solishtiring (`pgadmin.md` da natijalar jadval ko'rinishida). "XATO" deb yozilganlari ataylab xato beradi.
4. 7-blokda: `INSERT … generate_series` 3–10 soniya oladi. EXPLAIN ANALYZE'dagi **Execution Time** ni ikkala holatda yozib qo'ying (masalan, 70 ms va 0.1 ms) — darsda "menda shuncha chiqdi" deysiz. Sizdagi vaqt slayddagidan farq qiladi, bu normal.
5. Tugagach sinov bazasini o'chiring: Databases → `karimov_sinov4` → o'ng tugma → **Delete**. (Agar "database is being accessed by other users" desa — avval Query Tool oynasini yoping.)
6. **`karimov_univer2` ni tekshiring:** Query Tool → `SELECT COUNT(*) FROM talaba;` → **12**. 2-blokni darsda talabalar bilan birga bajarasiz. Agar `relation "talaba" does not exist` chiqsa — kecha jadvallar o'chirilgan: hozir 1-blokni bajaring (2-blokni emas!).
7. `slaydlar.pdf` ni bir marta varaqlang (15 daqiqa). Nazariyani yangilash kerak bo'lsa — `tayyorgarlik.md`.

## Darsdan 15 daqiqa oldin

- BBB'ga kiring, `slaydlar.pdf` ni (**4-amaliy**) yuklang, yozib olishni yoqing.
- pgAdmin ochiq: `karimov_univer2` → **Tools → Query Tool**, shrift 16 (Ctrl + sichqoncha g'ildiragi). `namoyish.sql` Bloknotda.
- 2-blok (200 belgi) nusxalashga tayyor. 1-blokni (≈3 000 belgi, kecha bo'lmaganlar uchun) oldindan **Umumiy qaydlar** (Shared notes) ga joylab qo'ying.
- 7-blokdagi `CREATE TABLE abituriyent … ANALYZE abituriyent;` ham Bloknotda, nusxalashga tayyor (630 belgi).
- So'rovnomalar uchun **Polling → A/B/C/D** shabloni (4 marta kerak bo'ladi).

---

## Vaqt rejasi (60 daqiqa)

| Vaqt | Slayd | Nima qilinadi |
|---|---|---|
| 0–6 | 1–4 | Kirish, 2-blok (hamma bilan), kechagi muammo, JOIN qanday ishlaydi |
| 6–12 | 5–9 | Guruh nomi bilan ro'yxat, alias va xatolar (pgAdmin), qarzdorlar (chatga) |
| 12–19 | 10–18 | Ergasheva, eng qiyin fan, guruh reytingi (chatga), fakultet, so'rovnoma 1, 39 qator (pgAdmin) |
| 19–31 | 19–28 | LEFT JOIN: Usmonov (pgAdmin), ichida nima bor, bahosi yo'qlar (chatga), imtihoni bo'lmagan fan (chatga), WHERE tuzog'i, JOIN turlari, so'rovnoma 2 |
| 31–39 | 29–33 | Ichki so'rov: o'rtachadan yuqori (chatga, pgAdmin), qarzdorlar telefoni (IN), uch yechim va EXISTS |
| 39–44 | 34–35 | VIEW: jurnal (pgAdmin), Hamidov qayta topshirdi |
| 44–55 | 36–40 | Indeks: 1 000 000 qator (pgAdmin), so'rovnoma 3, EXPLAIN indekssiz va indeks bilan, narxi |
| 55–60 | 41–43 | Tipik xatolar, so'rovnoma 4, xulosa va uyga |

So'rovnoma javoblari: sl. 17 — **B**, sl. 28 — **B**, sl. 37 — **D**, sl. 42 — **B**.

---

## 0–6 · Kirish va baza (sl. 1–4)

- **sl. 1:** "Kecha qarzdorlarni topdik. Natija shunday edi: `talaba_id = 8`, `fan_id = 1`. Shu ro'yxatni dekanatga bersak, birinchi savol — 8 kim? Bugun natijada ism va fan nomi bo'ladi — o'ngdagi so'rov. Oxirida million qatorli jadvalda qidiruv." "Dars yozib olinmoqda."
- **sl. 2:** ekranni ulashing. `karimov_univer2` → Query Tool. 2-blokni chatga tashlang: "Ikkita yangi qator: yangi fan va ko'chib kelgan talaba. Nusxalang, F5 → pastda `INSERT 0 1`. Keyin `SELECT * FROM talaba;` — 13 qator bo'lsa, chatga '+'." O'zingiz ham bajaring. Kecha bo'lmaganlar: "`familiya_univer2` yarating, Umumiy qaydlardagi 1-blok, keyin 2-blok." 2 daqiqadan ko'p kutmang. 2-blokni ikki marta bajargan bo'lsa — `duplicate key value violates unique constraint "fan_nomi_key"`: "Hech narsa qilmang, birinchisi yozilgan."
- **sl. 3:** "Kechagi muammo: raqamlar. Javob boshqa jadvallarda: ism — `talaba` da, fan nomi — `fan` da. Ularni bitta natijaga yig'ish — JOIN." Click misoli: to'lov tarixida "merchant 4521" emas, do'kon nomi chiqadi — ilova ham nomni boshqa jadvaldan oladi.
- **sl. 4:** "JOIN chap jadvaldan qator oladi — Karimov, guruh_id = 1. O'ng jadvaldan ON sharti bajariladigan qatorni topadi — 1 → KI-25. Ikkalasini yonma-yon qo'yadi." "ON'da odatda FK = PK — 2-amaliyda qo'ygan kalitlarimiz. Kalitlarni shuning uchun qo'ygan edik."

## 6–12 · Birinchi JOIN va xatolar (sl. 5–9)

- **sl. 5–6:** "Guruh nomi bilan ro'yxat. Sariq — ulanadigan ustunlar, ko'k — natijaga olinadigan nom." → sl. 6: uch qator SQL. "Natija 13 qator — har talabaga bittadan, guruh jadvalida 3 qator bo'lsa ham. Usmonov — SI-25, hozir qo'shdik."
- **sl. 7 — pgAdmin'da `j_ambig_err` ni bajaring:** `column reference "guruh_id" is ambiguous`. "Baza so'rayapti: qaysi guruh_id — talabanikimi, guruhnikimi? Taxmin qilmaydi." To'g'risi — `talaba.guruh_id`. Keyin alias: "`FROM talaba t` — bu so'rovda talaba endi t." O'ngdagi ikki xato: alias berib, keyin to'liq nom yozish (`invalid reference to FROM-clause entry for table "talaba"`) va ON'siz JOIN (`syntax error at or near ";"`). "Alias berdingizmi — so'rov oxirigacha shu nom."
- **sl. 8 (chatga):** "Qarzdorlar — ism va fan nomi bilan. Ball — baho'da, ism — talaba'da, fan nomi — fan'da. Uchta jadval. Nechta JOIN?" → **sl. 9:** ikkita JOIN, har biri o'z ON'i bilan. Natija: Hamidov — MB 45, Tolipov — Oliy mat. 52, Abdullayev — KT 55, Toshmatov — MB 58. "Nechta jadval bo'lsa — shuncha minus bitta JOIN."

## 12–19 · JOIN + WHERE, JOIN + GROUP BY (sl. 10–18)

- **sl. 10–11:** "Ergasheva Nodiraning baholari. id'sini bilmaymiz — familiya bo'yicha qidiramiz. Familiya talaba jadvalida — demak talaba ham ulanadi." → MB 95, KT 96, Oliy mat. 91. "WHERE'da istalgan ulangan jadvalning ustuni ishlaydi."
- **sl. 12–13:** "Kecha eng qiyin fan — `fan_id = 3` deb chiqdi. Endi nomi bilan: kechagi so'rovga bitta JOIN." → Oliy matematika 73.4, MB 76.5, KT 78.8. Keyin chatdan so'rang: **"Dasturlash asoslari qani?"** Javob: bahosi yo'q — JOIN faqat jufti borlarni oladi. "Bu savolga 10 daqiqadan keyin qaytamiz."
- **sl. 14–15 (chatga):** "Qaysi guruh yaxshiroq o'qiydi? Bahoda guruh yo'q. Yo'l: baho → talaba (guruh_id) → guruh (nomi)." → KI-25 — 85.7 (10 ta baho), IQ-24 — 72.5 (6), SI-25 — 66.6 (8).
- **sl. 16** (tez o'ting): zanjir talaba → guruh → fakultet: Kompyuter injiniringi — 10, Iqtisodiyot — 3; Energetika yo'q — u yerda guruh ham yo'q. O'ngda `nomi` xatosi: `nomi` uchta jadvalda bor — `f.nomi AS fakultet`.
- **sl. 17 — so'rovnoma 1:** javob **B** (13 ta). "39 deganlar ham bor bo'lsa — keyingi slayd siz uchun."
- **sl. 18 — pgAdmin'da `cross` ni bajaring:** 39 qator. "Karimov uchta guruhda o'qiydimi? Shartsiz — har talaba har guruh bilan: 13 × 3." "LMS'dagi eski qo'llanmada vergul bilan yozilgan: `FROM talaba t, guruh g WHERE …`. Ishlaydi, lekin WHERE'ni unutsangiz — 39 qator va xato yo'q. `JOIN … ON` da shartni unutib bo'lmaydi."

## 19–31 · LEFT JOIN (sl. 19–28)

- **sl. 19:** "Har talaba nechta imtihon topshirgan — hammasi, Usmonov ham. Usmonovning bahosi yo'q — 0 chiqishi kerak. Oddiy JOIN'da chiqadimi?" Chatdan javob kuting.
- **sl. 20 — pgAdmin:** avval `l_inner` (JOIN) — **12 qator**, Usmonov yo'q. Keyin `l_count` — faqat `LEFT` so'zi qo'shilgan — **13**, Usmonov 0 bilan. "LEFT — chap jadval, ya'ni FROM'dagisi, to'liq qoladi. Jufti topilmasa ham."
- **sl. 21:** "LEFT JOIN ichida nima bor? Guruhlashsiz — 25 qator: 24 juft va Usmonov. Uning o'ng tomoni [null]." O'ngdagi jadval: `COUNT(*)` Usmonovga **1** beradi (qator bor), `COUNT(b.fan_id)` — **0** (NULL sanalmaydi). "LEFT JOIN bilan sanaganda — o'ng jadval ustunini sanang."
- **sl. 22 (chatga):** "Hali bitta ham bahosi yo'qlar. LEFT JOIN natijasida ular qanday ko'rinadi? [null]. NULL qanday tekshiriladi — kecha o'tdik." → **sl. 23:** `WHERE b.talaba_id IS NULL` → Usmonov. "Jufti yo'qlarni topish — har joyda kerak: buyurtma bermagan mijoz, kitob olmagan kitobxon, darsga kirmagan talaba."
- **sl. 24 (chatga, o'zlari yozsin):** "Imtihoni bo'lmagan fan. Xuddi oldingisi — faqat fan va baho." → **sl. 25:** Dasturlash asoslari. "Sl. 13 dagi savolga javob." Sanab ko'rsatish: `COUNT(b.ball)` → 10, 8, 6, **0**.
- **sl. 26** (qisqartirsa bo'ladi): "MB jurnali — hamma 13 talaba, MB'dan bahosi yo'qlar bo'sh katak bilan." Shart WHERE'da → 10 qator: Abdullayev, Tolipov, Usmonov yo'qoldi — "WHERE [null] qatorlarni ham tashladi, LEFT JOIN oddiy JOIN'ga aylandi". Shart ON'da → 13, uchtasida [null].
- **sl. 27:** JOIN turlari — darsga kim keldi: jurnal (Karimov, Rahimova, Toshmatov) va BBB'ga kirganlar (Rahimova, Toshmatov, Mehmon_77). INNER — 2, LEFT — 3 (Karimov kelmadi), RIGHT — 3 (Mehmon_77 jurnalda yo'q), FULL — 4. "Amalda ko'pi JOIN va LEFT JOIN. MySQL'da FULL JOIN yo'q."
- **sl. 28 — so'rovnoma 2:** javob **B**. A — oddiy JOIN'da NULL qator bo'lmaydi; C — `= NULL` hech qachon ishlamaydi (kechagi dars); D — chap jadval baho: har bahoning egasi bor, 0 qator.

## 31–39 · Ichki so'rovlar (sl. 29–33)

- **sl. 29 (chatga):** "MB'dan o'rtachadan yuqori ball olganlar. O'rtacha — 76.5, kechagi hisobot. `WHERE ball > AVG(ball)` ishlaydimi?" (Kecha ko'rdik: `aggregate functions are not allowed in WHERE`.)
- **sl. 30 — pgAdmin:** avval qavs ichidagi so'rovning o'zini belgilab F5 → 76.5. Keyin butunini → 6 qator: Ergasheva 95, Rahimova 92, Sobirova 90, Karimov 86, Qodirov 85, Yusupova 77. "Qavs ichidagisi avval bajariladi, javobi tashqi so'rovga qo'yiladi: `ball > 76.5`. Ertaga yangi baho qo'shilsa ham so'rov to'g'ri qoladi — 76.5 ni qo'lda yozganimizda bunday bo'lmasdi."
- **sl. 31–32:** "MB qarzdorlariga qo'ng'iroq: telefonlari." Kecha `IN (3, 8)` deb qo'lda yozardik — endi ro'yxatni ichki so'rov tuzadi. → Hamidov [null], Toshmatov +998977001122. "Hamidovning telefoni yo'q — dekanat xat yozadi." NOT IN — teskarisi (KT'ga kirmaganlar, `namoyish.sql`).
- **sl. 33:** "Bitta savol — uch yechim": LEFT JOIN + IS NULL, NOT IN, NOT EXISTS — uchalasi Usmonov. "Qaysi biri qulay — o'zingiz tanlaysiz." EXISTS: "shunday qator bormi?" — kamida bitta 90+ bahosi borlar: Ergasheva, Karimov, Rahimova, Sobirova (kechagi 1, 2, 7, 11 — endi ismlari bilan).

## 39–44 · VIEW (sl. 34–35)

- **sl. 34 — pgAdmin:** `v_create` → `CREATE VIEW`. Chapdagi daraxt: Schemas → public → **Views** → o'ng tugma → Refresh → `jurnal`. "Ichida ma'lumot yo'q — faqat so'rov matni." `v_select` → IQ-24 jurnali, 6 qator. `v_group` → guruhlar reytingi uch qatorda. "Telegram'dagi papka kabi: chatlar o'sha-o'sha, papka — tayyor filtr."
- **sl. 35 — pgAdmin:** `v_before` (Hamidov MB — 45) → `v_update` (`UPDATE 1`) → `v_after` (MB — 71). "VIEW'ni qayta yaratmadik — o'zi yangilandi. VIEW nusxa emas, har safar asl jadvallardan oladi." Eslatma: darsdan keyin Hamidovni asliga qaytarasiz (pastda).

## 44–55 · Indeks (sl. 36–40)

- **sl. 36 — pgAdmin:** 7-blokning birinchi buyrug'ini (CREATE TABLE … ANALYZE) chatga tashlang, birga bajaring: 3–10 soniya. "DTM saytida natijangizni pasport bo'yicha qidirasiz — baza million qatordan bittasini topadi. Qanday?" Kodni qisqa tushuntiring: `generate_series(1, 1000000)` — million son, har biridan qator; pasport — `AD0777777`. `SELECT COUNT(*)` → 1000000. Pasport bo'yicha qidiruv → Yusupova, Toshkent, 60.9. "Ma'lumot o'ylab topilgan."
- **sl. 37 — so'rovnoma 3:** javob **D** (hammasini). "Indeks yo'q — baza tartibni bilmaydi, har qatorni ko'radi. Hozir isbotlaymiz."
- **sl. 38 — pgAdmin:** `SET max_parallel_workers_per_gather = 0;` (bir marta, "soddalik uchun"), keyin `EXPLAIN ANALYZE …`. Ko'rsating: **Seq Scan** — boshidan oxirigacha; **Rows Removed by Filter: 999999**; **Buffers: shared hit=8548** — 8 548 sahifa (sizda `read=…` ham bo'lishi mumkin, yig'indisi o'sha); **Execution Time** — "menda N ms". SET'siz bajarsangiz `Gather` va `Parallel Seq Scan` chiqadi — ma'nosi o'sha, faqat 3 jarayon bo'lib o'qiydi.
- **sl. 39 — pgAdmin:** `CREATE INDEX idx_pasport …` (1–3 soniya) → xuddi o'sha EXPLAIN ANALYZE: **Index Scan using idx_pasport**, Buffers — 4 sahifa, vaqt — 0.1 ms atrofida. "Chatga yozing: sizda oldin va keyin necha ms?" Yuzlab marta tez. Kitob oxiridagi alfavitli ko'rsatkich misoli.
- **sl. 40:** "Indeks bepul emas": jadval 67 MB, indeks 30 MB; har INSERT/UPDATE'da indeks ham yangilanadi. `pg_indexes` → `talaba_pkey`, `talaba_telefon_key`: "PRIMARY KEY va UNIQUE o'zi indeks yaratadi — JOIN'dagi `talaba_id` bo'yicha qidiruv shuning uchun tez." Qachon kerak, qachon kerak emas — pastdagi jadval.

## 55–60 · Xatolar, test, xulosa (sl. 41–43)

- **sl. 41:** bir daqiqa. "Uy vazifasida xato chiqsa — shu jadvalga qarang."
- **sl. 42 — so'rovnoma 4:** javob **B**. "Hamidov misoli."
- **sl. 43:** xulosa — to'rt qator. Uyga: **o'z variantining jadvallarida** (`familiya_db`) 5 ta JOIN (biri LEFT, biri uch jadvalli), 2 ta ichki so'rov, 1 ta VIEW, 100 000+ qatorli jadvalda EXPLAIN ANALYZE indekssiz va indeks bilan. `familiya_4amaliy.sql` + 4 ta skrinshot, muddat — **juma, 18.12, 23:59** (`topshiriq.md`; kerak bo'lsa o'zgartiring). LeetCode — xohlovchilarga. Keyingi dars — **shanba, 19.12, 14:10: 2-ma'ruza** (SQL tili, so'rov rejasi, indekslar).
- Yozib olishni to'xtating.

## Darsdan keyin (2 daqiqa)

```sql
DROP TABLE abituriyent;                                          -- 67 + 30 MB bo'shaydi
UPDATE baho SET ball = 45 WHERE talaba_id = 8 AND fan_id = 1;    -- Hamidov: 71 → 45, asliga
```

VIEW (`jurnal`), Usmonov va Dasturlash asoslari qoladi — keyingi darslarda kerak bo'lishi mumkin. Talabalarga ham shuni ayting (yoki LMS'da e'lon qiling): "Kompyuteringizda joy kam bo'lsa — `DROP TABLE abituriyent;`".

---

## Vaqt yetmasa

Qisqartiriladi (har biri ~1 daqiqa): sl. 16, 26, 27, 33 (faqat "uchalasi bir xil" deb o'tish), 40 (bir gap: "indeks joy oladi, PK o'zi indeks"). sl. 18 — pgAdmin'siz, faqat slayd.
Chatga yozdirishni kamaytiring: A slaydda 10 soniya pauza, keyin B.
Qoldiriladi: sl. 2–9, 12–15, 17, 19–25, 28–32, 34–39, 43. Indeks qismini (sl. 36–39) qisqartirmang — bu darsning eng ko'rgazmali joyi.

30 daqiqalik variant: sl. 2–4 → 5–6 → 8–9 → 17 → 19–20 → 22–23 → 29–30 → 34 → 36 → 38–39 → 43.

## Tipik xatolar va tuzatish

| Talaba aytadi / xato | Sabab | Nima qilish kerak |
|---|---|---|
| `relation "talaba" does not exist` | Query Tool boshqa bazada (ko'pincha `postgres`) | Sarlavhada baza nomini tekshirish: `familiya_univer2` → Tools → Query Tool |
| `duplicate key value violates unique constraint "fan_nomi_key"` | 2-blok ikkinchi marta bajarildi | Hech narsa qilmang — birinchisi yozilgan, Usmonov ham ikki marta qo'shilmaydi |
| `column reference "guruh_id" is ambiguous` | Ustun ikkala jadvalda bor | `t.guruh_id` yoki `talaba.guruh_id` |
| `invalid reference to FROM-clause entry for table "talaba"` | Alias berilgan (`talaba t`), keyin to'liq nom yozilgan | `t.familiya` |
| `missing FROM-clause entry for table "g"` | `g.nomi` yozilgan, lekin `JOIN guruh g` da `g` yo'q | Alias'ni JOIN'da e'lon qilish: `JOIN guruh g ON …` |
| `syntax error at or near ";"` (JOIN'dan keyin) | ON yozilmagan | `… ON t.guruh_id = g.guruh_id` |
| 39 qator, Karimov uch guruhda | `FROM talaba t, guruh g` — WHERE'siz | `JOIN … ON` yoki `WHERE t.guruh_id = g.guruh_id` |
| Xato yo'q, lekin guruhlar aralash (Rahimova — SI-25) | ON'da noto'g'ri ustunlar: `t.talaba_id = g.guruh_id` | FK = PK: `t.guruh_id = g.guruh_id` |
| Usmonov (yoki Dasturlash asoslari) chiqmadi | Oddiy JOIN | `LEFT JOIN`, chapda — hammasi kerak bo'lgan jadval |
| Usmonovga 1 imtihon chiqdi | LEFT JOIN + `COUNT(*)` | `COUNT(b.fan_id)` |
| LEFT JOIN yozildi, lekin [null] qatorlar yo'q | O'ng jadval sharti WHERE'da | Shartni ON'ga: `… ON … AND b.fan_id = 1` |
| `column "t.familiya" must appear in the GROUP BY clause …` | JOIN + GROUP BY'da ustun unutilgan | GROUP BY'ga qo'shish |
| `aggregate functions are not allowed in WHERE` | `WHERE ball > AVG(ball)` | `ball > (SELECT AVG(ball) FROM baho WHERE …)` |
| `more than one row returned by a subquery used as an expression` | `>` dan keyingi ichki so'rov bir nechta qator qaytardi | Agregat (`AVG`, `MAX`) yoki `IN` |
| `subquery has too many columns` | `IN (SELECT talaba_id, ball …)` | IN ichida bitta ustun |
| `relation "jurnal" already exists` | CREATE VIEW ikkinchi marta | Hech narsa qilmang; o'zgartirish kerak bo'lsa `CREATE OR REPLACE VIEW` |
| `cannot update view "jurnal"` | Bir necha jadvalli VIEW'ni UPDATE qilish | Asl jadvalni o'zgartirish: `UPDATE baho …` |
| `cannot drop desired object(s) because other objects depend on them` | Jadvallarni o'chirishda VIEW bor | Avval `DROP VIEW jurnal;` |
| `relation "abituriyent" already exists` / `relation "idx_pasport" already exists` | 7-blok ikkinchi marta | Hech narsa qilmang, davom eting |
| EXPLAIN'da `Gather`, `Parallel Seq Scan` | `SET max_parallel_workers_per_gather = 0;` bajarilmagan yoki boshqa Query Tool oynasida | Ma'nosi o'sha; xohlasa SET'ni shu oynada bajarsin |
| Indeks bilan `Bitmap Heap Scan` + `Bitmap Index Scan on idx_pasport` | `ANALYZE abituriyent;` bajarilmagan — baza 5000 qator chiqadi deb o'ylagan | Indeks baribir ishlatilgan, natija to'g'ri. `ANALYZE abituriyent;` → qayta EXPLAIN → Index Scan |
| Indeks bilan ham `Seq Scan` | Indeks boshqa ustunda yoki `CREATE INDEX` bajarilmagan | Tekshirish: `SELECT indexname FROM pg_indexes WHERE tablename = 'abituriyent';` |

**B reja (Universitet bazasi chalkashib ketsa):** `DROP VIEW IF EXISTS jurnal;` → `DROP TABLE IF EXISTS baho, talaba, fan, guruh, fakultet;` → 1-blok → 2-blok. pgAdmin umuman ishlamasa — onecompiler.com/postgresql: 1-blok va 2-blok tepada, so'rov pastida, Run (7-blok u yerda sekin — o'tkazib yuboring, slayddan ko'rsating).

## Baza bo'yicha raqamlar (yoningizda tursin)

- 3 fakultet (Energetikada guruh yo'q) · 3 guruh: KI-25 — 5 talaba, SI-25 — 4 + Usmonov = 5, IQ-24 — 3.
- 13 talaba (Usmonov — 13-chi, bugun). 4 fan (Dasturlash asoslari — 4-chi, bugun, bahosi yo'q). 24 baho.
- JOIN ro'yxat — 13 qator, CROSS — 39, LEFT JOIN guruhlashsiz — 25.
- Qarzdorlar: Hamidov MB 45, Tolipov Oliy mat. 52, Abdullayev KT 55, Toshmatov MB 58.
- Fanlar: Oliy mat. 73.4 (8 baho), MB 76.5 (10), KT 78.8 (6), Dasturlash — 0. Guruhlar: KI-25 85.7, IQ-24 72.5, SI-25 66.6. Fakultet: KI 10 talaba, Iqtisodiyot 3.
- Imtihonlar soni: Usmonov 0; Abdullayev, Qodirov 1; Karimov, Ergasheva 3; qolganlari 2.
- MB jurnali (ON bilan): Abdullayev, Tolipov, Usmonov — [null]; WHERE bilan — 10 qator.
- MB o'rtachasi 76.5, undan yuqori 6 kishi (Ergasheva 95 … Yusupova 77). MB qarzdorlari: 3, 8 — Toshmatov, Hamidov (telefoni yo'q). KT'ga kirmaganlar — 7 kishi. 90+ bahosi borlar — 4: Ergasheva, Karimov, Rahimova, Sobirova.
- VIEW `jurnal`: IQ-24 — 6 qator. UPDATE'dan keyin Hamidov MB — 71 (darsdan keyin 45 ga qaytariladi).
- Indeks: 1 000 000 qator, `AD0777777` — Yusupova, Toshkent, 60.9. Indekssiz: Seq Scan, 999 999 tashlab yuborildi, 8 548 sahifa. Indeks bilan: Index Scan, 4 sahifa. Joy: 67 MB + 30 MB.

## Nazariya: `tayyorgarlik.md` qaysi slaydlarga

| tayyorgarlik.md bo'limi | Slaydlar |
|---|---|
| 1. Bugungi dars nima haqida | butun dars |
| 2. Nega jadvallar ajratilgan va nega JOIN kerak | 3–4 |
| 3. INNER JOIN: ON, alias, uch jadval | 5–18 |
| 4. LEFT, RIGHT, FULL JOIN | 19–28 |
| 5. Ichki so'rovlar: skalyar, IN, EXISTS | 29–33 |
| 6. VIEW | 34–35 |
| 7. Indeks va EXPLAIN | 36–40 |
| 8. MySQL'da nima boshqacha | savol bo'lsa |
| 9. LeetCode masalalari | uyga (sl. 43) |
| 10. Uy vazifasini tekshirish | darsdan keyin |

## Manbalar

- Jadvallar va 1-blok: `../3-amaliy/2-versiya/namoyish.sql` (14.12 darsida bajarilgan) — aynan o'sha.
- LMS'dagi eski materiallar: `MB/5-dars/5-Amaliy.pdf` (JOIN, ichki so'rovlar — mualliflar va kitoblar misolida, vergulli yozuv), `MB/6-dars/6-hafta amaliy.pdf` (indeks, EXPLAIN — MySQL'da 100 000 mijoz). Bugungi dars ularning o'rnini bosadi, misollar — Universitet bazasida.
- Slaydlar, `namoyish.sql` va `pgadmin.md` bitta generatordan: `python MB/onlayn/make_slides_4amaliy.py` (ma'lumot, so'rov va natija bir joyda). Hamma so'rov va xato matni 2026-12-14 da PostgreSQL 19.0 (PGlite) da tekshirildi: 54 ta qadam + 20 ta qo'shimcha xato holati (yuqoridagi jadvaldagilar).
