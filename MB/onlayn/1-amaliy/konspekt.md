# MB 1-amaliy — PostgreSQL, birinchi so'rov va ER-diagramma

**Qachon:** o'zbek guruh — payshanba, 10.12.2026, 15:20 (BBB 23045, kurs 19). D7, D5, D3 guruhlar — dushanba, 14.12, 15:20 (kurs 36).
**Materiallar:** `slaydlar.pdf` (28 ta, BBB'ga yuklanadi), `slaydlar.pptx` (tahrirlash uchun, generator: `MB/onlayn/make_slides_1amaliy.py`), `namoyish.sql` (darsda bajariladigan va chatga tashlanadigan kod), `yoriqnoma.pdf` (dars paytida), `tayyorgarlik.md` (darsdan oldin o'qish uchun), `topshiriq.md` (LMS uchun).
**Dasturdan:** A1 — MB dasturlarini o'rnatish va sozlash, A2 — ER-diagramma va relyatsion modelga o'tish.

Dars oxirida talaba uchta narsani qila olsin:
1. O'z kompyuterida (yoki onecompiler'da) baza ochadi va birinchi so'rovni bajaradi.
2. Oddiy gapdan mohiyatlarni ajratadi, aloqa turini (1:1, 1:N, M:N) aniqlaydi, M:N uchun oraliq jadval qo'yadi.
3. LeetCode masalasidagi jadval tavsifini o'qib, uning ER-diagrammasini chiza oladi.

## 2026-12-12 dagi o'zgarishlar

