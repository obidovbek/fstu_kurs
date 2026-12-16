# MB 3-amaliy — o'qituvchi uchun tayyorgarlik matni

Bu matn sizning o'zingiz uchun, talabalarga berilmaydi. Maqsad — har bir so'rovni bemalol tushuntirib berish, talabalarning "nega?" degan savollariga javob topish va LeetCode masalalarini oldindan o'zingiz yechib qo'yish.

Darsdan bir kun oldin shunday qiling:
1. Shu matnni o'qing — 40 daqiqa.
2. pgAdmin'da `karimov_dokon` bazasini oching, L-blokni (LeetCode jadvallari) bajaring, keyin 1–12-bloklarni bittadan bajarib chiqing — 25 daqiqa. Har so'rov ostidagi izohdagi natija bilan solishtiring. Oxirida `DROP TABLE buyurtma;` — darsda 1-blokni talabalar bilan birga qayta bajarasiz. L-blok jadvallari qolsin.
3. leetcode.com/problems/find-customer-referee sahifasini oching, tilni PostgreSQL qiling va o'z yechimingizni **Run** qilib ko'ring. Sayt qanday ishlashini bir marta ko'rgan bo'lasiz — darsda talabalar shu haqda so'raydi.

---

## 1. Bugungi dars nima haqida

2-amaliyda jadval qurdik va ma'lumot kiritdik. Lekin ma'lumot kiritish uchun yig'ilmaydi — undan javob olish uchun yig'iladi. Bugun bazaga savol berishni o'rganamiz: SQL'da eng ko'p ishlatiladigan buyruq SELECT, va ishda dasturchi vaqtining katta qismini aynan shunday so'rovlarga sarflaydi.

Darsni uch qismga bo'lib tasavvur qiling:

| Qism | Savol | Slaydlar |
|---|---|---|
| Filtr | Kerakli qatorlarni qanday topamiz? | sl. 5–19 |
| Hisobot | Ko'p qatordan bitta javob — qancha, nechta, o'rtacha? | sl. 20–26 |
| Mashq | Notanish jadvalga so'rovni o'zim yoza olamanmi? | sl. 27–31 |

Vaqtingiz juda kam bo'lsa, mana shu beshta narsani biling — darsni o'tasiz:
1. So'rov shu tartibda yoziladi: SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT. Baza esa boshqa tartibda bajaradi: FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY, LIMIT.
2. AND OR'dan oldin bajariladi. Ikkalasi aralashsa — qavs qo'yiladi.
3. NULL — "qiymat noma'lum". `= NULL` hech qachon ishlamaydi, faqat `IS NULL`. `<> 'X'` ham NULL qatorlarni o'tkazmaydi.
4. Agregat funksiya ko'p qatordan bitta son chiqaradi; GROUP BY bilan — har guruhga bittadan. SELECT'dagi har bir ustun yo GROUP BY'da turadi, yo agregat ichida.
5. WHERE qatorlarni tanlaydi (guruhlashdan oldin), HAVING — guruhlarni (guruhlashdan keyin).

---

## 2. Bugungi baza: onlayn do'kon (sl. 5)

**Nega o'z jadvallari emas.** Talabalarning 2-amaliydagi jadvallari har xil: kimda mehmonxona, kimda lombard, ba'zilarida umuman yo'q. Darsda hamma bir xil ma'lumotda ishlasa, natijalarni solishtirish mumkin: "Menda 11 qator chiqdi" — "Menda ham". Shuning uchun alohida `familiya_dokon` bazasi va bitta tayyor jadval. Alohida baza bo'lgani uchun `DROP TABLE buyurtma` kimningdir uy vazifasidagi xuddi shunday nomli jadvalini o'chirib yubormaydi.

**Jadval ataylab "noto'g'ri" loyihalangan.** Kuchli talaba so'rashi mumkin: "1-ma'ruzada normallashtirish dedingiz, bu jadvalda mijoz va shahar takrorlanyapti-ku?" To'g'ri. Haqiqiy do'konda mijozlar, mahsulotlar va buyurtmalar alohida jadvalda bo'ladi. Bugun ataylab bitta jadval — e'tibor so'rovning o'zida bo'lsin. Javob: "To'g'ri payqadingiz. Ertaga JOIN mavzusida xuddi shu ma'lumotni uchta jadvalga ajratib, qayta bog'laymiz."

**Ustunlar.** `narx` — bitta donasining narxi, `soni` — nechta; buyurtma summasi = `narx * soni` (guruch 2 qop — 190 000). `promokod` — chegirma kodi, 30 tadan 21 tasida yo'q (NULL). `holat` — yetkazildi, kutilmoqda yoki bekor.

**Raqamlar — yoningizda tursin:**
- 30 buyurtma, 12 mijoz, 6 shahar, 6 kategoriya; sanalar — 2026-11-02 dan 2026-12-12 gacha (noyabr — 18 ta, dekabr — 12 ta).
- Holat: yetkazildi 22, kutilmoqda 5, bekor 3.
- To'lov: Click 11, Payme 11, Naqd 8.
- Promokod: YANGI10 — 4 ta, SALE11 — 5 ta (hammasi 11.11 da), NULL — 21 ta.
- Shaharlar: Toshkent 9, Farg'ona 5, Samarqand 5, Andijon 4, Namangan 4, Buxoro 3.
- Eng qimmati iPhone 15 (11 900 000), eng arzoni choy (32 000).

**Ma'lumot darsga moslab tuzilgan.** Har bir "qiziq" natija oldindan o'ylangan: 45 000 so'mlik paypoq qavs tuzog'ida chiqib qoladi; `'Samsung%'` qidiruvida kir yuvish mashinasi ham bor; 500 000 so'mlik dazmol BETWEEN chegarasida turibdi; Click va Payme soni teng, lekin summasi ikki barobar farq qiladi; bitta iPhone o'rtacha narxni buzadi; Buxoro "5 milliondan oshgan shaharlar" ro'yxatiga bitta muzlatkich bilan kiradi. Bularni darsda "tasodifan topgandek" ko'rsating — talabalar uchun shunisi qiziq.

**Ismlar o'ylab topilgan, narxlar taxminiy.** Talaba "iPhone hozir bundan qimmat" desa: "Bo'lishi mumkin, narxlar taxminiy. Bizga so'rov muhim."

