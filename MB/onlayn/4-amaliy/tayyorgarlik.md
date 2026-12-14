# MB 4-amaliy — o'qituvchi uchun tayyorgarlik matni

Bu matn sizning o'zingiz uchun, talabalarga berilmaydi. Maqsad — har bir JOIN'ni bemalol tushuntirib berish, "nega?" degan savollarga javob topish va indeks qismida o'zingizni ishonchli his qilish.

Darsdan bir kun oldin:
1. Shu matnni o'qing — 40 daqiqa.
2. `konspekt.md` dagi "Bugun kechqurun" bo'limini bajaring: sinov bazasida 1–7-bloklar, keyin sinov bazasini o'chirish — 30 daqiqa. Natijalar `pgadmin.md` da jadval ko'rinishida.
3. 7-blokda o'z kompyuteringizdagi ikki vaqtni yozib qo'ying (indekssiz va indeks bilan). Darsda "menda 70 ms va 0.1 ms chiqdi" deyish — slayddagi raqamdan ko'ra ishonarliroq.

Hamma so'rov, natija va xato matni PostgreSQL 19.0 da (PGlite) tekshirilgan; bu matndagi qo'shimcha misollar ham.

---

## 1. Bugungi dars nima haqida

Kecha bitta jadvaldan savol berdik: WHERE, GROUP BY, HAVING. Natijada esa raqamlar chiqdi — `talaba_id = 8`, `fan_id = 1`. Chunki ma'lumot bir necha jadvalga bo'lib saqlangan: ism — `talaba` da, fan nomi — `fan` da, ball — `baho` da. Bugun ularni bitta natijaga yig'amiz. Bu — JOIN.

Katta rasm shunday: 1-ma'ruzada normallashtirish jadvallarni **ajratdi** (takror va xatolar bo'lmasin deb), 2-amaliyda biz ularni FOREIGN KEY bilan **bog'ladik**, bugun JOIN ularni so'rovda **qayta yig'adi**. "Ajratib saqlaymiz — yig'ib o'qiymiz." Bu gapni darsda bir-ikki marta takrorlang.

| Qism | Savol | Slaydlar |
|---|---|---|
| INNER JOIN | Ikki-uch jadvaldan bitta natija qanday olinadi? | sl. 3–18 |
| LEFT JOIN | Jufti yo'qlarni qanday ko'ramiz va topamiz? | sl. 19–28 |
| Ichki so'rov | So'rov ichida so'rov — qachon kerak? | sl. 29–33 |
| VIEW | Uzun so'rovni qanday saqlab qo'yamiz? | sl. 34–35 |
| Indeks | Million qatordan bittasini baza qanday tez topadi? | sl. 36–40 |