- **Olib tashlandi:** 9 dars jadvali va ball taqsimoti, "MBBT bormi?" va "port nechchi?" so'rovnomalari, 30 variant ro'yxati, "chatga yozing" bloki, topshiriq va 100 ballik mezon slaydlari (ular `topshiriq.md` da va LMS'da), "5 ta tushuncha" jadvali, emoji.
- **Qo'shildi:** "Baza har kuni siz bilan" (Telegram, Click/Payme, Uzum, Yandex Go, HEMIS/LMS), "Nega Excel emas?", birinchi so'rov — LeetCode 595 (Markaziy Osiyo davlatlari bilan), mohiyatni gapdagi otlardan topish, har aloqa turiga 3–4 hayotiy misol, "Tez o'yin" (8 juftlik), hayotdagi oraliq jadvallar (chipta, buyurtma tarkibi, a'zolik, qabul), LeetCode bloki: 183, mustaqil 1280 / 181 / 1729, "yomon loyiha" 1527.
- Slaydlar endi PPTX (PowerPoint'da tahrirlanadi), uslub 2-amaliy bilan bir xil. Sizning `mb-1-amaliy slide.pptx` faylingizga tegilmadi.

## Vaqt rejasi (60 daqiqa)

| Vaqt | Slayd | Blok | Natija |
|---|---|---|---|
| 0–4 | 1–3 | Kirish: baza har kuni siz bilan | 2–3 talaba qaysi ilovani ochganini aytadi |
| 4–8 | 4–5 | MBBT, Excel'dan farqi, server va mijoz | — |
| 8–18 | 6–10 | O'rnatish, birinchi baza, LeetCode 595 | `familiya_db`, birinchi so'rov, so'rovnoma 1 |
| 18–27 | 11–16 | ER: mohiyat, kalit, aloqa turlari, tez o'yin, qarg'a oyog'i | chatda o'yin javoblari |
| 27–38 | 17–20 | draw.io'da "Universitet" (jonli), M:N | diagramma, so'rovnoma 2 |
| 38–50 | 21–25 | LeetCode: sxemani o'qish, 183, mustaqil 3 ta, 1527 | chatda A/B/C javoblari |
| 50–60 | 26–28 | Tipik xatolar, test savoli, uyga vazifa | so'rovnoma 3 |

Eng muhim bloklar — draw.io namoyishi (27–38) va LeetCode jadvallari (38–50): keyingi amaliyot shu diagrammadan jadval yasaydi. O'rnatishga 10 daqiqadan ortiq bermang — o'rnata olmaganlar onecompiler'da ishlaydi va uyda tugatadi.

### Vaqt kam bo'lsa — 30 daqiqalik variant

sl. 1–2 (2 daq) → sl. 7–10: birinchi baza va 595, o'rnatishni uyga (6 daq) → sl. 13–15: aloqa turlari va tez o'yin (5 daq) → sl. 18–19: "Universitet" tayyor rasm bilan, jonli chizmasdan (7 daq) → sl. 22–24: LeetCode 183 va mustaqil uchtasi (8 daq) → sl. 28 (2 daq).

---

## 0–4 · Kirish (sl. 1–3)

- "Bugun ertalabdan beri hech bo'lmasa bitta bazaga murojaat qilgansiz." sl. 2 jadvalini qatorma-qator o'qing, 2–3 talabadan so'rang: "Bugun qaysi ilovani ochdingiz?" — javobini jadvaldagi qatorga bog'lang.
- Pastdagi gap: "Shu LMS ichida 400 dan ortiq jadval bor. Sizning bahoyingiz — `mdl_grade_grades` degan jadvaldagi bitta qator."
- sl. 3: uch ish — birinchi so'rov, chizma, LeetCode. "Uyga — o'z variantingiz bo'yicha chizma; keyingi amaliyotda undan jadvallar yasaymiz." Dars yozib olinayotganini ayting.

## 4–8 · MBBT va server–mijoz (sl. 4–5)

- MBBT — saqlaydi, himoya qiladi, so'rovga javob beradi. PostgreSQL — darslarda, MySQL ham mumkin, SQLite — telefonda, Oracle va MS SQL — pullik.
- **Nega Excel emas** — to'rt sabab: qatorlar chegarasi (1 048 576), bir vaqtda ko'p foydalanuvchi, noto'g'ri qiymatni to'xtatish, "yo hammasi, yo hech narsa" (tok o'chsa to'lov yarim qolmaydi).
- Server va mijoz: "pgAdmin — pult, PostgreSQL — televizor. pgAdmin'ni yopsangiz ham server ishlayveradi."

## 8–18 · O'rnatish, birinchi baza, LeetCode 595 (sl. 6–10)

1. sl. 6 — 5 qadamni tez o'qing, parolni yozib qo'yishni alohida ta'kidlang. O'rnatmaganlarga: onecompiler.com/postgresql.
2. **Jonli (sl. 7):** pgAdmin → Databases → Create → Database → `karimov_db` (o'z familiyangiz) → Query Tool → `namoyish.sql` 1-blok → F5. "Shu ekran — uy vazifasining 1-skrinshoti."
3. **LeetCode 595 (sl. 8):** `namoyish.sql` 2-blokni chatga tashlang. CREATE va INSERT'ni bajaring (Messages: `INSERT 0 6`). "Har bir so'zni keyinroq o'rganamiz, hozir ko'chirib bajaring."
4. **So'rovnoma 1 (sl. 9)** — SELECT'dan **oldin**: "Qaysi biri katta davlat?" Keyin SELECT → F5.
5. **Natija (sl. 10):** Uzbekistan va Russia. Javob **B**. "Qozog'iston dunyoda maydoni bo'yicha 9-o'rinda, lekin 2,72 mln km² — 3 mln dan kam, aholisi ~20 mln — 25 mln dan kam. Kompyuter 'taxminan'ni bilmaydi." Vaqt bo'lsa: `OR` → `AND` — faqat Russia qoladi.

**Kutilgan natija (595):**

| name | population | area |
|---|---|---|
| Uzbekistan | 37000000 | 448978 |
| Russia | 146000000 | 17098246 |

## 18–27 · ER-model (sl. 11–16)

- sl. 11: "Uyni chizmasiz qurmaysiz. Bazani ham." Chapda chizma (mohiyat), o'ngda baza (jadval) — bitta narsaning ikki ko'rinishi. Pastdagi to'rtta moslik: mohiyat → jadval, atribut → ustun, yozuv → qator, aloqa → FK.
- sl. 12: **otlar usuli.** Uchta gapni o'qing, har gapda "qaysi so'zlar ot?" deb so'rang. Xususiyatlar (vagon, o'rin, narx) — atribut. Kalit — "pasport raqami": familiya kalit bo'lolmaydi.
- sl. 13: **ikki savol** — "bitta A'da nechta B? bitta B nechta A'da?" Har qatordan bitta misolni ovoz chiqarib tekshiring.
- sl. 14–15: **tez o'yin**, 2 daqiqa, chatga. Javoblar: 1) 1:N 2) M:N 3) 1:N 4) 1:1 5) M:N 6) M:N 7) 1:N 8) M:N. Bahs chiqsa yaxshi: "Muallif — kitob" (darslikda uchta muallif), "Ota-ona — bola" (M:N). Birinchi to'g'ri yozganni ismi bilan ayting.
- sl. 16: ‖ — bitta, qarg'a oyog'i — ko'p. "Oyoq 'ko'p' tomonda, FK ham o'sha yerda." Chen usuli ham qabul.

## 27–38 · draw.io va M:N (sl. 17–20)

1. Ekranni ulashing. app.diagrams.net → Device → Blank → **+ More Shapes** → **Entity Relation** → Apply.
2. Jonli chizing (sl. 18 dagi rasm): fakultet → guruh → talaba, keyin fan va baho. Table shakli, birinchi qator — PK, qator qo'shish — qatorni tanlab **Ctrl+D**. Aloqa — **1 to Many** chizig'i, "1" jadvaldan "ko'p" jadvalga.
3. Har chiziqda so'rang: "Bitta guruhda nechta talaba? Bitta talaba nechta guruhda?"
4. sl. 19 — **M:N:** "Talabaga `fan_id` yozsak, u bitta fan o'qiydimi?" → o'rtaga baho, kaliti `(talaba_id, fan_id)`. O'ngdagi jadval — hayotdagi oraliq jadvallar: chipta (vagon, o'rin), buyurtma tarkibi (miqdor), a'zolik (admin), qabul (tashxis). "Oraliq jadvalning o'z ma'lumoti bor."
5. File → Save as `karimov_er.drawio` + Export as → PNG.
6. **So'rovnoma 2 (sl. 20):** **B** — "ko'p" tomondagi jadvalga.

Agar draw.io qotsa — sl. 18 dagi tayyor rasm bilan tushuntiring.

## 38–50 · LeetCode (sl. 21–25)

- sl. 21: LeetCode nima, **Study Plan → SQL 50**. Pastdagi lug'atni o'qing: primary key, foreign key, "no primary key, may contain duplicates", tarkibiy kalit.
- sl. 22 — **183:** Customers 1:N Orders. Ma'lumotga qarab: Sam (3) va Joe (1) buyurtma bergan, Henry va Max — yo'q. "Uzum marketologi aynan shu ro'yxatga promokod yuboradi."
- sl. 23 — **mustaqil, 3 daqiqa:** A) 1280, B) 181, C) 1729. Chatga: "A – M:N, oraliq Examinations ..." Kerak bo'lsa maslahat: "B va C da bitta jadval o'zi bilan bog'langan."
- sl. 24 — **javoblar:**
  - A) **M:N**, oraliq — Examinations. Alice matematikani 3 marta topshirgan — kalit yo'q, qatorlar takrorlanadi. Subjects'da kalit — fan nomining o'zi.
  - B) **1:N o'zi bilan o'zi:** managerId → id. Rahbar ham xodim. Joe 70 000 oladi, rahbari Sam — 60 000.
  - C) **M:N o'zi bilan o'zi:** Instagram obunasi, kalit `(user_id, follower_id)`. Users jadvali masalada yo'q, chizmada qo'shdik.