**1-blokni tarqatish.** 1-blok 3 987 belgi — BBB chatiga sig'adi. Chat kesib qo'ysa (oxirgi qatorlar yo'q bo'lsa, pgAdmin `syntax error at end of input` beradi), Umumiy qaydlar (Shared notes) ga joylang. Natijada pastda `INSERT 0 30` chiqishi kerak. Bu yerda ko'p kutmang: 2 daqiqadan keyin davom eting, ulgurmaganlar ekraningizga qarab tursin.

---

## 3. SELECT va FROM (sl. 4, 6)

**SQL — "nima kerak" tili, "qanday qilish" tili emas.** Siz natijani tasvirlaysiz, qanday topishni baza o'zi hal qiladi. O'xshatish: taksi chaqirganda manzilni aytasiz, yo'lni haydovchi tanlaydi. Shuning uchun SQL inglizcha gapga o'xshaydi: "select name from customers where city is Tashkent".

Tarixdan bir gap, so'rashsa: SQL 1970-yillarda IBM'da paydo bo'lgan, avvalgi nomi SEQUEL edi. Shuning uchun ko'pchilik "sikvel" deb o'qiydi, ba'zilar "es-kyu-el". Ikkalasi ham to'g'ri.

**`SELECT *`** — hamma ustun. Darsda qulay, lekin haqiqiy loyihada jadvallarda 30–50 ustun bo'ladi; keraklisini yozish odat bo'lsin. "Do'kondan bitta non olish uchun butun peshtaxtani uyga olib ketmaysiz."

**Hisoblangan ustun.** `narx * soni AS summa` — bazada bunday ustun yo'q, u har safar hisoblanadi. Excel'dagi formula bilan solishtiring: katakda `=B2*C2` turadi, natija ko'rinadi. `AS` — natijadagi ustunga nom. `AS` so'zini tashlab ketsa ham bo'ladi (`narx * soni summa`), lekin yozilgani o'qishga oson.

Nomda bo'shliq yoki katta harf kerak bo'lsa — qo'sh qo'shtirnoq: `AS "Umumiy summa"`. Bu talabalarga qo'shtirnoqlar farqini tushuntirish uchun yaxshi joy: **'bittalik' — matn uchun, "qo'sh" — nom uchun**. Shuning uchun `WHERE shahar = "Toshkent"` xato beradi: baza "Toshkent" degan ustun qidiradi (`column "Toshkent" does not exist`).

**DISTINCT** takrorlarni olib tashlaydi. Muhim nozik joy: DISTINCT bitta ustunga emas, butun qatorga ta'sir qiladi. `SELECT DISTINCT shahar` — 6 qator, `SELECT DISTINCT shahar, tolov` — 17 qator (shahar va to'lov juftlari). Talaba "DISTINCT shahar, tolov da shaharlar takrorlandi-ku" desa — shu sabab.