Vaqtingiz juda kam bo'lsa, mana shu beshta narsani biling — darsni o'tasiz:
1. `JOIN … ON` — ON'da juftlash sharti, odatda **FK = PK** (`talaba.guruh_id = guruh.guruh_id`). N ta jadval — N−1 ta JOIN.
2. Ustun ikkala jadvalda bo'lsa — jadval nomi yoki alias bilan yoziladi (`t.guruh_id`). Alias berilgandan keyin faqat alias ishlaydi.
3. JOIN faqat jufti borlarni oladi. LEFT JOIN chap jadvalni (FROM'dagisini) to'liq qoldiradi, jufti yo'qlarga NULL qo'yadi. Jufti yo'qlarni topish: `LEFT JOIN … WHERE o'ng.ustun IS NULL`. LEFT JOIN bilan sanash — `COUNT(o'ng.ustun)`, `COUNT(*)` emas.
4. Ichki so'rov qavs ichida yoziladi va avval bajariladi. Bitta qiymat qaytarsa — `>`, `=` bilan; ro'yxat qaytarsa — `IN` bilan.
5. VIEW — saqlangan so'rov, ma'lumot emas. Indeks — qidiruvni tezlashtiradi, lekin joy oladi va yozishni sekinlashtiradi. `EXPLAIN ANALYZE` — baza so'rovni qanday bajarganini ko'rsatadi.

---

## 2. Nega jadvallar ajratilgan va nega JOIN kerak (sl. 3–4)

**Nega hammasi bitta jadvalda emas.** Talaba so'rashi mumkin: "Bitta katta jadval qilsak — familiya, guruh nomi, fan nomi, ball — JOIN kerak bo'lmasdi-ku?" Javob 1-ma'ruzadan: bunday jadvalda guruh nomi har talabaning har bahosida takrorlanadi (24 marta), fan nomi ham. KI-25 guruhi KI-25A deb qayta nomlansa — 10 joyda o'zgartirish kerak; bittasini unutsangiz, baza ikki xil guruh bor deb o'ylaydi. Ajratilgan jadvalda guruh nomi bir joyda — `guruh` jadvalida, bitta UPDATE.

Shuning uchun haqiqiy tizimlarda jadvallar doim ko'p: HEMIS'da talaba, guruh, fan, o'qituvchi, baho alohida. Reyting daftarchangizda esa "Karimov Aziz — Ma'lumotlar bazasi — 86" deb chiqadi: bu — JOIN. Click/Payme'dagi to'lov tarixida "merchant 4521" emas, "Korzinka" yoziladi — ilova do'kon nomini boshqa jadvaldan oladi. Uzum'dagi buyurtmangizda mahsulot nomi, rasmi, sotuvchisi — hammasi har xil jadvallardan.

**JOIN qanday ishlaydi (sl. 4).** Eng sodda tasavvur — ikki qavatli tsikl: chap jadvalning har bir qatori uchun o'ng jadvaldan ON sharti bajariladigan qatorlarni topadi va ikkalasini yonma-yon qo'yib natijaga yozadi. Natijadagi ustunlar — ikkala jadval ustunlari birga.

Natijada nechta qator bo'lishini oldindan aytish oson: chap jadvalning har qatori **nechta juft topsa, shuncha qator** beradi. Har talabada bitta guruh — 13 qator. `baho JOIN talaba` — har bahoning bitta egasi bor — 24 qator. `talaba JOIN baho` — ham 24: Karimov 3 qator beradi (uchta bahosi bor), Usmonov 0 (bahosi yo'q, tushib qoladi). Talabalarga shuni so'rash foydali: "natija nechta qator bo'lishi kerak?" — so'rov to'g'riligini tekshirishning eng tez usuli.

Kuchli talabaga: baza aslida "tsikl"ni har doim ham ishlatmaydi. `EXPLAIN SELECT t.familiya, g.nomi FROM talaba t JOIN guruh g ON t.guruh_id = g.guruh_id;` ni bajarsangiz, **Hash Join** chiqadi: baza `guruh` jadvalidan xotirada "lug'at" (hash) yasaydi va har talabaning juftini lug'atdan oladi. Boshqa usullari — Nested Loop va Merge Join. Qaysi birini tanlash — bazaning ishi, natija bir xil.

---

## 3. INNER JOIN: ON, alias, uch jadval (sl. 5–18)

**Yozilishi.** `FROM talaba JOIN guruh ON talaba.guruh_id = guruh.guruh_id`. `JOIN` va `INNER JOIN` — bir xil narsa, INNER so'zini yozmasa ham bo'ladi.

**ON nima.** ON — juftlash sharti: qaysi qator qaysi qator bilan yonma-yon turadi. Deyarli har doim FK = PK: `talaba.guruh_id` (FK) = `guruh.guruh_id` (PK). Talabalarga: "2-amaliyda FOREIGN KEY'ni nega qo'ydik? Mana nega — JOIN shu kalit bo'ylab yuradi." FK bo'lmasa ham JOIN ishlaydi (ON — oddiy shart), lekin FK ma'lumotning to'g'riligini kafolatlaydi: guruh jadvalida yo'q guruh_id'li talaba bo'lmaydi.

**ON'da noto'g'ri ustun — xatosiz xato.** `ON t.talaba_id = g.guruh_id` yozilsa, xato chiqmaydi, 3 qator chiqadi: Karimov — KI-25, Rahimova — SI-25, Toshmatov — IQ-24. Raqamlar mos tushgani uchun baza ularni "juft" qildi, ma'nosi esa yo'q (Rahimova aslida KI-25 da). Uy vazifasida shunday xato uchraydi — natijani ma'lumot bilan solishtirib tekshirishga o'rgating.

**Alias (qisqa nom).** `FROM talaba t` yoki `FROM talaba AS t` — bu so'rovda `talaba` endi `t`. Ikki foydasi bor: so'rov qisqaradi va bir jadvalni ikki marta ulash mumkin bo'ladi (LeetCode 197, 1661 — quyida). Ustun alias'i boshqa narsa: `g.nomi AS guruh` — natijadagi ustun sarlavhasi.

**Uch xato (sl. 7):**
- `column reference "guruh_id" is ambiguous` — ustun ikkala jadvalda bor, baza qaysi birini olishni bilmaydi. Jadval nomini yozish kerak. Qiziq tomoni: INNER JOIN'da `t.guruh_id` va `g.guruh_id` doim teng (ON shuni talab qiladi), baribir baza tanlamaydi — u taxmin qilmaydi.
- `invalid reference to FROM-clause entry for table "talaba"` — alias berilgan, keyin to'liq nom yozilgan. Alias berildimi — jadvalning asl nomi shu so'rovda "yo'qoladi".
- `syntax error at or near ";"` — `FROM talaba JOIN guruh;`, ON yo'q.
- Bonus: `missing FROM-clause entry for table "g"` — `g.nomi` yozilgan, lekin `JOIN guruh g` da `g` e'lon qilinmagan (`JOIN guruh ON …` deb yozilgan).

**USING va NATURAL JOIN (agar so'rashsa).** Ustun nomi ikkala jadvalda bir xil bo'lsa: `JOIN guruh g USING (guruh_id)` — `ON t.guruh_id = g.guruh_id` ning qisqasi, ishlaydi. NATURAL JOIN esa nomi bir xil **hamma** ustunlar bo'yicha o'zi ulaydi — xavfli: `guruh NATURAL JOIN fakultet` **0 qator** beradi, chunki ikkalasida `fakultet_id` dan tashqari `nomi` ham bor va baza "KI-25 = Kompyuter injiniringi" ni ham talab qiladi. Talabalarga: "NATURAL JOIN ishlatmang."

**Uch jadval (sl. 8–9, 14–15).** Har JOIN o'z ON'i bilan: `FROM baho b JOIN talaba t ON b.talaba_id = t.talaba_id JOIN fan f ON b.fan_id = f.fan_id`. Tartib: FROM'dagi jadvaldan boshlab, FK'lar bo'ylab zanjir. Ikkinchi ON avval ulangan istalgan jadvalga murojaat qila oladi. Talabalarga "yo'l" sifatida chizib bering: baho → talaba → guruh → fakultet. "Bahoda guruh yo'q — talaba orqali boramiz."

**JOIN + WHERE (sl. 10–11).** WHERE'da istalgan ulangan jadvalning ustuni ishlaydi: `WHERE t.familiya = 'Ergasheva'`. Ergasheva Nodiraning id'si 7 ekanini bilishimiz shart emas. Hayotda ham shunday: dekanat id bilan emas, familiya bilan qidiradi.

**JOIN + GROUP BY (sl. 12–15).** Kechagi "eng qiyin fan" so'rovi + bitta JOIN, guruhlash — fan nomi bo'yicha. Biz `GROUP BY f.nomi` yozdik, chunki `fan.nomi` UNIQUE — ikki fan bir xil nomli bo'lolmaydi. Agar nom takrorlanishi mumkin bo'lsa (masalan, ikki "Karimov Aziz"), `GROUP BY t.talaba_id, t.familiya` — id bilan birga guruhlash ishonchliroq. Kuchli talabaga shuni ayting.

**"Dasturlash asoslari qani?" (sl. 13)** — darsning birinchi ko'prigi. JOIN faqat jufti borlarni oladi: Dasturlash asoslarining bahosi yo'q — natijada yo'q. Xato emas, JOIN shunday ishlaydi. Javobni LEFT JOIN bo'limida berasiz (sl. 24–25).

**Fakultet zanjiri (sl. 16).** Kompyuter injiniringi — 10, Iqtisodiyot — 3. Energetika yo'q: unda guruh ham, talaba ham yo'q. `nomi` xatosi — uchta jadvalda `nomi` bor (guruh, fan, fakultet), shuning uchun `f.nomi AS fakultet`.

**Vergulli yozuv va CROSS JOIN (sl. 17–18).** `FROM talaba t, guruh g WHERE t.guruh_id = g.guruh_id` — eski (SQL-89) yozuv, natijasi JOIN bilan bir xil. LMS'dagi eski 5-amaliy qo'llanmasida shunday yozilgan — talabalar ko'rgan bo'lishi mumkin. Xavfi: WHERE'ni unutsangiz, xato chiqmaydi, **har bir talaba har bir guruh bilan** juftlanadi: 13 × 3 = 39 qator. Bu — dekart ko'paytma, CROSS JOIN. Jadvallar katta bo'lsa (10 000 × 10 000 = 100 mln) server qotadi. `JOIN … ON` da shartni unutib bo'lmaydi — baza xato beradi.

CROSS JOIN'ning foydali joyi ham bor: "har talaba × har fan" — hamma kombinatsiyalar kerak bo'lganda (imtihon jadvali, LeetCode 1280). Hayotiy: kiyim do'koni — 5 rang × 4 o'lcham = 20 ta tovar varianti.

---

## 4. LEFT, RIGHT, FULL JOIN (sl. 19–28)

**LEFT JOIN.** Chap jadval — FROM'dagisi — to'liq qoladi. Har qatoriga o'ng jadvaldan juft qidiriladi; topilsa — oddiy JOIN'dek, topilmasa — qator baribir natijaga tushadi, o'ng jadval ustunlari NULL (pgAdmin'da `[null]`). Sl. 21 dagi 25 qator: 24 juft + Usmonov, uning `fan_id` va `ball` ustunlari NULL.

**Qaysi jadval chap?** FROM'dagisi. `FROM talaba LEFT JOIN baho` — hamma talaba (13 + juftlar). `FROM baho LEFT JOIN talaba` — hamma baho: 24 qator, har bahoning egasi bor, shuning uchun bu yerda LEFT JOIN oddiy JOIN'dan farq qilmaydi; `WHERE t.talaba_id IS NULL` qo'shsangiz — 0 qator. So'rovnoma 2 ning D varianti shu.

**COUNT tuzog'i (sl. 21).** `COUNT(*)` qatorlarni sanaydi — Usmonovning NULL'li qatori ham qator, natija 1. `COUNT(b.fan_id)` — NULL bo'lmagan qiymatlarni sanaydi — 0. Qoida: LEFT JOIN bilan sanaganda o'ng jadvalning ustunini sanang (yaxshisi — PK yoki NOT NULL ustunini).

**Jufti yo'qlarni topish (sl. 22–25).** `LEFT JOIN baho b ON … WHERE b.talaba_id IS NULL`. Bu usulning nomi — anti-join. Qaysi ustunni tekshirish kerak? Haqiqiy juft qatorda NULL bo'lishi mumkin bo'lmagan ustunni: o'ng jadvalning PK'si yoki ON'dagi ustun. Agar `b.ball IS NULL` deb tekshirsangiz va `ball` ustunida NULL ruxsat etilgan bo'lsa, "bahosi yozilmagan baho" qatorlari ham chiqib qoladi. Bizda `ball NOT NULL`, shuning uchun farq yo'q — lekin odat sifatida PK'ni tekshirish to'g'ri.

Hayotiy misollar — ko'p, talabalarga ayting:
- buyurtma bermagan mijozlar — marketing ularga SMS yuboradi;
- kitob olmagan kitobxonlar, sotilmagan tovarlar, hech kim yozilmagan kurslar;
- LMS'da topshiriqni yubormagan talabalar — siz o'qituvchi sifatida LMS'da "Topshirmagan" filtrini bosasiz, LMS ichida aynan shunday so'rov ishlaydi;
- BBB davomati: jurnalda bor, darsga kirmagan (sl. 27).

**WHERE tuzog'i (sl. 26).** "MB jurnali — hamma talaba, MB bahosi bo'lmaganlar bo'sh katak bilan." `LEFT JOIN baho b ON t.talaba_id = b.talaba_id WHERE b.fan_id = 1` → 10 qator. Nega? Avval LEFT JOIN 25 qator beradi, keyin WHERE har qatorni tekshiradi: Usmonovning `fan_id` si NULL, `NULL = 1` — "bilmayman", qator tashlanadi. Abdullayev va Tolipovning MB'dan bahosi yo'q, ularning boshqa fanlar qatorlari `fan_id = 1` emas — ular ham tashlanadi. Natijada LEFT JOIN oddiy JOIN'ga aylandi. To'g'risi: shartni ON'ga — `ON t.talaba_id = b.talaba_id AND b.fan_id = 1` → 13 qator, uchtasida [null]. Qoida: **o'ng jadvalga qo'yiladigan shart — ON'da, chap jadvalga — WHERE'da**. INNER JOIN'da esa shart ON'da yoki WHERE'da — farqi yo'q.

**RIGHT va FULL JOIN (sl. 27).** RIGHT JOIN — o'ng jadval to'liq qoladi; bu jadvallar o'rni almashgan LEFT JOIN, amalda kam ishlatiladi. FULL JOIN — ikkala tomon to'liq: jurnalda bor, lekin kelmagan (Karimov) ham, jurnalda yo'q, lekin kirgan (Mehmon_77) ham. MySQL'da FULL JOIN yo'q: `LEFT JOIN … UNION … RIGHT JOIN` bilan yoziladi. Talabalarga ishonch bilan ayting: amalda 95% — JOIN va LEFT JOIN.

Sl. 27 dagi so'rovlarda `VALUES` ishlatilgan — jadval yaratmasdan, so'rov ichida kichik jadval yasash. Talaba so'rasa: "Bu vaqtinchalik jadval, faqat shu so'rov uchun; namoyish uchun qulay."

---

## 5. Ichki so'rovlar: skalyar, IN, EXISTS (sl. 29–33)

**Nima.** So'rov ichidagi so'rov, doim qavs ichida. Qavs ichidagisi avval bajariladi, javobi tashqi so'rovga qo'yiladi.

**Uch turi:**
1. **Bitta qiymat qaytaradi (skalyar)** — `=`, `>`, `<` bilan: `b.ball > (SELECT AVG(ball) FROM baho WHERE fan_id = 1)`. Ichkisi 76.5 ni beradi, tashqisi `ball > 76.5` ni bajaradi → 6 kishi.
2. **Ro'yxat qaytaradi (bitta ustun, ko'p qator)** — `IN` / `NOT IN` bilan: `talaba_id IN (SELECT talaba_id FROM baho WHERE fan_id = 1 AND ball < 60)` → ichkisi 3 va 8 ni beradi.
3. **EXISTS** — "shunday qator bormi?": `WHERE EXISTS (SELECT 1 FROM baho b WHERE b.talaba_id = t.talaba_id AND b.ball >= 90)`. Ichkisi tashqi jadvalga (`t.talaba_id`) murojaat qiladi — bunday so'rov **bog'langan** (correlated) deyiladi va mantiqan har talaba uchun alohida tekshiriladi. `SELECT 1` — nima qaytarilishi muhim emas, faqat qator bor-yo'qligi; `SELECT *` yozsa ham bo'ladi.

