# MB 3-amaliy, 2-versiya — SELECT Universitet bazasida: ma'lumot → natija → so'rov

**Qachon:** dushanba, 14.12.2026, 14:10–15:10 (Toshkent vaqti) · BBB: https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23047 (kurs 19).
**Guruhlar:** D8-25 AX, D6-25 DI, D4-25 KI, D2-25 SI, D1-25 ATT, D1A-25 ATT, 2OTD2A-25 SI, 2OTD8A-25 AX, D4A-25 KI
**Materiallar (shu papkada):** `slaydlar.pdf` (55 ta, BBB'ga yuklanadi), `slaydlar.pptx` (tahrirlash uchun), `namoyish.sql` (1–12-bloklar, har so'rov ostida natija va slayd raqami), `yoriqnoma.pdf` (dars paytida yoningizda), `topshiriq.md` (uy vazifasi). Nazariya — `../tayyorgarlik.md` (1-versiya uchun yozilgan, qoidalar bir xil; qaysi bo'limi qaysi slaydga to'g'ri kelishi pastda).
**Dasturdan:** A4 — SELECT: WHERE, AND/OR/NOT, IN, BETWEEN, LIKE, ORDER BY, agregat funksiyalar, GROUP BY / HAVING.

## 1-versiyadan farqi

1-versiya (`../`) — onlayn do'kon jadvali, LeetCode masalalari dars ichida. Bu versiyada:
- **Baza — 2-amaliyda qurilgan Universitet:** fakultet, guruh, talaba, fan, baho. Jadvallar o'sha, faqat to'ldirilgan: 12 talaba, 3 guruh, 3 fan, 24 ta baho. Talabalar jadvallarni taniydi — yangi jadvalni tushuntirishga vaqt ketmaydi.
- **Har misol ikki slaydda.** A slayd: 1) ma'lumot — jadval, kerakli qatorlar sariq; 2) kerakli natija; 3) "Qanday yozamiz?" — bo'sh. B slayd: xuddi shu, so'rov va izoh bilan. Talaba avval natijani ko'radi, keyin yozadi; o'zida bajarsa, slayddagi natija bilan solishtiradi.
- **Murakkab joyda misol ko'proq:** WHERE — 4 misol, AND/OR va qavs — 4, NULL — 2, GROUP BY — 3 + ataylab xato, HAVING — 4, hammasi birga — 1.
- **LeetCode darsda yo'q** — uyga, xohlovchilarga (sl. 55). Yechimlari: `../tayyorgarlik.md`, 13-bo'lim.

Dars oxirida talaba uchta narsani qila olsin:
1. Jadvalga va kerakli natijaga qarab so'rov yozadi: `SELECT … FROM … WHERE … ORDER BY`; AND va OR aralashsa qavs qo'yadi, NULL'ni `IS NULL` bilan tekshiradi.
2. COUNT, AVG, MIN, MAX bilan hisoblaydi, GROUP BY bilan "har guruh / har fan / har talaba bo'yicha" hisobot chiqaradi.
3. WHERE va HAVING farqini Karimov misolida tushuntira oladi.

Eng muhim joylar: qavs (sl. 19–20), NULL (sl. 27–30), GROUP BY (sl. 39–45), HAVING (sl. 46–49), hammasi birga (sl. 51–52).

Shu kuni 15:20 va 16:30 da D-guruhlar (kurs 36) darslari bor — oraliqda 10 daqiqa.

---

## A va B slaydlar bilan qanday ishlanadi

1. **A slayd.** Sarlavhadagi savolni o'qing. "1. Ma'lumot"ga ishora qiling: "Sariq — bizga kerakli qatorlar." "2. Kerakli natija": "Mana shu chiqishi kerak. Qanday yozamiz?"
2. **Kuting.** Chatga yozdiriladigan joylar — 9 ta (rejada "chatga" deb belgilangan), har biri 30–40 soniya. Qolganlarida 10 soniya jim turing va B'ga o'ting.
3. **B slayd.** So'rovni band-band o'qing: SELECT — natijadagi ustunlar, FROM — ma'lumot jadvali, WHERE — sariq qatorlarning sharti. Chatdagi birinchi to'g'ri javob egasini ismi bilan ayting.