- sl. 25 — **1527, yomon loyiha:** bitta katakda bir nechta kasallik. Qidirish uchun hiyla kerak (`LIKE 'DIAB1%' OR LIKE '% DIAB1%'`). To'g'risi: bemor — bemor_kasallik — kasallik (M:N). "Bitta katak — bitta qiymat" (1-ma'ruzadagi 1NF).

SQL yechimlarni talabalarga ko'rsatish shart emas (ular 3–4-amaliyda). So'rashsa — `tayyorgarlik.md` 11-bo'limida bor, hammasi tekshirilgan.

## 50–60 · Xatolar, test, uyga (sl. 26–28)

- sl. 26 — oltita tipik xato: uy vazifasida aynan shular tekshiriladi.
- **So'rovnoma 3 (sl. 27):** **B** — oraliq jadval.
- sl. 28 — uyga: (1) pgAdmin skrinshoti: `familiya_db` + 595 natijasi; (2) o'z varianti bo'yicha ER: 5+ mohiyat, PK, 1:N va M:N, `.drawio` + PNG; (3) xohlovchilarga — leetcode.com'da 595 va 1757. Batafsil — `topshiriq.md` (LMS'ga joylanadi).
- Oxirgi gap: "Keyingi amaliyotda shu diagrammadan `CREATE TABLE` yozamiz. Diagrammasiz kelsangiz, ishlay olmaysiz."