**Nega `WHERE ball > AVG(ball)` ishlamaydi.** WHERE har bir qatorga alohida qaraydi, AVG esa ko'p qatordan hisoblanadi — WHERE bajarilayotganda o'rtacha hali yo'q (kechagi bajarilish tartibi: FROM → WHERE → GROUP BY → …). Ichki so'rov bu muammoni hal qiladi: o'rtacha alohida, oldindan hisoblanadi. Nega 76.5 ni qo'lda yozmaymiz? Ertaga yangi baho qo'shilsa, o'rtacha o'zgaradi — qo'lda yozilgan son eskiradi, ichki so'rov esa har safar qaytadan hisoblaydi.

**Uch xato:**
- `more than one row returned by a subquery used as an expression` — `>` dan keyingi ichki so'rov bir nechta qator qaytardi (`SELECT ball FROM baho WHERE fan_id = 1` — 10 ta). Baza qaysi biri bilan solishtirishni bilmaydi. Yechim: agregat (`AVG`, `MAX`) yoki `IN`.
- `subquery has too many columns` — `IN (SELECT talaba_id, ball …)` — IN ichida bitta ustun bo'lishi kerak.
- `aggregate functions are not allowed in WHERE` — kechagisi.

**NOT IN va NULL tuzog'i — kuchli talaba uchun.** `x NOT IN (a, b, NULL)` aslida `x <> a AND x <> b AND x <> NULL` degani, oxirgisi esa "bilmayman" — natijada hech bir qator o'tmaydi. Tekshirilgan misol: `SELECT familiya FROM talaba WHERE telefon NOT IN (SELECT telefon FROM talaba WHERE guruh_id = 3);` — **0 qator**, chunki IQ-24 da Yusupova va Hamidovning telefoni NULL. NOT EXISTS'da bu muammo yo'q. Darsdagi misollarimizda xavf yo'q: `baho.talaba_id` — PK'ning qismi, NULL bo'lolmaydi. Qoida: **ichki so'rov ustunida NULL bo'lishi mumkin bo'lsa — NOT IN emas, NOT EXISTS**.