**pgAdmin'ga 5 marta o'tasiz** (ekranni ulashish → bajarish → to'xtatish): sl. 2 (1-blok), sl. 20 (qavs: A va C), sl. 28 (so'rovnomadan keyin `= NULL`), sl. 45 (ataylab xato), sl. 52 (IT Park). Qolgan natijalar slaydda — pgAdmin'dagi bilan aynan bir xil (hammasi PostgreSQL'da tekshirilgan). Vaqt ortsa, istalgan B slayddagi so'rovni `namoyish.sql` dan olib bajaring — har so'rov ostida slayd raqami bor.

---

## Bugun kechqurun (darsdan oldin)

1. pgAdmin'da **`karimov_univer2`** bazasini yarating (o'z familiyangiz bilan). 2-amaliydagi `karimov_univer` ga tegmang — unda darsda o'zgartirilgan ma'lumot qolgan.
2. Shu bazada `namoyish.sql` ning **1-blokini** bajaring → pastda `INSERT 0 24`. Undan keyingi tekshirish so'rovi → `3 | 3 | 12 | 3 | 24`.
3. **2–12-bloklarni bittadan bajaring** (20 daqiqa): so'rovni belgilang → F5, natijani izohdagi bilan solishtiring. "XATO" deb yozilganlari ataylab xato beradi.
4. Oxirida `DROP TABLE IF EXISTS baho, talaba, fan, guruh, fakultet;` — darsda 1-blokni talabalar bilan birga qayta bajarasiz.
5. `slaydlar.pdf` ni bir marta varaqlang (15 daqiqa): har A slaydda nima deyishingizni o'ylab oling. Nazariyani yangilash kerak bo'lsa — `../tayyorgarlik.md`, 3–12-bo'limlar (xarita pastda).

## Darsdan 15 daqiqa oldin

- BBB'ga kiring, `slaydlar.pdf` ni (**2-versiyadagisini**) yuklang, yozib olishni yoqing.
- pgAdmin ochiq: `karimov_univer2` → **Tools → Query Tool**, shrift 16 (Ctrl + sichqoncha g'ildiragi). `namoyish.sql` Bloknotda.
- 1-blok (2 811 belgi) nusxalashga tayyor. BBB chatiga sig'adi; chat qabul qilmasa — **Umumiy qaydlar** (Shared notes) ga joylang.
- So'rovnomalar uchun **Polling → A/B/C/D** shabloni (4 marta kerak bo'ladi).

---

## Vaqt rejasi (60 daqiqa)

| Vaqt | Slayd | Nima qilinadi |
|---|---|---|
| 0–7 | 1–5 | Kirish, baza (1-blok hamma bilan), umumiy ma'lumot, 3 qadam |
| 7–11 | 6–9 | Ustunlarni tanlash, AS, DISTINCT |
| 11–17 | 10–16 | WHERE: KI-25 (chatga), qarzdorlar (chatga), matn va sana, AND (chatga) |
| 17–24 | 17–21 | "va" → OR, IN, so'rovnoma 1, qavs (pgAdmin) |
| 24–28 | 22–26 | BETWEEN (chatga), LIKE |
| 28–32 | 27–30 | NULL: so'rovnoma 2, `= NULL` (pgAdmin), NULL tuzog'i |
| 32–35 | 31–35 | ORDER BY (chatga), LIMIT |
| 35–38 | 36–38 | Agregat (chatga), COUNT turlari |
| 38–46 | 39–45 | GROUP BY: guruhlar (chatga), fanlar, reyting (chatga), ataylab xato (pgAdmin) |
| 46–51 | 46–50 | HAVING: a'lochilar, so'rovnoma 3, WHERE yoki HAVING |
| 51–56 | 51–52 | Hammasi bitta so'rovda: IT Park (chatga, pgAdmin) |
| 56–60 | 53–55 | Tipik xatolar, so'rovnoma 4, xulosa, uyga |