---

## Ilova A · O'rnatishdagi tipik xatolar

| Belgi | Sabab | Yechim |
|---|---|---|
| pgAdmin parolni qabul qilmaydi | O'rnatishdagi parol unutilgan | Qayta o'rnatish (Uninstall + `C:\Program Files\PostgreSQL` papkasini o'chirish) yoki onecompiler |
| "port 5432 is already in use" | Eski PostgreSQL yoki boshqa dastur | O'rnatishda 5433, pgAdmin'da ham 5433 |
| "Failed to load SQL modules" / locale xatosi | Windows foydalanuvchi nomida kirill harf yoki bo'sh joy | Locale "C"; bo'lmasa onecompiler |
| pgAdmin oq ekran | Birinchi ochilish sekin | 1–2 daqiqa kuting, qayta oching |
| `database "Karimov_db" does not exist` | Baza nomi katta harf bilan yaratilgan | Nomlar doim kichik harf bilan |
| Antivirus o'rnatishni to'xtatdi | — | Vaqtincha o'chirib, administrator sifatida ishga tushirish |
| Faqat telefon | — | onecompiler + draw.io brauzerda |

## Ilova B · Tez-tez beriladigan savollar

- **"MySQL o'rnatsam bo'ladimi?"** — Ha, 1–4-amaliyotlar ikkalasida ishlaydi. 595 kodi MySQL'da ham o'zgarishsiz ishlaydi.
- **"Chen usulida chizsam bo'ladimi?"** — Ha; muhimi — kalitlar va kardinallik ko'rinsin.
- **"Mohiyat nechta bo'lsin?"** — Kamida 5, 8 dan oshirmang.
- **"LeetCode'da ro'yxatdan o'tish shartmi?"** — Yo'q, darsda faqat masala sahifasi kerak. Yechimni yuborish uchun akkaunt kerak (email, Google yoki GitHub orqali).
- **"LeetCode pullikmi?"** — Asosiy qismi bepul, SQL 50 ham. Ba'zi masalalar "Premium" — bizga kerak emas.
- **"Baza nomi nega familiya bilan?"** — Skrinshot sizniki ekanini ko'rsatadi.

## Manbalar

- `MB/1-dars/1-Amaliy.pdf` — MySQL o'rnatish (eski, g'oya bir xil).
- `MB/2-dars/2-Amaliy.pdf` — "Imtihon" predmet sohasi, Chen belgilari. `MB/2-dars/topshiriq.txt` — 30 ta predmet soha.
- LeetCode: leetcode.com/problems/big-countries (595), customers-who-never-order (183), students-and-examinations (1280), employees-earning-more-than-their-managers (181), find-followers-count (1729), patients-with-a-condition (1527), recyclable-and-low-fat-products (1757). Shartlar va misol ma'lumotlari 2026-12-12 da tekshirildi.