**Uch yechim (sl. 33).** LEFT JOIN + IS NULL, NOT IN, NOT EXISTS — uchalasi Usmonovni beradi. Qaysi biri yaxshi? Natija bir xil; PostgreSQL 19 da (bizdagi) `EXPLAIN` ko'rsatadiki, NOT EXISTS ham, NOT IN ham bir xil rejaga aylanadi — **Hash Right Anti Join** ("juftini topa olmaganlar" ulanishi). Eski versiyalarda NOT IN sekinroq reja olishi mumkin. Talabaga: "o'zingizga tushunarlisini yozing, NULL tuzog'ini esda tuting."

**Ichki so'rov yoki JOIN?** Ko'p savolni ikkalasi bilan ham yechish mumkin. Oddiy qoida: natijada ikkinchi jadvalning ustuni kerak bo'lsa (fan nomi) — JOIN; ikkinchi jadval faqat filtr uchun kerak bo'lsa (qarzdorlarning telefoni — natijada baho ustuni yo'q) — ichki so'rov ham qulay.

**FROM ichida so'rov (agar so'rashsa).** Ichki so'rov jadval o'rnida ham turishi mumkin: "talabalar o'rtachalarining o'rtachasi" — `SELECT ROUND(AVG(ortacha), 1) FROM (SELECT talaba_id, AVG(ball) AS ortacha FROM baho GROUP BY talaba_id) AS r;` → 74.4. (24 ta bahoning oddiy o'rtachasi esa 76.0 — har talabaning bahosi soni har xil.) Shuni `WITH` (CTE) bilan ham yozish mumkin: avval nomlangan ichki natija, keyin asosiy so'rov.

---

## 6. VIEW (sl. 34–35)

**Nima.** VIEW — nom berilgan, saqlab qo'yilgan SELECT so'rovi, "virtual jadval". `CREATE VIEW jurnal AS SELECT …` dan keyin `SELECT * FROM jurnal WHERE guruh = 'IQ-24'` — xuddi jadvaldan. Baza har murojaatda VIEW'ning ichidagi so'rovni qaytadan bajaradi.

**Ma'lumot saqlamaydi (sl. 35).** Hamidov misoli: UPDATE'dan keyin VIEW'ni qayta yaratmadik — natija o'zi yangilandi (45 → 71). Shuning uchun VIEW joy olmaydi va doim yangi. Analogiyalar: Telegram'dagi papka — chatlar o'sha-o'sha, papka tayyor filtr; kitobdagi xatcho'p; Excel'dagi saqlangan filtr.

**Nima uchun kerak:**
- **Qulaylik:** uch JOIN'li so'rov bitta nom bo'ldi. Dekanat xodimi SQL bilmasa ham `SELECT * FROM jurnal` ni yoza oladi.
- **Xavfsizlik:** kuratorga talabalar ro'yxatini telefonsiz ko'rsatish — VIEW'ga huquq beriladi, jadvalga emas (GRANT — 5-amaliyda).
- **Barqarorlik:** jadval tuzilishi o'zgarsa, VIEW'ni o'zgartirasiz — undan foydalanadigan dasturlar o'zgarmaydi.

**VIEW orqali UPDATE.** Bitta jadvaldan oddiy ustunlarni olgan VIEW'ni PostgreSQL o'zgartirishga ruxsat beradi: `CREATE VIEW kuratorga AS SELECT talaba_id, familiya, ism, guruh_id FROM talaba;` → `UPDATE kuratorga SET ism = 'Jahongir' WHERE talaba_id = 13;` — `UPDATE 1`, o'zgarish `talaba` jadvaliga yoziladi. Bir necha jadvalli VIEW'da esa — `cannot update view "jurnal"`. Asl jadvalni o'zgartirish kerak.

**O'zgartirish va o'chirish.** `CREATE OR REPLACE VIEW jurnal AS …` — VIEW'ni yangilaydi (lekin mavjud ustunlarni o'chira olmaydi, faqat oxiriga qo'shadi — ko'pincha `DROP VIEW` + `CREATE VIEW` osonroq). Jadval VIEW'da ishlatilgan bo'lsa, `DROP TABLE` xato beradi: `cannot drop desired object(s) because other objects depend on them`. `DROP TABLE … CASCADE` VIEW'ni ham o'chiradi — ehtiyot bo'ling.