So'rovnoma javoblari: sl. 19 — **C**, sl. 28 — **B**, sl. 47 — **D**, sl. 54 — **A**.

---

## 0–7 · Kirish va baza (sl. 1–5)

- **sl. 1:** "O'tgan darsda Universitet bazasini qurdik: fakultet, guruh, talaba, fan, baho — va bir nechta qator kiritdik. Bugun jadvallar to'la: 12 talaba, 24 ta baho. Endi ulardan javob olamiz. O'ngda — birinchi savol: KI-25 ro'yxati, uch qator SQL." "Dars yozib olinmoqda."
- **sl. 2:** ekranni ulashing. "Yangi baza ochamiz: `familiya_univer2`. Eskisiga tegmaymiz — unda o'tgan darsda o'chirilgan, o'zgartirilgan qatorlar bor, natijalar slayddagidan farq qiladi." Create oynasini ochib ko'rsating, Cancel: "Menda tayyor." 1-blokni chatga tashlang: "Nusxalang, Query Tool'ga qo'ying, F5. Pastda `INSERT 0 24` chiqsa — chatga '+'." O'zingiz ham bajaring. 2 daqiqadan ko'p kutmang: "Ulgurmaganlar ekranimga qarab tursin, keyin yozib olishdan qaytarasiz." onecompiler'dagilar: 1-blok tepada, so'rov pastida, Run.
- **sl. 3–4 — umumiy ma'lumot:** "Bugungi hamma misol shu ikki slayddagi ma'lumotda. Bir qarab oling." Uchta narsani ko'rsating: Yusupova va Hamidovning telefoni `[null]` — yozilmagan; Iqtisodiyotning dekani ham `[null]`; `baho` jadvalida bitta qator — bitta talabaning bitta fandan bahosi, kimligi o'ngda. Shkala fan dasturidan: 90–100 — 5, 70–89 — 4, 60–69 — 3, 60 dan past — qarzdor.
- **sl. 5:** "Har misol uch qadam: avval ma'lumotga qaraymiz, keyin natijani tasavvur qilamiz, oxirida yozamiz. Birinchi slaydda savol va natija — siz o'ylaysiz, ikkinchisida — yechim. Bazani ochganlar: o'zingizda yozing va slayddagi natija bilan solishtiring. Bir xil chiqsa — so'rovingiz to'g'ri."

## 7–11 · SELECT, AS, DISTINCT (sl. 6–9)