DISTINCT natijasidagi tartib sizda va talabalarda har xil chiqishi mumkin (PGlite'da Buxoro birinchi chiqdi). ORDER BY yozilmasa, baza tartibni va'da qilmaydi.

---

## 4. WHERE (sl. 7)

WHERE — elak: har bir qator tekshiriladi, shart "ha" bo'lsa o'tadi. Taqqoslash belgilari maktab matematikasidan tanish: `=`, `<>`, `>`, `<`, `>=`, `<=`. "Teng emas" ikki xil yoziladi: `<>` (SQL standarti) va `!=` (PostgreSQL ham, MySQL ham tushunadi).

**Qo'shtirnoq qoidasi.** Matn va sana — 'bittalik qo'shtirnoqda', son — qo'shtirnoqsiz. Son bo'shliq bilan yozilsa (`narx > 1 000 000`), baza `syntax error at or near "000"` beradi. O'zbekcha apostrof — 2-amaliydagidek, ikki marta: `'Farg''ona'`.

**Sana doim yil-oy-kun:** `'2026-11-11'`. Sizning serveringizda `datestyle = 'iso, dmy'`, shuning uchun `'11.11.2026'` ham ishlaydi. Lekin talabaning kompyuterida sozlama boshqacha bo'lishi mumkin: `'02.03.2026'` bir joyda 2-mart, boshqa joyda 3-fevral bo'lib o'qiladi. Eski qo'llanmada (`MB/4-dars/4-Amaliy.pdf`) aynan `'02/03/1970'` ko'rinishida yozilgan — shuning uchun biz faqat ISO shaklni ko'rsatamiz.

**Matn harfma-harf taqqoslanadi.** `kategoriya = 'telefon'` — 0 qator, chunki jadvalda `'Telefon'`. Xato yo'q, natija bo'sh — bu eng ko'p "nega chiqmayapti?" degan savolning sababi.

**WHERE faqat siz aytganni tekshiradi.** `narx >= 5000000` natijasida Galaxy S24 ham bor, garchi u bekor qilingan bo'lsa ham. Shu yerda hayotiy gap: "Hisobot so'rashganda doim o'ylang — bekor bo'lganlar kiradimi?" Bu keyinroq GROUP BY'da yana chiqadi.

**11.11.** 11-noyabr — onlayn do'konlarda katta chegirmalar kuni, bizning ma'lumotda o'sha kuni 5 ta buyurtma, hammasi SALE11 promokodi bilan. Talabalarga tanish voqea — so'rovni "jonli" qiladi.

---

## 5. AND, OR, NOT va qavs (sl. 8, 10–11)

- **AND** — ikkala shart ham: "arzon VA sifatli".
- **OR** — kamida bittasi: "Click YOKI Payme".
- **NOT** — teskarisi. `NOT holat = 'bekor'` va `holat <> 'bekor'` — bir xil, 27 ta.

Natijalar: Toshkent AND Click — 5; Kitob OR Telefon — 11 (5 kitob + 6 telefon); bekor bo'lmaganlar — 27.

**Kuryer kechikkan buyurtmalar** (sl. 8 pastida). Dars 14-dekabrda. 8-dekabr va undan oldin berilgan, lekin hali "kutilmoqda" turgan buyurtmalar — 24, 25, 26. "Do'kon operatori har kuni ertalab xuddi shunday ro'yxatni oladi va mijozlarga qo'ng'iroq qiladi." Kuchli talabaga: hayotda sana qo'lda yozilmaydi, `sana <= CURRENT_DATE - 6` — bugungi sanadan hisoblaydi (14-dekabrda xuddi shu 3 qatorni beradi).

**Qavs tuzog'i — darsning birinchi "aha" joyi.** Savol: Toshkent yoki Samarqanddan kelgan, 1 milliondan qimmat buyurtmalar.

- A (qavssiz) — **11 qator**: Toshkentning hammasi (9 ta, 45 000 so'mlik paypoq ham) + Samarqandning 1 mln dan qimmat 2 tasi (Galaxy A15, noutbuk).
- B (ikkala shahar AND bilan) — **0 qator**: bitta buyurtma bir vaqtda ikki shaharga bormaydi. Bu ham tipik xato: o'zbekcha "Toshkent va Samarqanddan" deymiz, lekin SQL'da bu OR.
- C (qavs bilan) — **5 qator**: Toshkentdan 3 ta (Redmi Note 13, iPhone 15, Galaxy S24) + Samarqanddan 2 ta.

Nega A shunday? AND OR'dan kuchliroq bog'laydi, xuddi ko'paytirish qo'shishdan kuchliroq: 2 + 3 × 4 = 14, 20 emas. Baza A ni shunday o'qiydi: `shahar = 'Toshkent' OR (shahar = 'Samarqand' AND narx > 1000000)`. Ustuvorlik tartibi: NOT, keyin AND, keyin OR.

Tushuntirishning eng oson yo'li — paypoqqa ishora qilish: "45 000 so'm 1 milliondan qimmatmi? Yo'q. Unda nega chiqdi?" Shundan keyin qoida o'z-o'zidan esda qoladi: **AND va OR aralashsa — qavs**. Yoki IN bilan yozing — unda qavs muammosi umuman yo'q.

---

## 6. IN va BETWEEN (sl. 12)

**IN** — ro'yxatdagi qiymatlardan biri, bir nechta OR'ning qisqa yozilishi. Vodiy (Andijon, Namangan, Farg'ona) — 13 ta (4 + 4 + 5). Saytdagi "Brend: Samsung, Xiaomi" belgilash katakchalari — aynan IN.

`NOT IN ('Toshkent')` — 21 ta, viloyatlar.

Bilib qo'ying (darsda aytish shart emas): NOT IN ro'yxatida NULL bo'lsa, natija har doim bo'sh. `buyurtma_id NOT IN (1, 2, NULL)` — 0 qator, chunki "3 NULL'ga teng emasmi?" degan savolga baza "bilmayman" deydi. 4-amaliyda ichki so'rov bilan NOT IN yozilganda bu haqiqiy muammoga aylanadi.

**BETWEEN** — oraliq, **chegaralar ham kiradi**: `narx BETWEEN 100000 AND 500000` — bu `narx >= 100000 AND narx <= 500000`. 500 000 so'mlik dazmol chiqdi — talabalarga shuni ko'rsating. Natija: 6 ta (dazmol, asal, SQL kitobi, sichqoncha, powerbank, choynak).

Ikki nozik joy:
- Tartib muhim: `BETWEEN 500000 AND 100000` — 0 qator, xato ham bermaydi. Avval kichigi, keyin kattasi.
- Sana bilan: `sana BETWEEN '2026-11-01' AND '2026-11-30'` — 18 ta. Bizda `sana` — DATE, shuning uchun 30-noyabr to'liq kiradi. Agar ustun vaqt bilan saqlansa (TIMESTAMP), 30-noyabr soat 15:00 dagi buyurtma tushib qoladi — `'2026-11-30'` yarim tunni bildiradi. Shuning uchun ishda ko'pincha `sana >= '2026-11-01' AND sana < '2026-12-01'` yoziladi. Talaba so'rasa ayting, o'zingiz boshlamang.

---

## 7. LIKE (sl. 13)

LIKE — shablon bo'yicha qidirish:
- `%` — istalgancha belgi, umuman bo'lmasligi ham mumkin: `'Samsung%'` — Samsung bilan boshlanadi, `'%kg'` — kg bilan tugaydi (guruch va asal, 2 ta), `'%Galaxy%'` — ichida Galaxy bor (3 ta).
- `_` — aynan bitta belgi: `'Shap_a'` — Shapka.

**Kir yuvish mashinasi.** `LIKE 'Samsung%'` — 4 qator, ulardan biri "Samsung kir yuvish mashinasi". Talabalarga: "Telefon qidirdik — kir yuvish mashinasi chiqdi. LIKE so'zni ko'radi, ma'noni emas." Uzum'da "samsung" deb qidirsangiz ham shunday bo'ladi — shuning uchun saytlarda yonida kategoriya filtri turadi: `AND kategoriya = 'Telefon'` — 3 ta.

**Katta-kichik harf.** PostgreSQL'da LIKE harfni farqlaydi: `LIKE 'samsung%'` — 0 qator. `ILIKE` — farqlamaydi, 4 qator. ILIKE faqat PostgreSQL'da bor. MySQL'da oddiy LIKE ham harfni farqlamaydi (standart sozlamada). Ikkala bazada bir xil ishlaydigan yo'l: `LOWER(mahsulot) LIKE 'samsung%'` — 4 qator.

**Qidiruv tezligi haqida** (so'rashsa): `'Samsung%'` kabi boshi aniq shablonda baza indeksdan foydalana oladi, `'%Galaxy%'` da esa butun jadvalni ko'rib chiqadi. Million qatorli jadvalda farq sezilarli. Indekslar — 2-ma'ruza mavzusi. Katta saytlar qidiruv uchun alohida tizim ishlatadi (sl. 2 dagi izoh shu haqda).

---

## 8. NULL (sl. 14–17)

**NULL nima.** NULL — "qiymat yo'q, noma'lum". U 0 ham emas, bo'sh matn ('') ham emas. Eng yaxshi o'xshatish — jurnal: 0 ball olgan talaba va hali baholanmagan talaba — boshqa-boshqa narsa. Birinchisi ma'lum (0), ikkinchisi noma'lum (NULL). Promokodda ham shunday: NULL — "mijoz promokod kiritmagan".

**Uch qiymatli mantiq.** SQL'da shart uch xil natija beradi: ha (TRUE), yo'q (FALSE) va bilmayman (UNKNOWN). NULL bilan har qanday taqqoslash — "bilmayman": `NULL = 'YANGI10'`, `NULL <> 'YANGI10'`, hatto `NULL = NULL` ham. WHERE esa faqat "ha" bo'lgan qatorni o'tkazadi. Shuning uchun:
- `promokod = NULL` — 0 qator, xato ham yo'q (so'rovnoma 2 shu haqda; ko'pchilik "21 ta" yoki "xato" deb belgilaydi).
- `SELECT NULL = NULL;` — natija `[null]`. "Ikki noma'lum narsa teng ekanini baza ham bilmaydi: ikki xil odamning yoshini bilmasangiz, ular tengdosh deya olmaysiz."
- To'g'ri tekshiruv — `IS NULL` (21 ta) va `IS NOT NULL` (9 ta).

**NULL tuzog'i (sl. 16) — darsning ikkinchi "aha" joyi.** Savol: YANGI10 promokodi ishlatilmagan buyurtmalar. YANGI10 — 4 ta, demak kutamiz 26. `WHERE promokod <> 'YANGI10'` — **5 qator**, faqat SALE11'lar. Promokodsiz 21 ta buyurtma uchun shart "bilmayman" bo'ldi va ular tushib qoldi. To'g'risi: `WHERE promokod <> 'YANGI10' OR promokod IS NULL` — 26.

Talabalarga qisqa qoida: **"teng emas" shartini yozganda — ustunda NULL bormi, o'ylang.** Hayotiy misol: "Toshkentdan bo'lmagan mijozlar" desangiz, shahri yozilmagan mijozlar ham ro'yxatdan tushib qoladi — reklama ularga bormaydi.

Kuchli talabaga: PostgreSQL'da bunga maxsus yozuv bor — `promokod IS DISTINCT FROM 'YANGI10'` (NULL'ni oddiy qiymatdek taqqoslaydi), natija ham 26.

**NULL agregat va saralashda:**
- `COUNT(promokod)` — 9: COUNT ustun nomi bilan NULL'larni sanamaydi. `COUNT(*)` — 30.
- AVG, SUM, MIN, MAX ham NULL'ni o'tkazib yuboradi: 90, 80 va NULL baholarning o'rtachasi — 85 (56,7 emas).
- ORDER BY'da PostgreSQL NULL'larni o'sish tartibida oxiriga, kamayish tartibida boshiga qo'yadi (`ORDER BY promokod DESC` — birinchi bo'lib promokodsizlar). MySQL — teskarisi. Kerak bo'lsa: `ORDER BY promokod NULLS LAST`.
- Ko'rsatish uchun: `COALESCE(promokod, 'yo''q')` — NULL o'rniga "yo'q" yozadi.

**LeetCode 584 (sl. 17)** — aynan shu tuzoq, quyida 13-bo'limda.

---

## 9. ORDER BY va LIMIT (sl. 18–19)

- `ORDER BY narx` — o'sish tartibi (ASC, yozmasa ham shunday), `ORDER BY narx DESC` — kamayish.
- Bir nechta ustun: `ORDER BY shahar, narx DESC` — avval shahar alifbo bo'yicha, bitta shahar ichida — qimmatidan arzoniga. Telefon kontaktlari familiya, keyin ism bo'yicha saralangani kabi.
- **ORDER BY yozilmasa, tartib kafolatlanmaydi.** 2-amaliyda UPDATE'dan keyin qator jadval oxiriga "tushib qolgani" esingizdami — sababi shu. Kichik jadvalda tartib ko'pincha kiritilgan tartibga o'xshaydi, lekin bunga ishonib bo'lmaydi.

**LIMIT** — natijadan nechta qator olish. `ORDER BY narx DESC LIMIT 3` — "eng qimmat 3 ta" (yetkazilganlar ichida: iPhone 15, Lenovo noutbuk, kir yuvish mashinasi). Yozilish tartibi ham, bajarilish tartibi ham bir xil: avval saralanadi, keyin kesiladi. ORDER BY'siz LIMIT 3 — "eng qimmat 3 ta" emas, "qaysidir 3 ta".

**Sahifalash** (Uzum'dagi "keyingi sahifa"): `LIMIT 3 OFFSET 3` — 4–6-o'rinlar (Artel muzlatkich, Redmi Note 13, Galaxy A15). Saytda: `LIMIT 20 OFFSET 20` — 2-sahifa.

Boshqa bazalarda: SQL standartida `FETCH FIRST 3 ROWS ONLY` (PostgreSQL ham tushunadi), MS SQL Server'da `SELECT TOP 3 ...`. Testda shu so'ralishi mumkin.

Bir xil qiymatlar haqida: ikki Galaxy A15 bir xil narxda (2 190 000) — LIMIT chegarasiga ikkalasi tushsa, qaysi biri olinishi tasodifiy. Kafolat kerak bo'lsa, ikkinchi saralash ustuni qo'shiladi: `ORDER BY narx DESC, buyurtma_id`. Darsdagi `ORDER BY buyurtmalar DESC, shahar` lar shu sababli yozilgan.

**LeetCode 620 (sl. 19)** — `%` belgisi: bo'linmaning qoldig'i. 7 % 2 = 1 — toq, 8 % 2 = 0 — juft. MySQL'da `MOD(id, 2) = 1` ham bor. Yechim 13-bo'limda.

---

## 10. Agregat funksiyalar (sl. 20)

Agregat funksiya ko'p qatordan bitta qiymat chiqaradi:

| Funksiya | Nima beradi | Bizda |
|---|---|---|
| `COUNT(*)` | qatorlar soni | 30 |
| `SUM(narx * soni)` | yig'indi | 56 104 000 |
| `AVG(narx)` | o'rtacha | 1 860 366,67 |
| `MIN(narx)` / `MAX(narx)` | eng kichik / eng katta | 32 000 / 11 900 000 |

**COUNT'ning uch xili** — testda ko'p so'raladi:
- `COUNT(*)` — hamma qator: 30.
- `COUNT(promokod)` — promokod NULL bo'lmagan qatorlar: 9.
- `COUNT(DISTINCT mijoz)` — har xil mijozlar: 12. `COUNT(DISTINCT shahar)` — 6, `COUNT(DISTINCT promokod)` — 2.

**ROUND.** `AVG(narx)` pgAdmin'da `1860366.666666666667` bo'lib chiqadi — `ROUND(AVG(narx))` butun songa yaxlitlaydi (1 860 367), `ROUND(AVG(narx), 2)` — ikki xona (1860366.67).

**O'rtacha aldaydi.** O'rtacha narx 1,86 million, lekin 30 tadan 20 tasi 1 milliondan arzon. Medianasi (o'rtadagi qiymat) — atigi 380 000. Bitta 11,9 millionlik iPhone o'rtachani yuqoriga tortib ketdi. Talabalarga: "O'rtacha maosh haqidagi yangilikni o'qib, 'menga shuncha bermaydi-ku' deysiz. Sababi shu: bir nechta juda katta maosh o'rtachani ko'taradi. Xonaga bitta millioner kirsa, xonadagilarning 'o'rtacha boyligi' birdan oshadi, lekin hech kim boyib ketmaydi." Mediana PostgreSQL'da: `percentile_cont(0.5) WITHIN GROUP (ORDER BY narx)` — bu darsda shart emas, so'rashsa ayting.

**Butun sonli bo'lish** (o'zingiz bilib qo'ying, uy vazifasida chiqadi): `SUM(narx) / COUNT(*)` — 1860366, kasr qismi yo'qoladi, chunki ikkala son butun. PostgreSQL'da `7 / 2 = 3`, `7.0 / 2 = 3.5`. O'rtacha uchun AVG ishlating.

**Bo'sh to'plam.** `WHERE shahar = 'Xiva'` — mos qator yo'q. Shunda `COUNT(*)` — 0, lekin `SUM(narx)` — NULL (0 emas). Hisobotda "jami: [null]" chiqsa — sababi shu; kerak bo'lsa `COALESCE(SUM(narx), 0)`.

**GROUP BY'siz agregat va oddiy ustun birga bo'lmaydi.** `SELECT mijoz, COUNT(*) FROM buyurtma;` — xato (`must appear in the GROUP BY clause...`): COUNT 30 qatorni bitta qilib qo'ydi, mijoz esa 30 ta — qaysi birini yozay? Bu 23-slayddagi qoidaning eng oddiy ko'rinishi.

---

## 11. GROUP BY (sl. 21–23)

**Uyumlar.** GROUP BY qatorlarni bir xil qiymat bo'yicha uyumlarga ajratadi, keyin agregat har uyumda alohida hisoblanadi. O'qituvchi misoli: imtihon qog'ozlarini guruhlar bo'yicha uch uyumga ajratasiz, keyin har uyumni sanaysiz. Natijada har uyumga bitta qator.

Savolda "har bir … bo'yicha", "… kesimida", "qaysi … ko'p" degan so'z bo'lsa — deyarli doim GROUP BY. Talabalarga shu belgini o'rgating.

**Click mi, Payme mi?** Soni bo'yicha durang — 11 ga 11, summasi bo'yicha Payme ikki barobardan ko'p: 38 297 000 ga 16 959 000. Naqd — 8 ta, hammasi mayda xarid (848 000). Asosiy gap: **nimani o'lchasangiz, g'olib shunga qarab o'zgaradi.** Marketing bo'limi "eng ko'p ishlatiladigan" desa sonini, moliya bo'limi summasini so'raydi — ikkalasi ham to'g'ri, lekin javoblari har xil.

Kuchli talaba "bekor qilinganlar ham qo'shildi-ku" desa — juda yaxshi savol. Bekorlarsiz (`WHERE holat <> 'bekor'`): Payme 11 ta — 38 297 000 (o'zgarmadi), Click 9 ta — 6 469 000, Naqd 7 ta — 670 000. Click'ning summasi 2,6 barobar kamaydi: bekor qilingan 9,8 millionlik Galaxy S24 Click'da edi. "Bitta 'bekor' qator hisobotni butunlay o'zgartirdi — shuning uchun hisobotda doim holatni o'ylang."

**WHERE + GROUP BY** (sl. 22): kategoriya bo'yicha savdo, faqat yetkazilganlar. Tartib: avval WHERE 8 ta qatorni (bekor va kutilayotganlar) chiqarib tashlaydi, keyin qolgan 22 tasi uyumlanadi. Telefon 18 190 000 bilan birinchi, kitob oxirgi (329 000). Shahar bo'yicha soni: Toshkent 9, Farg'ona va Samarqand 5 tadan, Andijon va Namangan 4 tadan, Buxoro 3.

**Ikki ustun bo'yicha** (so'rashsa): `GROUP BY shahar, tolov` — har shahar va to'lov jufti alohida uyum. Toshkentda: Click 5, Payme 3, Naqd 1.

**NULL ham guruh bo'ladi:** `GROUP BY promokod` — SALE11 5, YANGI10 4 va alohida qator — NULL 21. WHERE'dan farqli o'laroq GROUP BY NULL'larni tashlab yubormaydi, bitta uyumga yig'adi.

**Ataylab xato (sl. 23).** `SELECT shahar, mahsulot, COUNT(*) ... GROUP BY shahar` — `column "buyurtma.mahsulot" must appear in the GROUP BY clause or be used in an aggregate function`. Tushuntirish: Toshkent uyumida 9 ta buyurtma, 9 xil mahsulot. Natijada Toshkentga bitta qator tegadi — qaysi mahsulotni yozay? Baza taxmin qilmaydi. Ikki tuzatish: `mahsulot` ni GROUP BY'ga qo'shish (unda har shahar-mahsulot jufti alohida) yoki SELECT'dan olib tashlash. Yoki agregat ichiga olish: `MAX(mahsulot)` — lekin bu ma'nosiz bo'lishi mumkin.

**MySQL haqida.** Eski MySQL'da (5.7 dan oldin) bunday so'rov xato bermasdi va mahsulot o'rniga tasodifiy qiymat qaytarardi. Hozirgi MySQL'da standart sozlama (ONLY_FULL_GROUP_BY) xuddi PostgreSQL'dagidek xato beradi. Internetdagi eski misollarda shunday so'rovlarni ko'rsangiz — sababi shu.

---

## 12. HAVING va bajarilish tartibi (sl. 24–26)

**HAVING — guruhlar uchun WHERE.** Doimiy mijozlar (3+ buyurtma): `GROUP BY mijoz HAVING COUNT(*) >= 3` — Aziz K. (4), Dilnoza R., Jasur T., Kamola H., Madina Y. (3 tadan). Hayotiy qismi: "Do'kon ularga keshbek yoki shaxsiy promokod yuboradi." Talabalar ilovalardagi "Siz bizning doimiy mijozimizsiz" degan xabarni ko'rgan — orqasida xuddi shunday so'rov.

`WHERE COUNT(*) >= 3` — `aggregate functions are not allowed in WHERE`. Sababi bajarilish tartibida: WHERE guruhlashdan **oldin** ishlaydi, u paytda hali uyum ham, COUNT ham yo'q.

**Olma va savat** (slayddagi o'xshatish): bozorda olma terayapsiz. Chirigan olmani savatga solmaysiz — bu WHERE, har bir olmaga qaraysiz. Keyin savatlarni tortib, 5 kg dan og'irini olasiz — bu HAVING, endi savatga qaraysiz. Bitta so'rovda ikkalasi ham bo'lishi mumkin.

| | WHERE | HAVING |
|---|---|---|
| Nimani tanlaydi | qatorlarni | guruhlarni |
| Qachon | guruhlashdan oldin | guruhlashdan keyin |
| COUNT, SUM ichida | bo'lmaydi | bo'ladi |

Qoida: qatorga oid shart — WHERE'ga, guruh natijasiga oid shart (COUNT, SUM...) — HAVING'ga. `HAVING shahar = 'Toshkent'` ham ishlaydi, lekin bu WHERE'ning ishi: avval keraksiz qatorlarni olib tashlash tezroq.

**Hammasi bitta so'rovda (sl. 26).** Yetkazilgan buyurtmalar bo'yicha savdosi 5 milliondan oshgan shaharlar: Toshkent 15 260 000 (5 ta), Samarqand 9 844 000 (5), Farg'ona 6 979 000 (3), Buxoro 6 061 000 (3). Andijon (1 375 000) va Namangan (2 290 000) o'tmadi. Buxoroning qiziq joyi: uchta buyurtmadan biri — 5,9 millionlik muzlatkich, qolgan ikkitasi choy va kitob. "Bitta katta xarid butun shaharni ro'yxatga kiritdi" — AVG haqidagi gapni eslating.

**Bajarilish tartibi.** Baza so'rovni yozilgan tartibda emas, bunday bajaradi:

1. FROM — qaysi jadval
2. WHERE — qatorlarni elaydi
3. GROUP BY — uyumlarga ajratadi
4. HAVING — uyumlarni elaydi
5. SELECT — ustunlarni hisoblaydi, nom beradi (`AS`)
6. ORDER BY — saralaydi
7. LIMIT — kesadi

Bu tartib bir nechta "sirli" xatoni tushuntiradi:
- `WHERE summa > 1000000` — `column "summa" does not exist`: WHERE 2-qadamda, `summa` degan nom esa 5-qadamda paydo bo'ladi. To'g'risi — ifodaning o'zi: `WHERE narx * soni > 1000000` (10 qator).
- ORDER BY'da esa nom ishlaydi (`ORDER BY savdo DESC`) — u 6-qadamda, nom allaqachon bor.
- HAVING'da ham nom ishlamaydi: `HAVING buyurtmalar >= 10` — `column "buyurtmalar" does not exist`, `HAVING COUNT(*) >= 10` yozish kerak. MySQL bu yerda erkinroq — HAVING'da nomni qabul qiladi, shuning uchun internetdagi MySQL misollari PostgreSQL'da ishlamasligi mumkin.
- PostgreSQL GROUP BY'da SELECT'dagi nomni qabul qiladi (`GROUP BY oy`) — bu standartdan chekinish, lekin qulay.

Muhim aniqlik: bu — mantiqiy tartib. Baza ichida optimizator ishni boshqacha tartibda bajarishi mumkin, lekin natija va nomlarning "ko'rinishi" shu tartib bo'yicha bo'ladi. Talabaga shuni bilish kifoya.

---

## 13. LeetCode masalalari

**Sayt haqida.** leetcode.com — dasturchilar ishga kirish suhbatiga tayyorlanadigan sayt. "SQL 50" — 50 ta SQL masaladan iborat bepul reja; birinchi bo'limi "Select": 1757, 584, 595, 1148, 1683. Ro'yxatdan o'tish bepul. Masala sahifasida tilni tanlash mumkin — MySQL, PostgreSQL, MS SQL Server va boshqalar. **Run** — misoldagi kichik jadvalda sinaydi, **Submit** — yashirin testlarda tekshiradi; "Accepted" — yechim qabul qilindi. Masalada "in any order" deyilgan bo'lsa tartib muhim emas, aks holda shart qanday desa shunday saralash kerak. Natijadagi ustun nomlarini masaladagidek qiling (`AS followers_count`) — bu yaxshi odat.

Darsdagi jadvallar `namoyish.sql` ning L-blokida, hamma yechimlar PostgreSQL 19 da tekshirilgan.

### 1757. Recyclable and Low Fat Products (sl. 9)

**Jadval:** Products (product_id, low_fats, recyclable), qiymatlar 'Y' yoki 'N'.
**Savol:** ham kam yog'li, ham qayta ishlanadigan mahsulotlar.
```sql
SELECT product_id
FROM products
WHERE low_fats = 'Y' AND recyclable = 'Y';
```
Natija: 1, 3. Tipik xato: `low_fats = Y` (qo'shtirnoqsiz) — baza Y degan ustun qidiradi.

### 584. Find Customer Referee (sl. 17)

**Jadval:** Customer (id, name, referee_id) — referee_id: shu mijozni taklif qilgan mijozning id'si, hech kim taklif qilmagan bo'lsa NULL.
**Savol:** id = 2 bo'lgan mijoz taklif **qilmagan** mijozlarning ismlari.
**Tuzoq:** `WHERE referee_id <> 2` — faqat Zack. Will, Jane va Bill'ni hech kim taklif qilmagan (NULL), ular uchun shart "bilmayman" bo'ladi va tushib qoladi.
```sql
SELECT name
FROM customer
WHERE referee_id <> 2 OR referee_id IS NULL;
```
Natija: Will, Jane, Bill, Zack. "Do'stingizni taklif qiling — bonus oling" — talabalar ilovalarda ko'rgan narsa, shuni ayting.

### 620. Not Boring Movies (sl. 19)

**Jadval:** Cinema (id, movie, description, rating).
**Savol:** id'si toq va tavsifi 'boring' bo'lmagan filmlar, reyting bo'yicha kamayish tartibida.
```sql
SELECT *
FROM cinema
WHERE id % 2 = 1 AND description <> 'boring'
ORDER BY rating DESC;
```
Natija: 5 House card 9.1, 1 War 8.9. Tipik xato: ORDER BY'ni unutish yoki ASC tartib. Masalada "Fantacy" xato yozilgan — bu LeetCode'ning o'z misoli, tuzatmang.

### 1729. Find Followers Count (sl. 27 A)

1-amaliyda bu jadvalni diagrammada ko'rganmiz (o'zi bilan bog'langan M:N).
**Savol:** har foydalanuvchining obunachilari soni, user_id bo'yicha tartiblab.
```sql
SELECT user_id, COUNT(follower_id) AS followers_count
FROM followers
GROUP BY user_id
ORDER BY user_id;
```
Natija: (0, 1), (1, 1), (2, 2). Tipik xato: ORDER BY'siz — masala tartibni talab qiladi.

### 596. Classes With at Least 5 Students (sl. 27 B)

**Jadval:** Courses (student, class).
**Savol:** kamida 5 talabasi bor fanlar.
```sql
SELECT class
FROM courses
GROUP BY class
HAVING COUNT(student) >= 5;
```
Natija: Math (6 talaba). Tipik xatolar: `> 5` — "kamida 5" bu `>= 5` (masalaning eski nomi "Classes More Than 5 Students" edi, havola hali ham shunday: classes-more-than-5-students); `WHERE COUNT(...)` — xato.

### 2356. Number of Unique Subjects Taught by Each Teacher (sl. 27 C)

**Jadval:** Teacher (teacher_id, subject_id, dept_id) — bitta o'qituvchi bitta fanni bir nechta bo'limda o'qitishi mumkin.
**Savol:** har o'qituvchi nechta **har xil** fandan dars beradi.
```sql
SELECT teacher_id, COUNT(DISTINCT subject_id) AS cnt
FROM teacher
GROUP BY teacher_id;
```
Natija: (1, 2), (2, 4). Tuzoq: DISTINCT'siz 1-o'qituvchiga 3 chiqadi — u 2-fanni ikki bo'limda o'qitadi va u ikki marta sanaladi.

### Uyga va "vaqt ortsa" uchun

Bular darsda ko'rsatilmaydi, lekin talabalar yechib, savol bilan kelishi mumkin. Hammasi PostgreSQL'da tekshirilgan.

**1148. Article Views I** — o'z maqolasini o'qigan mualliflar, id bo'yicha tartiblab. Jadvalda takror qatorlar bor, shuning uchun DISTINCT:
```sql
SELECT DISTINCT author_id AS id
FROM views
WHERE author_id = viewer_id
ORDER BY id;
```
Natija: 4, 7. Qiziq joyi: WHERE'da ikki ustun bir-biri bilan taqqoslanadi.

**1683. Invalid Tweets** — 15 belgidan uzun tvitlar:
```sql
SELECT tweet_id
FROM tweets
WHERE LENGTH(content) > 15;
```
Natija: 2. MySQL'da `CHAR_LENGTH` yozing: MySQL'da `LENGTH` baytlarni sanaydi, o'zbekcha va ruscha harflarda natija boshqacha chiqadi. PostgreSQL'da `LENGTH` belgilarni sanaydi.

**182. Duplicate Emails** — takrorlangan email'lar:
```sql
SELECT email AS "Email"
FROM person
GROUP BY email
HAVING COUNT(*) > 1;
```
Natija: a@b.com. Hayotda: ro'yxatdan o'tishda "bu email band" — xuddi shu tekshiruv.

**586. Customer Placing the Largest Number of Orders** — eng ko'p buyurtma bergan mijoz:
```sql
SELECT customer_number
FROM orders
GROUP BY customer_number
ORDER BY COUNT(*) DESC
LIMIT 1;
```
Natija: 3. Qiziq joyi: ORDER BY'da agregat ishlatish mumkin. Masalaning qo'shimcha savoli — eng ko'p buyurtma bergan bir nechta mijoz bo'lsa — ichki so'rov bilan yechiladi (4-amaliy).

**1141. User Activity for the Past 30 Days I** — 2019-07-27 da tugaydigan 30 kunlik davrda har kungi faol foydalanuvchilar:
```sql
SELECT activity_date AS day, COUNT(DISTINCT user_id) AS active_users
FROM activity
WHERE activity_date BETWEEN '2019-06-28' AND '2019-07-27'
GROUP BY activity_date;
```
Natija: (2019-07-20, 2), (2019-07-21, 2). Tuzoq: 30 kun 27-iyulni ham o'z ichiga oladi, shuning uchun boshlanishi 28-iyun (29-iyun emas); DISTINCT'siz bir odamning bir kundagi bir nechta harakati alohida sanaladi.

**176. Second Highest Salary** — ikkinchi eng katta maosh, bo'lmasa NULL. Bu 4-amaliyga ko'prik (ichki so'rov):
```sql
SELECT (SELECT DISTINCT salary
        FROM employee
        ORDER BY salary DESC
        LIMIT 1 OFFSET 1) AS "SecondHighestSalary";
```
Natija: 200; jadvalda bitta xodim bo'lsa — NULL. Tashqi SELECT'siz yozilsa, bitta xodimli jadvalda 0 qator qaytadi, masala esa NULL talab qiladi — shuning uchun o'rab yoziladi. Boshqa yo'li: `SELECT MAX(salary) FROM employee WHERE salary < (SELECT MAX(salary) FROM employee);`.

**619. Biggest Single Number** — faqat bir marta uchragan sonlarning eng kattasi, bo'lmasa NULL:
```sql
SELECT MAX(num) AS num
FROM (SELECT num
      FROM mynumbers
      GROUP BY num
      HAVING COUNT(*) = 1) t;
```
Natija: 6 (1-misol), NULL (2-misol). MAX bo'sh to'plamda NULL qaytaradi — 10-bo'limdagi "bo'sh to'plam" fakti aynan shu yerda kerak bo'ladi.

---

## 14. Uy vazifasini tekshirish

Har ishga besh savol — bir daqiqada:
1. 10 ta so'rov bormi, har biri jadvaldagi o'z bandini ishlatadimi (AS, AND, OR/NOT, IN, BETWEEN, LIKE, IS NULL, ORDER BY + LIMIT, agregat, GROUP BY + HAVING)?
2. `-- Savol:` izohidagi savolga so'rov aynan javob beradimi? Ko'p uchraydigan nomuvofiqlik: savolda "har bir mijoz bo'yicha", so'rovda GROUP BY yo'q; savolda "eng qimmat 3 ta", so'rovda ORDER BY yo'q.
3. AND va OR aralash joyda qavs bormi? NULL `IS NULL` bilan tekshirilganmi?
4. Jadvallar talabaning 2-amaliydagi jadvallarimi? Mavzu varianti bilan mosmi?
5. Skrinshotda Query Tool sarlavhasida `familiya_db`, so'rov va natija bitta rasmda.

**Ko'chirma va AI belgilari:**
- So'rovlar talabaning 2-amaliydagi jadvallarida yo'q jadval yoki ustunlarga yozilgan (`employees`, `orders`, `customer_id` — o'zbekcha nomli jadvallar o'rniga). Bunday so'rov uning bazasida ishlamaydi — skrinshotdan tekshiring.
- `-- Natija:` o'rniga "kutilgan natija" yoki natija jadvali matn bilan chizilgan, skrinshot yo'q.
- Izohlar inglizcha va "mukammal", savollar esa sohaga xos emas ("Get all records where...").
- Ikki talabaning savollari va natijalari bir xil — ikkalasiga 0 (topshiriqda yozilgan).

Xato bilan topshirilgan so'rovga darrov 0 qo'ymang: xato xabarini konspektdagi jadvaldan topib, izohga "nima bo'lgan va qanday tuzatiladi" deb yozing. Bu mavzuda xatoning o'zi ham o'rganish.

---

## Ilova A · Lug'at

| O'zbekcha | Inglizcha | Ruscha |
|---|---|---|
| so'rov | query | запрос |
| tanlash (SELECT) | select, selection | выборка |
| shart | condition, predicate | условие |
| saralash | sorting | сортировка |
| o'sish / kamayish tartibi | ascending / descending | по возрастанию / по убыванию |
| guruhlash | grouping | группировка |
| agregat funksiya | aggregate function | агрегатная функция |
| taxallus, ustun nomi (AS) | alias | псевдоним |
| hisoblangan ustun | computed (derived) column | вычисляемый столбец |
| takrorsiz | distinct | уникальные (без повторов) |
| oraliq | range | диапазон |
| shablon | pattern | шаблон |
| qiymat yo'q | NULL | NULL (отсутствие значения) |
| natija to'plami | result set | результирующий набор |
| bajarilish tartibi | logical query processing order | логический порядок выполнения запроса |

## Ilova B · Yakuniy test uchun 15 fakt

1. SELECT so'rovida bandlar shu tartibda yoziladi: SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY.
2. Bajarilish tartibi: FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY.
3. `SELECT *` — jadvaldagi barcha ustunlar.
4. DISTINCT natijadagi takror qatorlarni olib tashlaydi.
5. AND OR'dan oldin bajariladi; tartibni o'zgartirish uchun qavs ishlatiladi.
6. IN — qiymat ro'yxatdagi qiymatlardan biriga tengligini tekshiradi.
7. BETWEEN a AND b chegaralarni ham o'z ichiga oladi.
8. LIKE'da `%` — istalgancha belgi, `_` — bitta belgi.
9. NULL qiymat `IS NULL` / `IS NOT NULL` bilan tekshiriladi; `= NULL` natija bermaydi.
10. ORDER BY standart holatda o'sish tartibida (ASC) saralaydi; DESC — kamayish.
11. `COUNT(*)` barcha qatorlarni sanaydi, `COUNT(ustun)` — shu ustuni NULL bo'lmaganlarini.
12. SUM, AVG, MIN, MAX NULL qiymatlarni hisobga olmaydi.
13. GROUP BY bir xil qiymatli qatorlarni guruhlaydi; SELECT'dagi har bir ustun GROUP BY'da yoki agregat funksiya ichida bo'lishi kerak.
14. HAVING guruhlarga shart qo'yadi; agregat funksiyani WHERE'da ishlatib bo'lmaydi.
15. LIMIT natijadagi qatorlar sonini cheklaydi (MySQL, PostgreSQL); MS SQL Server'da — TOP.

## Ilova C · Vaqt ortsa

Hammasi `karimov_dokon` dagi `buyurtma` jadvalida, natijalar tekshirilgan.

**Bekor qilingan buyurtmalardan qancha pul yo'qotdik?**
```sql
SELECT SUM(narx * soni) AS yoqotilgan
FROM buyurtma
WHERE holat = 'bekor';
```
10 668 000 — deyarli butun savdoning beshdan biri. "Bekor qilish sabablarini o'rganish kerak — bu ham ma'lumotlar bazasining ishi."

**Eng yaxshi 3 mijoz (yetkazilgan buyurtmalar summasi bo'yicha):**
```sql
SELECT mijoz, SUM(narx * soni) AS jami
FROM buyurtma
WHERE holat = 'yetkazildi'
GROUP BY mijoz
ORDER BY jami DESC
LIMIT 3;
```
Sardor B. 11 900 000, Jasur T. 7 575 000, Madina Y. 6 890 000. Taqqoslang: buyurtma soni bo'yicha birinchi — Aziz K. (4 ta), summa bo'yicha u uchlikka ham kirmaydi. Yana "nimani o'lchasangiz".

**Oylar bo'yicha savdo:**
```sql
SELECT EXTRACT(MONTH FROM sana) AS oy,
       COUNT(*)                 AS buyurtmalar,
       SUM(narx * soni)         AS savdo
FROM buyurtma
GROUP BY oy
ORDER BY oy;
```
Noyabr: 18 ta, 41 469 000; dekabr: 12 ta, 14 635 000. Noyabr kuchli — 11.11 va qishki xaridlar.

**Shahar bo'yicha o'rtacha chek:** `SELECT shahar, ROUND(AVG(narx * soni)) AS ortacha_chek FROM buyurtma GROUP BY shahar ORDER BY ortacha_chek DESC;` — Toshkent 2 893 000, Buxoro 2 020 333, Samarqand 1 968 800, Farg'ona 1 625 800, Andijon 891 250, Namangan 617 000. Buxoro ikkinchi — yana o'sha muzlatkich.

**Har kategoriyada eng arzon va eng qimmat:** `SELECT kategoriya, MIN(narx), MAX(narx) FROM buyurtma GROUP BY kategoriya ORDER BY kategoriya;` — masalan, Telefon: 1 450 000 dan 11 900 000 gacha.

## Ilova D · Bilmagan savolga

- "Yaxshi savol. Keling, hozir bazada sinab ko'ramiz" — ko'p savolga javobni so'rovni bajarib topish mumkin, bu talabalarga ham foydali.
- "Xato matnini LMS forumiga yozing — ko'rib javob beraman."
- Taxmin qilib javob bermang: noto'g'ri javob keyin talabaning boshida qoladi.