**Materialized view (agar so'rashsa).** Natijani haqiqatan saqlaydigan turi: `CREATE MATERIALIZED VIEW baho_soni AS SELECT COUNT(*) AS n FROM baho;`. Tekshirilgan: jadvalga yangi baho qo'shilsa ham u 24 ni ko'rsatadi, `REFRESH MATERIALIZED VIEW baho_soni;` dan keyin — 25. Og'ir hisobotlar uchun (kunlik statistika): tez o'qiladi, lekin eskiradi.

pgAdmin'da: Schemas → public → Views (o'ng tugma → Refresh). VIEW ustida o'ng tugma → View/Edit Data — jadvaldek ko'rinadi.

---

## 7. Indeks va EXPLAIN (sl. 36–40)

**Muammo.** Jadval qatorlari diskda tartibsiz turadi — 8 KB'lik sahifalarda, qaysi tartibda kiritilgan bo'lsa shunday. `WHERE pasport = 'AD0777777'` uchun baza tartibni bilmaydi: hamma sahifani o'qib, har qatorni tekshiradi. Bu — **Seq Scan** (ketma-ket o'qish). Bizning jadval: 1 000 000 qator, 8 548 sahifa, 67 MB.

**Indeks.** Ustun qiymatlarining alohida, **tartiblangan** nusxasi; har qiymat yonida — qator turgan joyning manzili (sahifa va o'rni). PostgreSQL'da odatiy turi — **B-tree** (balanslangan daraxt): tepada ildiz sahifa, pastda barglar; har qadamda qidiruv bir necha yuz yo'ldan bittasini tanlaydi. Million qiymat uchun 3–4 qadam. Bizning natija: `Buffers: shared hit=1 read=3` — jami 4 sahifa: indeks pog'onalari va jadvaldagi qatorning sahifasi. 8 548 ga qarshi 4.

Analogiyalar (talabalarga ikkitasi yetadi):
- kitob oxiridagi alfavitli ko'rsatkich: "JOIN — 47-bet" — kitobni varaqlamaysiz;
- telefoningizdagi kontaktlar alfavit bo'yicha — "Sardor"ni topish uchun hammasini o'qimaysiz;
- lug'at: o'rtasidan ochasiz, "kerakli so'z oldinroqda" — yarmini tashlaysiz, yana yarmi… (bu — ikkiga bo'lib qidirish, B-tree shunga o'xshaydi);
- DTM: pasport bo'yicha natija; HEMIS: talaba ID bo'yicha; Click: telefon raqami bo'yicha hamyon — hammasida indeks.

**EXPLAIN va EXPLAIN ANALYZE.**
- `EXPLAIN so'rov` — so'rovni **bajarmaydi**, faqat rejani va taxminlarni ko'rsatadi: `cost=0.00..21048.00` — shartli birlik (millisekund emas), `rows=1` — baza nechta qator kutyapti.
- `EXPLAIN ANALYZE so'rov` — so'rovni **bajaradi** va haqiqiy raqamlarni qo'shadi: `actual time` (ms), haqiqiy `rows`, `loops`, oxirida `Execution Time`.
- Ehtiyot bo'ling: `EXPLAIN ANALYZE DELETE …` yoki `UPDATE …` ni haqiqatan bajaradi — ma'lumot o'zgaradi. Kerak bo'lsa `BEGIN; EXPLAIN ANALYZE …; ROLLBACK;`.

**Bizda nima chiqadi:**
- Indekssiz: `Seq Scan on abituriyent`, `Filter: ((pasport)::text = 'AD0777777'::text)`, `Rows Removed by Filter: 999999`, `Buffers: shared hit=8548`, `Execution Time: ~70 ms` (kompyuterga qarab 20–300 ms).
- Indeks bilan: `Index Scan using idx_pasport on abituriyent`, `Index Cond: …`, `Index Searches: 1`, `Buffers: shared hit=1 read=3`, `Execution Time: ~0.1 ms`.
- `(pasport)::text` — VARCHAR ustunni matnga keltirish, tashvishlanmang.

**Versiyalar farqi.** `Buffers` qatori PostgreSQL 18 dan boshlab EXPLAIN ANALYZE'da o'zi chiqadi; `Index Searches` ham 18 da qo'shilgan. Talabada PostgreSQL 16 yoki 17 bo'lsa, bu qatorlar yo'q — xato emas; ko'rish uchun `EXPLAIN (ANALYZE, BUFFERS) …`. `hit` — sahifa xotirada (keshda) topildi, `read` — diskdan o'qildi; birinchi bajarishda `read` ko'proq, ikkinchisida `hit`.

**Parallel o'qish.** PostgreSQL katta jadvalni bir necha jarayon bilan o'qiydi: `Gather`, `Workers Planned: 2`, `Parallel Seq Scan`. Ma'nosi — o'sha Seq Scan, faqat 3 bo'lakka bo'lib. Darsda sodda bo'lishi uchun `SET max_parallel_workers_per_gather = 0;` — faqat shu Query Tool oynasi uchun, boshqa hech narsaga ta'sir qilmaydi; oyna yopilsa qaytadi.

**ANALYZE (statistika).** `ANALYZE abituriyent;` — baza jadvaldagi qiymatlar haqida statistika yig'adi (nechta har xil qiymat, qaysilari ko'p). Busiz baza taxmin qiladi: tekshirilgan — ANALYZE'siz indeks bilan **Bitmap Heap Scan + Bitmap Index Scan** chiqadi (baza 5 000 qator kutgan), ANALYZE'dan keyin — Index Scan. Ikkalasida ham indeks ishlatilgan. Haqiqiy serverda avtomatik jarayon (autovacuum) ko'p qator qo'shilgandan keyin bir daqiqa ichida ANALYZE'ni o'zi bajaradi.