- **sl. 6–7:** "Dekanat telefon qilmoqchi: familiya, ism, telefon kerak. Qatorlar — hammasi, ustunlar — uchtasi (sariq)." `SELECT *` — hamma ustun: "katta jadvalda bunday qilmang, keraklisini yozing". Ustunlar vergul bilan, oxirgisidan keyin vergul yo'q.
- **sl. 8:** "Fan dasturida: 6 kredit — 180 soat. Soat ustuni jadvalda yo'q — hisoblaymiz: `kredit * 30 AS soat`. Excel'dagi formuladek, bazada saqlanmaydi." AS'siz ustun nomi `?column?` bo'ladi.
- **sl. 9** (qisqartirsa bo'ladi): 24 ta sana, aslida uch kun: 10, 11, 12-dekabr. DISTINCT takrorlarni bittaga qisqartiradi.

## 11–17 · WHERE (sl. 10–16)

- **sl. 10 (chatga):** "KI-25 ro'yxati. guruh jadvalidan: KI-25 — guruh_id = 1." Chatda `guruh_id = 'KI-25'` yozganlar bo'ladi — pgAdmin'da `invalid input syntax for type integer: "KI-25"`. "talaba jadvalida guruhning nomi yo'q, raqami bor. Nomi bilan qidirish — ertangi JOIN."
- **sl. 11:** "WHERE har qatorga savol beradi: guruh_id 1 mi? Ha — natijaga, yo'q — o'tkazib yuboradi." 5 qator.
- **sl. 12 (chatga):** "Qarzdorlar — 60 dan past." → **sl. 13:** `ball < 60` → 4 qator: Toshmatov (MB 58), Hamidov (MB 45), Abdullayev (KT 55), Tolipov (Oliy mat. 52). "Hamidov Oliy matematikadan aniq 60 oldi — o'tdi. `<= 60` yozsangiz, u ham qarzdor bo'lib qoladi. Chegarani doim tekshiring."
- **sl. 14:** matn va sana — 'bittalik qo'shtirnoqda', son — qo'shtirnoqsiz. G'ulomov: apostrof ikki marta, `'G''ulomov'` — 2-amaliydagidek. Qo'sh qo'shtirnoq (`"Karimov"`) ustun nomi deb o'qiladi: `column "Karimov" does not exist`. Sana — 'yil-oy-kun': 2007-yilda va keyin tug'ilganlar — Abdullayev, Tolipov.
- **sl. 15 (chatga):** "MB'dan 5 baho: ikkita shart — fan va ball." → **sl. 16:** `fan_id = 1 AND ball >= 90` → Rahimova 92, Ergasheva 95, Sobirova 90. "Ergasheva KT'dan 96 oldi — chiqmaydi, fan boshqa. `> 90` yozsangiz, Sobirova (aniq 90) tushib qoladi."

## 17–24 · OR, IN, qavs (sl. 17–21)

- **sl. 17:** "Ertaga ikki guruh bitta xonada imtihon topshiradi: KI-25 va IQ-24. O'zbekchada 'va'. SQL'da AND yozamizmi?" Chatdan javob kuting (og'zaki ham bo'ladi).
- **sl. 18:** AND → 0 qator: "Bitta talaba bir vaqtda ikki guruhda o'qimaydi. SQL har qatorga alohida savol beradi: 'KI-25 dami **yoki** IQ-24 dami?'" OR → 8. `IN (1, 3)` — qisqasi, 8. `<> 2` — "SI-25 dan boshqa hammasi", yana 8.
- **sl. 19 — so'rovnoma 1:** javob **C**.
- **sl. 20 — pgAdmin'da A va C ni bajaring.** A — 11 qator. "Karimov MB'dan 86 oldi. U qarzdormi? Yo'q. Nega chiqdi?" Javob: "Matematikadagidek: 2 + 3 × 4 = 14, 20 emas — avval ko'paytirish. SQL'da AND — ko'paytirish, OR — qo'shish." A aslida `fan_id = 1 OR (fan_id = 2 AND ball < 60)` deb o'qiladi: MB'ning hamma bahosi + KT qarzdori. C — 3 qator. B — 0: bitta baho ham MB, ham KT bo'lolmaydi. Qoida: AND va OR aralashsa — qavs yoki IN.
- **sl. 21** (qisqartirsa bo'ladi): 1-kursdan 2007-yilda tug'ilganlar. Qavssiz — 6 qator: "Karimov 2006-yilda tug'ilgan — nega chiqdi?" Qavs bilan — 2.

## 24–28 · BETWEEN va LIKE (sl. 22–26)

- **sl. 22 (chatga):** "4 baholilar: 70 dan 89 gacha." → **sl. 23:** `BETWEEN 70 AND 89` → 9 qator. "Chegaralar kiradi: Rahimova 89, Yusupova 70 — ikkalasi ham bor." Sana bilan ham ishlaydi: 2006-yil → 5 talaba. Avval kichigi: `BETWEEN 89 AND 70` — 0 qator, xatosiz.
- **sl. 24:** "Dekanatga xabar keldi: talabaning familiyasi To… bilan boshlanadi, ismi Sardor. Kim ekan?" To… — 2 kishi, Sardor — 2 kishi (ko'k), ikkalasi ham — bittasi (sariq). → **sl. 25:** `familiya LIKE 'To%' AND ism = 'Sardor'` → Tolipov Sardor. `%` — istalgancha belgi, birorta ham bo'lmasligi mumkin.
- **sl. 26** (qisqartirsa bo'ladi): shablonlar. "Ergasheva `'%ova'` ga tushmaydi — familiyasi -eva bilan tugaydi. LIKE harfma-harf qaraydi, ma'noni bilmaydi." `LIKE 'to%'` → 0 qator (PostgreSQL katta-kichik harfni farqlaydi), `ILIKE` → 2. MySQL'da oddiy LIKE ham farqlamaydi.

## 28–32 · NULL (sl. 27–30)

- **sl. 27:** "Telefoni yozilmaganlar — Yusupova va Hamidov. Shart qanday?" Javobni aytmang — so'rovnomaga o'ting.
- **sl. 28 — so'rovnoma 2:** javob **B** (0 ta). pgAdmin'da `SELECT * FROM talaba WHERE telefon = NULL;` → 0 qator, xato yo'q. "Eng yomon xato — xato bermaydigani."
- **sl. 29:** `IS NULL` → 2. "NULL — 'noma'lum'. 0 ham emas, bo'sh matn ham emas. Jurnaldagi bo'sh katak: 0 ball olgan bilan hali baholanmagan — boshqa-boshqa odam." `IS NOT NULL` → 10.
- **sl. 30 — NULL tuzog'i:** "Dekani Nazarov B. bo'lmagan fakultetlar. Ma'lumotga qarang — nechta chiqishi kerak?" (2: Iqtisodiyot va Energetika.) So'rov — 1 qator! "Iqtisodiyot qani? Dekani noma'lum. Noma'lum odam Nazarov emasmi? Baza 'bilmayman' deydi, WHERE esa faqat 'ha'ni o'tkazadi." To'g'risi: `OR dekan IS NULL` → 2.

## 32–35 · ORDER BY va LIMIT (sl. 31–35)

- **sl. 31 (chatga):** "KI-25 jurnali — alifbo tartibida. WHERE'ni bilamiz, tartib uchun nima qo'shamiz?" → **sl. 32:** `ORDER BY familiya` → Abdullayev, Ergasheva, Karimov, Qodirov, Rahimova. "ORDER BY yozilmasa, tartib kafolatlanmaydi — bugun bir xil, ertaga boshqacha chiqishi mumkin." DESC — teskari.
- **sl. 33–34:** "MB olimpiadasiga eng kuchli 3 kishi." `ORDER BY ball DESC LIMIT 3` → Ergasheva 95, Rahimova 92, Sobirova 90. "Avval saralaydi, keyin kesadi. ORDER BY'siz LIMIT 3 — tasodifiy 3 ta."
- **sl. 35** (qisqartirsa bo'ladi): "Eng yosh talaba — sanasi eng katta: DESC." → Tolipov, 2007-04-03. Ergasheva 2006-12-14 da tug'ilgan: "Bugun 14-dekabr — Nodiraning tug'ilgan kuni, 20 yosh. (Talaba o'ylab topilgan.)"

## 35–38 · Agregat funksiyalar (sl. 36–38)

- **sl. 36 (chatga):** "MB bo'yicha hisobot: nechta baho, o'rtacha, eng past, eng yuqori. 10 qatordan 1 qator." → **sl. 37:** `10 | 76.5 | 45 | 95`. ROUND'siz — `76.5000000000000000`: "ROUND(…, 1) — bir xona."
- **sl. 38** (qisqartirsa bo'ladi): `COUNT(*)` — 12, `COUNT(telefon)` — 10 (NULL sanalmaydi), `COUNT(DISTINCT guruh_id)` — 3. `SUM(kredit)` — 17.

## 38–46 · GROUP BY (sl. 39–45)

- **sl. 39 (chatga):** "Har guruhda nechta talaba? Sanash — COUNT. Lekin har guruhni alohida." Jadval uyumlarga ajratilgan — ko'rsating. → **sl. 40:** `GROUP BY guruh_id` → 5, 4, 3. "GROUP BY qatorlarni uyumlarga ajratadi, COUNT har uyumni alohida sanaydi. 12 qator → 3 uyum → 3 qator."
- **sl. 41:** "Qaysi fan eng qiyin? Uchta uyum, har birida o'rtacha." Avval chatdan taxmin so'rang: "Sizningcha, qaysi?" → **sl. 42:** Oliy matematika — 73.4 (MB 76.5, KT 78.8). "Fan nomi o'rniga raqam — nomini ertaga JOIN bilan chiqaramiz."
- **sl. 43 (chatga):** "Reyting: har talabaning o'rtacha bali. Uyum — talaba." → **sl. 44:** 12 qator, birinchi Ergasheva — 94.0. "ORDER BY'da AS nomi (ortacha) ishlaydi."
- **sl. 45 — ataylab xato:** avval chatga: "Nima chiqadi?" Keyin pgAdmin'da: `must appear in the GROUP BY clause or be used in an aggregate function`. "KI-25 uyumida 5 ta familiya. Natijada KI-25 ga bitta qator tegadi — qaysi familiyani yozay? Baza taxmin qilmaydi." Qoida: SELECT'dagi har bir ustun yo GROUP BY'da, yo agregat ichida.

## 46–51 · HAVING (sl. 46–50)

- **sl. 46:** "A'lochilar — o'rtachasi 90 va undan yuqori. Ma'lumot — oldingi reyting, qizil chiziq — 90 chegarasi. Endi qatorlarni emas, uyumlarni tanlaymiz." Javobni aytmang.
- **sl. 47 — so'rovnoma 3:** javob **D** (HAVING).
- **sl. 48:** `HAVING AVG(ball) >= 90` → Ergasheva 94.0, Sobirova 91.5, Rahimova 90.5. "HAVING GROUP BY'dan keyin bajariladi va uyumlardan tanlaydi. HAVING'da `ortacha` nomi ishlamaydi — `AVG(ball)` ning o'zini yozasiz."
- **sl. 49 — Karimov misoli:** "WHERE ball >= 90 yozsak-chi?" → 4 kishi, Karimov ham: Oliy matematikadan 94 olgan. Lekin o'rtachasi 84.7 — a'lochi emas. "WHERE har bir bahoga qaraydi, HAVING — o'rtachaga." `WHERE AVG(ball) >= 90` → `aggregate functions are not allowed in WHERE`: WHERE guruhlashdan oldin bajariladi, o'sha paytda o'rtacha hali yo'q.
- **sl. 50** (qisqartirsa bo'ladi): uchala imtihonni topshirganlar — `HAVING COUNT(*) = 3` → Karimov, Ergasheva; 4 va undan ko'p talabali guruhlar → KI-25 (5), SI-25 (4).

## 51–56 · Hammasi bitta so'rovda (sl. 51–52)

- **sl. 51 (chatga):** "IT Park amaliyotga olmoqchi: MB va KT o'rtachasi 85 va undan yuqori, kuchlisidan boshlab. Oliy matematika hisobga olinmaydi. Qaysi bandlar kerak?" (WHERE, GROUP BY, HAVING, ORDER BY.)
- **sl. 52 — pgAdmin'da bajaring.** Tepadagi zanjirni o'qing: 24 qator → WHERE → 16 → GROUP BY → 12 uyum → HAVING → 4 → tartib. Natija: Ergasheva 95.5, Rahimova 90.5, Sobirova 90.0, Qodirov 85.0. "Karimov — 80.0: Oliy matematikadagi 94 ni WHERE oldinroq chiqarib tashladi." Jadvalda: SELECT birinchi yoziladi, lekin beshinchi bajariladi. Shuning uchun `HAVING ortacha >= 85` → `column "ortacha" does not exist`.

## 56–60 · Xatolar, test, xulosa (sl. 53–55)

- **sl. 53:** bir daqiqa. "Uy vazifasida xato chiqsa — shu jadvalga qarang."
- **sl. 54 — so'rovnoma 4:** javob **A**. "Bajarilish tartibi boshqa (sl. 52), savol esa yozilish tartibi haqida."
- **sl. 55:** xulosa — to'rt qator. Uyga: **o'z variantining jadvallarida** (`familiya_db`) 10 ta so'rov, `familiya_3amaliy.sql` + 4 ta skrinshot, muddat — **chorshanba, 16.12, 23:59** (`topshiriq.md`; kerak bo'lsa o'zgartiring). "Universitet bazasida emas — o'z mavzuingizda." LeetCode — xohlovchilarga. Keyingi amaliyot — **seshanba, 15.12, 14:10: JOIN**: "`talaba_id = 7` o'rniga Ergasheva Nodira, `fan_id = 3` o'rniga Oliy matematika chiqadi."
- Yozib olishni to'xtating.

---

## Vaqt yetmasa

Qisqartiriladi (har biri ~1 daqiqa): sl. 9, 21, 26, 35, 38, 50. Chatga yozdirishni kamaytiring: A slaydda 10 soniya pauza, keyin B.
Qoldiriladi: sl. 2–5, 10–13, 15–20, 22–25, 27–30, 33–34, 36–37, 39–49, 51–52, 55.

30 daqiqalik variant: sl. 2–5 → 10–13 → 17–20 → 27–30 → 33–34 → 36–37 → 39–40 → 45 → 46–48 → 51–52 → 55.

## Tipik xatolar va tuzatish

| Talaba aytadi / xato | Sabab | Nima qilish kerak |
|---|---|---|
| `relation "talaba" does not exist` | Query Tool boshqa bazada (ko'pincha `postgres`) | Sarlavhada baza nomini tekshirish: `familiya_univer2` → Tools → Query Tool |
| `relation "fakultet" already exists` | 1-blok ikkinchi marta bajarildi | Hech narsa qilmang, jadvallar bor. Qayta qurish kerak bo'lsa — B reja |
| `syntax error at end of input` | Chatdan 1-blok to'liq ko'chmagan | B reja, keyin 1-blokni Shared notes'dan |
| `syntax error at or near "ulomov"` | `'G'ulomov'` — apostrof matnni yopdi | `'G''ulomov'` |
| `column "Karimov" does not exist` | Matn qo'sh qo'shtirnoqda | `'Karimov'` |
| `invalid input syntax for type integer: "KI-25"` | `guruh_id` ga guruh nomi yozilgan | `guruh_id = 1`; nomi bilan — ertaga JOIN |
| `operator does not exist: date >= integer` | Sana qo'shtirnoqsiz: `>= 2007-01-01` | `'2007-01-01'` |
| `syntax error at or near "WHERE"` | Bandlar tartibi buzilgan, masalan ORDER BY WHERE'dan oldin | SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT |
| Qator chiqmadi, xato yo'q | `= NULL`; `'karimov'` ≠ `'Karimov'`; `BETWEEN 89 AND 70` | `IS NULL`; jadvaldagidek yoki ILIKE; BETWEEN'da avval kichigi |
| Familiyalar "ism" ustunida chiqdi | `SELECT familiya ism` — vergul tushib qolgan, `ism` ustun nomi bo'lib qoldi | `familiya, ism` |
| Karimov (86) qarzdorlar ichida | `A OR B AND C`, qavssiz | `(A OR B) AND C` yoki `IN` |
| Iqtisodiyot chiqmadi | `dekan <> '…'` NULL'ni o'tkazmaydi | `… OR dekan IS NULL` |
| `must appear in the GROUP BY clause` | SELECT'dagi ustun GROUP BY'da ham, agregatda ham emas | GROUP BY'ga qo'shish yoki SELECT'dan olib tashlash |
| `aggregate functions are not allowed in WHERE` | AVG/COUNT sharti WHERE'da | HAVING'ga ko'chirish |
| `column "ortacha" does not exist` | AS nomi WHERE yoki HAVING'da ishlatilgan | Ifodaning o'zi: `AVG(ball) >= 85` |
| "Natija tartibi sizdagidan boshqacha" | ORDER BY yozilmagan | ORDER BY qo'shish |

**B reja (namoyishda chalkashib ketsa):** `DROP TABLE IF EXISTS baho, talaba, fan, guruh, fakultet;` → 1-blok qaytadan. pgAdmin umuman ishlamasa — onecompiler.com/postgresql: 1-blok tepada, so'rov pastida, Run.

## Baza bo'yicha raqamlar (yoningizda tursin)

- 3 fakultet (Iqtisodiyotning dekani NULL) · 3 guruh: KI-25 — 1-kurs, 5 talaba; SI-25 — 1-kurs, 4; IQ-24 — 2-kurs, 3.
- 12 talaba. Telefoni yo'q — Yusupova, Hamidov. 2007-yilda tug'ilgan — Abdullayev, Tolipov. Eng yoshi — Tolipov, eng kattasi — Yusupova. Ergasheva 14-dekabrda tug'ilgan — dars kuni.
- 3 fan: MB — 6 kredit, KT — 5, Oliy matematika — 6 (jami 17; 1 kredit = 30 soat).
- 24 baho: MB 10 ta (10.12; Yusupovaniki 12.12), KT 6 ta (11.12), Oliy matematika 8 ta (12.12). Karimov va Ergashevada uchtadan, Qodirov va Abdullayevda bittadan.
- Qarzdorlar (< 60): Toshmatov MB 58, Hamidov MB 45, Abdullayev KT 55, Tolipov Oliy mat. 52. Hamidov Oliy matematikadan aniq 60 — o'tgan.
- Chegaradagilar: Sobirova MB 90 (5), Rahimova KT 89 (4), Yusupova Oliy mat. 70 (4), Hamidov 60 (3).
- O'rtacha: MB 76.5, KT 78.8, Oliy mat. 73.4. Reyting: Ergasheva 94.0, Sobirova 91.5, Rahimova 90.5, Qodirov 85.0, Karimov 84.7 … oxirgisi Hamidov 52.5.
- Karimov — "tuzoq": Oliy matematikadan 94 (WHERE ball >= 90 da chiqadi), o'rtachasi 84.7 (HAVING'da chiqmaydi), MB va KT o'rtachasi 80.0 (IT Park'ka o'tmaydi).

## Nazariya: `../tayyorgarlik.md` qaysi slaydlarga

| tayyorgarlik.md bo'limi | 2-versiya slaydlari |
|---|---|
| 1. Bugungi dars nima haqida ("5 ta narsa") | butun dars |
| 3. SELECT va FROM | 5–9 |
| 4. WHERE | 10–14 |
| 5. AND, OR, NOT va qavs | 15–21 |
| 6. IN va BETWEEN | 18, 22–23 |
| 7. LIKE | 24–26 |
| 8. NULL | 27–30 |
| 9. ORDER BY va LIMIT | 31–35 |
| 10. Agregat funksiyalar | 36–38 |
| 11. GROUP BY | 39–45 |
| 12. HAVING va bajarilish tartibi | 46–52 |
| 13. LeetCode masalalari | uyga (sl. 55) |
| 14. Uy vazifasini tekshirish | darsdan keyin |

U yerdagi misollar onlayn do'kon (`buyurtma`) jadvalida — qoidalar va tushuntirishlar bir xil.

## Manbalar

- Jadvallar: `../../2-amaliy/namoyish.sql` — CREATE TABLE'lar aynan o'sha.
- Baholash shkalasi va "6 kredit — 180 soat": `MB/Malumotlar bazasi oquv dasturi (kechki).docx`.
- Slaydlar va `namoyish.sql` bitta generatordan: `python MB/onlayn/make_slides_3amaliy_v2.py` (ma'lumot, so'rov va natija bir joyda — slaydni o'zgartirsangiz, `namoyish.sql` ham yangilanadi). Hamma so'rov va xato matni 2026-12-13 da PostgreSQL 19.0 (PGlite) da tekshirildi: 63 ta so'rov.