**Indeks qachon ishlamaydi (tekshirilgan misollar):**
- kichik jadval: `talaba` (13 qator) da `familiya` ga indeks qo'ysak ham, baza **Seq Scan** tanlaydi — 1 sahifani o'qish indeksdan tezroq;
- ustun funksiya ichida: `WHERE LOWER(pasport) = 'ad0777777'` — Seq Scan (kerak bo'lsa `CREATE INDEX … ON abituriyent (LOWER(pasport))` — ifoda indeksi);
- boshida `%`: `WHERE pasport LIKE '%777777'` — Seq Scan: ko'rsatkichdan "oxiri …777777 bilan tugaydigan so'z"ni topib bo'lmaydi;
- oraliq esa ishlaydi: `WHERE pasport BETWEEN 'AD0777000' AND 'AD0777999'` — Index Scan (indeks tartiblangan).

**Qiymati kam xil ustun.** Jins (2 qiymat), holat (ha/yo'q) kabi ustunga indeks deyarli foyda bermaydi: qiymat jadvalning yarmida uchraydi. Viloyat (7 qiymat) bilan tekshirildi: `idx_viloyat` yaratilsa, baza uni ishlatadi (Bitmap Heap Scan), lekin baribir jadvalning yettidan birini — 142 857 qatorni — o'qiydi. Sl. 40 dagi qoida shundan: indeks — "kam natija, ko'p qator" holatida eng foydali.

LMS'dagi eski 6-hafta qo'llanmasida (MySQL) indeks aynan shahar ustuniga (`city`) qo'yilgan va "2.8 soniya → 0.03 soniya" deyilgan. Talaba shuni so'rasa: shahar kabi kam xil ustunda bunday farq chiqmaydi — biz pasportni tanladik, chunki u har odamda boshqa, million qatordan bittasini qidiramiz.

**Narxi (sl. 40).** Joy: jadval 67 MB, indeks 30 MB. Yozish: har INSERT/UPDATE/DELETE'da indeks ham yangilanadi — 5 ta indeksli jadvalga bitta INSERT = 6 ta yozuv. Shuning uchun "hamma ustunga indeks" — xato: o'qish tezlashadi, yozish sekinlashadi.

**Avtomatik indekslar.** PRIMARY KEY va UNIQUE o'zi indeks yaratadi: `talaba_pkey`, `talaba_telefon_key`. JOIN'dagi `talaba_id` bo'yicha qidiruv shuning uchun tez. FOREIGN KEY uchun esa PostgreSQL indeks **yaratmaydi**: `baho` da faqat `baho_pkey` bor (`talaba_id, fan_id` — shu tartibda, shuning uchun `talaba_id` bo'yicha qidiruvga ham yaraydi, `fan_id` bo'yicha esa yo'q). Katta jadvallarda FK ustuniga indeksni qo'lda qo'yish odat. MySQL (InnoDB) esa FK uchun indeksni o'zi yaratadi.

---

## 8. MySQL'da nima boshqacha

Ba'zi talabalar MySQL Workbench'da ishlaydi. Farqlar:
- **FULL JOIN yo'q** — `SELECT … LEFT JOIN … UNION SELECT … RIGHT JOIN …`.
- **generate_series yo'q** — katta jadval uchun `WITH RECURSIVE` (topshiriqda shablon bor). Avval `SET SESSION cte_max_recursion_depth = 200000;` — standart chegara 1000.
- **EXPLAIN**: oddiy EXPLAIN jadval ko'rinishida — `type: ALL` (to'liq o'qish) va `type: ref` + `key: idx_…` (indeks bilan). LMS'dagi eski 6-hafta qo'llanmasida aynan shu ko'rinish. `EXPLAIN ANALYZE` (8.0.18+) daraxt ko'rinishida: `Table scan` / `Index lookup`.
- Indekslar ro'yxati: `SHOW INDEX FROM jadval;` (PostgreSQL'da — `pg_indexes`).
- `LIMIT`, JOIN, LEFT JOIN, ichki so'rovlar, `CREATE VIEW`, `CREATE INDEX` — bir xil.

(MySQL qismi qo'lda tekshirilmagan — kompyuterda MySQL yo'q. Talaba boshqa natija ko'rsatsa, xato matnini so'rang.)

---

## 9. LeetCode masalalari (uyga, sl. 43)

"SQL 50" rejasining "Basic Joins" bo'limi. Sharti va misollar manbadan (LeetCode masalalarining GitHub'dagi nusxasi) olingan, hamma yechim PostgreSQL 19 da misol ma'lumotida tekshirilgan — kutilgan natija chiqdi. Masala sahifasi: leetcode.com/problems/ + nomi (masalan, leetcode.com/problems/employee-bonus).

### 1378. Replace Employee ID With The Unique Identifier

**Jadvallar:** Employees (id, name), EmployeeUNI (id, unique_id).
**Savol:** har xodimning unique_id'si va ismi; unique_id'si yo'q bo'lsa — null.
```sql
SELECT u.unique_id, e.name
FROM Employees e
LEFT JOIN EmployeeUNI u ON e.id = u.id;
```
Natija: null — Alice, null — Bob, 2 — Meir, 3 — Winston, 1 — Jonathan. Tuzoq: oddiy JOIN — Alice va Bob yo'qoladi. Darsdagi Usmonovning o'zi.

### 1068. Product Sales Analysis I

**Jadvallar:** Sales (sale_id, product_id, year, quantity, price), Product (product_id, product_name).
**Savol:** har sotuv uchun mahsulot nomi, yil va narx.
```sql
SELECT p.product_name, s.year, s.price
FROM Sales s
JOIN Product p ON s.product_id = p.product_id;
```
Natija: Nokia 2008 5000, Nokia 2009 5000, Apple 2011 9000. Samsung yo'q — u sotilmagan (JOIN faqat jufti borlarni oladi). Eng oddiy JOIN — birinchi masala sifatida tavsiya qiling.

### 1581. Customer Who Visited but Did Not Make Any Transactions

**Jadvallar:** Visits (visit_id, customer_id), Transactions (transaction_id, visit_id, amount).
**Savol:** do'konga kirib, hech narsa sotib olmagan mijozlar va bunday tashriflar soni (`count_no_trans`).
```sql
SELECT v.customer_id, COUNT(*) AS count_no_trans
FROM Visits v
LEFT JOIN Transactions t ON v.visit_id = t.visit_id
WHERE t.transaction_id IS NULL
GROUP BY v.customer_id;
```
Natija: 54 — 2, 30 — 1, 96 — 1. Bu yerda `COUNT(*)` to'g'ri: WHERE'dan keyin faqat juftsiz qatorlar qolgan, har biri — bitta "bo'sh" tashrif. Darsdagi "bahosi yo'qlar" + GROUP BY.

### 577. Employee Bonus

**Jadvallar:** Employee (empId, name, supervisor, salary), Bonus (empId, bonus).
**Savol:** bonusi 1000 dan kam yoki umuman bonus olmagan xodimlar — ism va bonus.
```sql
SELECT e.name, b.bonus
FROM Employee e
LEFT JOIN Bonus b ON e.empId = b.empId
WHERE b.bonus < 1000 OR b.bonus IS NULL;
```
Natija: Brad — null, John — null, Dan — 500. Tuzoq: faqat `WHERE b.bonus < 1000` — Dan yolg'iz qoladi (NULL < 1000 — "bilmayman"). Kechagi NULL va bugungi LEFT JOIN birga.

### 1280. Students and Examinations (qiyinroq)

**Jadvallar:** Students (student_id, student_name), Subjects (subject_name), Examinations (student_id, subject_name) — takrorlar bor.
**Savol:** har talaba har fandan necha marta imtihonga kirgan — hamma talaba va hamma fan, 0 lar ham; student_id va subject_name bo'yicha tartiblangan.
```sql
SELECT s.student_id, s.student_name, sub.subject_name,
       COUNT(e.student_id) AS attended_exams
FROM Students s
CROSS JOIN Subjects sub
LEFT JOIN Examinations e ON s.student_id = e.student_id
                        AND sub.subject_name = e.subject_name
GROUP BY s.student_id, s.student_name, sub.subject_name
ORDER BY s.student_id, sub.subject_name;
```
Natija — 12 qator: Alice: Math 3, Physics 2, Programming 1; Bob: 1, 0, 1; Alex: 0, 0, 0; John: 1, 1, 1. Uch narsa birga: CROSS JOIN (hamma kombinatsiya), LEFT JOIN'da ikki shart ON'da, `COUNT(e.student_id)` (COUNT(*) bo'lsa Alex'ga 1 chiqadi).

### 197. Rising Temperature

**Jadval:** Weather (id, recordDate, temperature).
**Savol:** harorati kechagidan yuqori bo'lgan kunlarning id'si.
```sql
SELECT w1.id
FROM Weather w1
JOIN Weather w2 ON w1.recordDate = w2.recordDate + 1
WHERE w1.temperature > w2.temperature;
```
Natija: 2, 4. Jadval o'zi bilan ulanadi (self join): w1 — bugun, w2 — kecha; alias'siz bo'lmaydi. PostgreSQL'da `sana + 1` — ertangi kun; MySQL'da `DATEDIFF(w1.recordDate, w2.recordDate) = 1`.

### 1661. Average Time of Process per Machine

**Jadval:** Activity (machine_id, process_id, activity_type 'start'/'end', timestamp).
**Savol:** har mashina bitta jarayonga o'rtacha qancha vaqt sarflaydi (end − start), 3 xonagacha yaxlitlab.
```sql
SELECT a.machine_id,
       ROUND(AVG(b.timestamp - a.timestamp)::numeric, 3) AS processing_time
FROM Activity a
JOIN Activity b ON a.machine_id = b.machine_id
               AND a.process_id = b.process_id
WHERE a.activity_type = 'start' AND b.activity_type = 'end'
GROUP BY a.machine_id;
```
Natija: 0 — 0.894, 1 — 0.995, 2 — 1.456. Yana self join: a — boshlanishi, b — tugashi. `::numeric` — PostgreSQL'da ROUND'ning ikki argumentli shakli FLOAT bilan ishlamaydi; MySQL'da kerak emas.

### 1978. Employees Whose Manager Left the Company (ichki so'rov)

**Jadval:** Employees (employee_id, name, manager_id, salary).
**Savol:** maoshi 30 000 dan kam va rahbari kompaniyadan ketgan (jadvalda yo'q) xodimlar, employee_id bo'yicha tartiblangan.
```sql
SELECT employee_id
FROM Employees
WHERE salary < 30000
  AND manager_id NOT IN (SELECT employee_id FROM Employees)
ORDER BY employee_id;
```
Natija: 11 (Joziah — rahbari 6 yo'q). Kalel'ning rahbari 11 — Joziah, u bor, shuning uchun Kalel chiqmaydi. NOT IN bu yerda xavfsiz: ichki so'rov ustuni — PK, NULL yo'q. `manager_id` NULL bo'lganlar (rahbari yo'qlar) shart "bilmayman" bo'lib tushib qoladi — bu to'g'ri, ularning rahbari "ketmagan".

---

## 10. Uy vazifasini tekshirish

Har ishga besh savol — bir daqiqada:
1. 8 ta so'rov bormi: 1–5 JOIN (natijada id emas, nom; biri uch jadvalli; biri LEFT JOIN), 6–7 ichki so'rov, 8 VIEW + undan SELECT?
2. LEFT JOIN natijasida juftsiz qator (NULL yoki 0) haqiqatan bormi? Bo'lmasa, LEFT JOIN'ning oddiy JOIN'dan farqi ko'rinmaydi — talaba juftsiz qator qo'shishi kerak edi (topshiriqda yozilgan).
3. Indeks tajribasi: 100 000+ qator `generate_series` (yoki MySQL'da WITH RECURSIVE) bilan; ikki skrinshot — `Seq Scan` va `Index Scan`; ikkala Execution Time izohda va "necha marta" hisoblangan?
4. Jadvallar talabaning o'z variantidami? Darsdagi `talaba`, `baho`, `abituriyent`, Usmonov, `AD0777777`, `mijoz_katta` (shablonni o'zgartirmasdan) — o'z ishi emas yoki yarim o'z ishi.
5. Skrinshotda Query Tool sarlavhasida `familiya_db`, so'rov va natija bitta rasmda.

**Ko'chirma va AI belgilari:**
- So'rovlar talabaning jadvallarida yo'q ustunlarga yozilgan (inglizcha `customer_id`, `orders` — o'zbekcha nomli jadvallar o'rniga). Bunday so'rov uning bazasida ishlamaydi.
- EXPLAIN natijasi matn bilan "chizilgan", skrinshot yo'q; yoki ikkala Execution Time bir xil yumaloq son (10 ms va 0.01 ms) — haqiqiy natijada kasrlar uchta xonali (`69.442 ms`).
- PostgreSQL 16/17 dagi haqiqiy natijada `Buffers` qatori yo'q — bu normal, ko'chirma belgisi emas.
- Ikki talabaning savollari va natijalari bir xil — ikkalasiga 0 (topshiriqda yozilgan).

Xato bilan topshirilgan so'rovga darrov 0 qo'ymang: xato matnini `konspekt.md` dagi jadvaldan topib, izohga "nima bo'lgan va qanday tuzatiladi" deb yozing.

---

## Ilova A · Lug'at

| O'zbekcha | Inglizcha | Ruscha |
|---|---|---|
| jadvallarni ulash | join | соединение таблиц |
| ichki ulash | inner join | внутреннее соединение |
| chap (tashqi) ulash | left (outer) join | левое (внешнее) соединение |
| to'liq ulash | full (outer) join | полное соединение |
| dekart ko'paytma | cross join, Cartesian product | декартово произведение |
| jadvalni o'zi bilan ulash | self join | самосоединение |
| qisqa nom | alias | псевдоним |
| ichki so'rov | subquery, nested query | подзапрос, вложенный запрос |
| bog'langan ichki so'rov | correlated subquery | коррелированный подзапрос |
| tasavvur (saqlangan so'rov) | view | представление |
| materiallashgan tasavvur | materialized view | материализованное представление |
| indeks | index | индекс |
| ketma-ket o'qish | sequential scan | последовательное сканирование |
| so'rov rejasi | query plan, execution plan | план выполнения запроса |
| statistika yig'ish | analyze (statistics) | сбор статистики |

## Ilova B · Yakuniy test uchun 15 fakt

1. JOIN (INNER JOIN) ikki jadvaldan faqat ON sharti bajariladigan juft qatorlarni qaytaradi.
2. LEFT JOIN chap jadvalning barcha qatorlarini qaytaradi; o'ngda jufti bo'lmasa, o'ng jadval ustunlari NULL bo'ladi.
3. RIGHT JOIN o'ng jadvalning barcha qatorlarini qaytaradi; FULL JOIN — ikkala jadvalning.
4. CROSS JOIN (shartsiz ulash) — dekart ko'paytma: m × n qator.
5. ON'da odatda tashqi kalit birlamchi kalitga tenglashtiriladi.
6. Ikki jadvalda bir xil nomli ustun jadval nomi yoki alias bilan ko'rsatiladi; aks holda "ambiguous" xatosi.
7. N ta jadvalni ulash uchun N−1 ta JOIN kerak.
8. Jufti yo'q qatorlarni topish: LEFT JOIN va `WHERE o'ng_jadval.kalit IS NULL`.
9. Ichki so'rov qavs ichida yoziladi va tashqi so'rovdan oldin bajariladi.
10. Bitta qiymat qaytaradigan ichki so'rov taqqoslash amallari bilan, ro'yxat qaytaradigani IN bilan ishlatiladi.
11. EXISTS ichki so'rov kamida bitta qator qaytarsa TRUE bo'ladi.
12. VIEW — saqlangan SELECT so'rovi; ma'lumotni saqlamaydi, har murojaatda asl jadvallardan oladi.
13. Indeks qidiruvni tezlashtiradi, lekin joy egallaydi va INSERT/UPDATE/DELETE'ni sekinlashtiradi.
14. PRIMARY KEY va UNIQUE cheklovlari avtomatik ravishda indeks yaratadi.
15. EXPLAIN so'rov rejasini ko'rsatadi; EXPLAIN ANALYZE so'rovni bajarib, haqiqiy vaqtni ham ko'rsatadi.

## Ilova C · Vaqt ortsa

Hammasi `karimov_univer2` da, natijalar tekshirilgan.

**Har guruhda nechta talaba — Energetikaning guruhi yo'qligi bilan:** `namoyish.sql` dagi `l_fak` so'rovi: fakultet LEFT JOIN guruh → Kompyuter injiniringi 2, Iqtisodiyot 1, Energetika 0. "Sl. 16 da Energetika yo'q edi — LEFT JOIN bilan bor, 0 bilan."

**KT imtihoniga kirmaganlar (NOT IN):** `s_notin` → 7 kishi: Hamidov, Nurmatova, Qodirov, Sobirova, Toshmatov, Usmonov, Yusupova. "Kafedra ularga qayta imtihon kunini e'lon qiladi."

**Talabalar o'rtachalarining o'rtachasi:** `SELECT ROUND(AVG(ortacha), 1) FROM (SELECT talaba_id, AVG(ball) AS ortacha FROM baho GROUP BY talaba_id) AS r;` → 74.4. "Hamma 24 bahoning o'rtachasi esa 76.0 — nega farq?" (Har talabaning bahosi soni har xil: Karimovda 3 ta, Qodirovda 1 ta.)

**Indeks bilan oraliq:** `EXPLAIN ANALYZE SELECT * FROM abituriyent WHERE pasport BETWEEN 'AD0777000' AND 'AD0777999';` — Index Scan, 1000 qator. "Indeks tartiblangan — oraliqni ham tez topadi."

**Indeks ishlamaydigan holat:** `EXPLAIN SELECT * FROM abituriyent WHERE pasport LIKE '%777777';` — Seq Scan. "Ko'rsatkichda so'z oxiri bo'yicha qidirib bo'lmaydi."

## Ilova D · Bilmagan savolga

- "Yaxshi savol. Keling, hozir bazada sinab ko'ramiz" — JOIN va EXPLAIN haqidagi ko'p savolga javobni so'rovni bajarib topish mumkin.
- "Xato matnini LMS forumiga yozing — ko'rib javob beraman."
- Taxmin qilib javob bermang: noto'g'ri javob keyin talabaning boshida qoladi.
