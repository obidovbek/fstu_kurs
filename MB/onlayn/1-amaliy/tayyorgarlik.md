# MB 1-amaliy — o'qituvchi uchun tayyorgarlik matni

Bu matn sizning o'zingiz uchun, talabalarga berilmaydi. Maqsad — darsda har bir misolni bemalol gapirib berish, talabalarning "nega?" degan savollariga javob topish va LeetCode masalalarini o'zingiz yaxshi tushunish.

Darsdan bir kun oldin shunday qiling:
1. Shu matnni o'qing — 30–40 daqiqa.
2. pgAdmin'ni oching (kompyuteringizda PostgreSQL 19 va pgAdmin 9.19 bor). `sinov_db` degan baza oching va `namoyish.sql` ni bajaring — 5 daqiqa. Natija `yoriqnoma.pdf` dagidek chiqishi kerak.
3. app.diagrams.net'da "Universitet" diagrammasini bir marta o'zingiz chizing (sl. 18) — 10–15 daqiqa. Shunda darsda qayerga bosishni o'ylab o'tirmaysiz.
4. leetcode.com/problems/big-countries va leetcode.com/problems/customers-who-never-order sahifalarini ochib ko'ring — masala qanday ko'rinishini bir marta ko'rgan bo'lasiz.

---

## 1. Bugungi dars nima haqida

Bu amaliyotdan keyin talabaning kompyuterida baza serveri ishlab turishi va qo'lida o'z mavzusi bo'yicha bazaning chizmasi bo'lishi kerak. Keyingi besh amaliyot shu ikkisi ustiga quriladi: 2-amaliyda chizmadan jadvallar yasaladi, 3–4-amaliyda o'sha jadvallardan so'rovlar yoziladi.

Darsni uch qismga bo'lib tasavvur qiling:

| Qism | Savol | Slaydlar |
|---|---|---|
| Qurol | Baza qayerda turadi, qanday ochiladi? | sl. 2–10 |
| Chizma | Bazani qurishdan oldin uni qanday chizamiz? | sl. 11–20 |
| Mashq | Boshqa birov tuzgan bazani (LeetCode) o'qiy olamizmi? | sl. 21–26 |

Vaqtingiz juda kam bo'lsa, mana shu beshta narsani biling — darsni o'tasiz:
1. MBBT — server-dastur (PostgreSQL). pgAdmin — unga ulanadigan oyna, xolos.
2. Mohiyat — kelajakdagi jadval (ot: Talaba, Buyurtma). Atribut — ustun. PK — har qatorni yagona aniqlaydigan kalit.
3. 1:N aloqada tashqi kalit (FK) "ko'p" tomondagi jadvalga yoziladi: talaba jadvalida `guruh_id`.
4. M:N aloqa to'g'ridan-to'g'ri yozilmaydi — o'rtaga oraliq jadval qo'yiladi (baho, chipta, buyurtma tarkibi).
5. LeetCode masalasi doim jadvallar tavsifidan boshlanadi. "id is the primary key" — PK, "is a foreign key" — FK. Shuni o'qib, diagramma chiza olsangiz, bugungi dars maqsadiga yetdi.

---

## 2. "Baza har kuni siz bilan" (sl. 2)

Darsni ta'rifdan emas, talabaning o'z kunidan boshlang. Jadvaldagi har qatorning orqasida bitta oddiy SQL buyruq bor:

| Harakat | Orqada nima bo'ladi |
|---|---|
| Telegram'da xabar yozdingiz | xabarlar jadvaliga yangi qator qo'shiladi (INSERT) |
| Click yoki Payme orqali telefonga pul tashladingiz | bitta hisobdan ayiriladi, boshqasiga qo'shiladi (ikkita UPDATE, bitta tranzaksiya) |
| Uzum'da savatchaga mahsulot qo'shdingiz | savatcha jadvaliga qator (INSERT) |
| Yandex Go'da taksi chaqirdingiz | yaqin atrofdagi bo'sh haydovchilar qidiriladi (SELECT ... WHERE) |
| HEMIS yoki LMS'da bahoyingizni ko'rdingiz | baholar jadvalidan sizning qatoringiz o'qiladi (SELECT) |

**LMS haqida.** Moodle — bizning LMS — ma'lumotlarni MySQL yoki PostgreSQL bazasida saqlaydi. Uning jadvallari odatda `mdl_` bilan boshlanadi: `mdl_user` — foydalanuvchilar, `mdl_course` — kurslar, `mdl_grade_grades` — baholar, `mdl_assign_submission` — topshiriqlarga yuborilgan ishlar. Jadvallar soni 400 dan oshadi. Talabalarga aytish mumkin: "Siz yuborgan har bir topshiriq — `mdl_assign_submission` jadvalidagi bitta qator. Men uni ochganimda baza SELECT bajaradi." Bu ularga bazani "ko'rinadigan" qiladi.

**Nima so'rash kerak.** 2–3 talabaga: "Bugun qaysi ilovani ochdingiz?" Javobni jadvaldagi biror qatorga bog'lang. Agar biror talaba "Instagram" desa — "Instagram ham baza: postlar, layklar, obunalar. Obunani bugun LeetCode misolida chizamiz" (sl. 24, C).

---

## 3. MBBT nima va nega Excel emas (sl. 4)

**Ta'rif.** MBBT (ma'lumotlar bazasini boshqarish tizimi) — ma'lumotni saqlaydigan, himoya qiladigan va SQL so'rovlariga javob beradigan dastur. "Baza" — ma'lumotning o'zi, "MBBT" — uni boshqaradigan dastur. Bitta MBBT ichida ko'p baza bo'ladi.

| MBBT | Nima deyish kerak |
|---|---|
| PostgreSQL | bepul, kuchli, darslarimizda shu |
| MySQL | bepul, saytlarda juda ko'p (Moodle ham MySQL'da ishlay oladi); talaba shu bilan ishlasa — ruxsat |
| SQLite | server emas, bitta fayl. Telefondagi deyarli har bir ilova (Telegram ham) ma'lumotni shunday faylda saqlaydi |
| Oracle, MS SQL Server | pullik; banklar va yirik korxonalarda |

**Nega Excel yetmaydi — to'rt sabab, har biriga bitta gap:**

1. **Hajm.** Excel varag'ida ko'pi bilan 1 048 576 qator (bu 2²⁰). Uzum'ning buyurtmalari, Click'ning to'lovlari — millionlab. Bazada chegara amalda yo'q.
2. **Bir vaqtda ishlash.** Bitta Excel faylni bir vaqtda 1000 kishi tahrirlay olmaydi. Click'da esa har soniyada yuzlab to'lov bo'ladi — hammasi bitta bazaga, bir vaqtda.
3. **Noto'g'ri ma'lumotni to'xtatish.** Excel'ga 120 ball, sana o'rniga "ertaga" yozsangiz — yozib qo'yaveradi. Bazada cheklovlar bor (2-amaliyda ko'ramiz): 0–100 dan boshqa ball kiritilmaydi.
4. **"Yo hammasi, yo hech narsa".** Do'stingizga pul o'tkazyapsiz: sizdan ayirildi, unga qo'shilishidan oldin tok o'chdi. Excel'da pul "yo'qolib" qoladi. Baza buni tranzaksiya bilan hal qiladi: ikkala amal ham bajariladi yoki ikkalasi ham bekor bo'ladi (5-amaliy mavzusi).

**Ehtimoliy savol:** "Google Sheets-chi?" — Google Sheets ham jadval, baza emas: hajmi cheklangan (10 mln katak), cheklovlar va tranzaksiya yo'q. Kichik ro'yxat uchun yaxshi, ilova uchun — yo'q.

---

## 4. Server va mijoz (sl. 5)

Talabalar eng ko'p shu yerda adashadi: "pgAdmin — bu baza" deb o'ylashadi.

- **Server** (PostgreSQL) — fonda ishlaydigan dastur. Windows'da u xizmat (service) bo'lib turadi: sizda nomi `postgresql-x64-19`. Kompyuter yonishi bilan ishga tushadi va 5432-portni "tinglaydi".
- **Mijoz** (pgAdmin, DBeaver, psql) — biz SQL yozadigan oyna. U serverga so'rov yuboradi va javobni jadval qilib ko'rsatadi.

O'xshatish: **pgAdmin — televizorning pulti.** Pultni stolga qo'ysangiz ham televizor ishlayveradi; pgAdmin'ni yopsangiz ham PostgreSQL ishlab turadi. Ikkinchi o'xshatish: Telegram ilovasi — mijoz, Telegram serverlari — server; bugun ikkalasi bitta kompyuterda.

Chalkashtirmang:
- `postgres` — ham **foydalanuvchi** (bosh administrator), ham standart **baza** nomi. Parolni o'rnatishda aynan `postgres` foydalanuvchisiga beriladi.
- Port raqamlari: PostgreSQL — 5432, MySQL — 3306, MS SQL — 1433. Yodlatish shart emas, so'rashsa ayting.

---

## 5. O'rnatish va birinchi baza (sl. 6–7)

Talabalarning yarmi o'rnatishda qiynaladi — bu normal. Qoida: **darsda o'rnatishga 10 daqiqadan ortiq bermang.** O'rnata olmaganlar onecompiler.com/postgresql da ishlaydi (brauzerda, ro'yxatdan o'tmasdan, telefonda ham), o'rnatishni uyda tugatadi.

Besh qadamning har biridagi tuzoq:
1. **Download the installer** — EDB saytiga o'tadi, Windows x86-64, eng yangi versiya.
2. **Komponentlar** — Server, pgAdmin 4, Command Line Tools. Stack Builder kerak emas: u qo'shimcha dasturlar yuklaydi, vaqt oladi.
3. **Parol** — eng ko'p muammo shu yerda. Unutilsa, oson yo'li yo'q: qayta o'rnatish. Talabalarga ayting: "Parolni hozir daftarga yozing. Jiddiy aytyapman."
4. **Port 5432, Locale — Default.** O'zgartirmaslik kerak. Agar "port band" desa — boshqa PostgreSQL bor; 5433 qo'yib, pgAdmin'da ham 5433 tanlanadi.
5. **pgAdmin** birinchi ochilishda sekin (1–2 daqiqa oq ekran) — kutish kerak.

**Birinchi baza.** pgAdmin → Servers → PostgreSQL → parol → Databases → o'ng tugma → Create → Database → nomi `karimov_db` (o'z familiyangiz). Nomni **kichik harf bilan** yozing: katta harf bilan yaratilgan nomni keyin har safar qo'shtirnoqda yozish kerak bo'ladi (`"Karimov_db"`), bu talabalarni chalg'itadi.

Keyin bazani tanlab → Tools → Query Tool → `namoyish.sql` 1-blok → F5:

```sql
SELECT current_database(), current_user, now();
```

Natija: baza nomi, foydalanuvchi (`postgres`) va hozirgi vaqt. Bu — uy vazifasining birinchi skrinshoti. **Nega familiya bilan?** Skrinshot talabaning o'z kompyuteridan ekanini ko'rsatadi: boshqaning rasmini olib kelib bo'lmaydi.

Qo'shimcha gap (sl. 7 pastida): pgAdmin oynasida "Create → Database" bossangiz, u orqada `CREATE DATABASE karimov_db;` buyrug'ini yuboradi. Hamma tugma oxir-oqibat SQL.

---

## 6. Birinchi so'rov — LeetCode 595 (sl. 8–10)

**Nega aynan shu masala.** Bu LeetCode'dagi eng oddiy SQL masalalaridan biri (Easy), lekin hayotiy: davlatlar, maydon, aholi. Asl jadvalda dunyo davlatlari (Afg'oniston, Jazoir va boshqalar) va yana ikki ustun bor — `continent` va `gdp`. Biz ma'lumotni qo'shnilarimiz bilan almashtirdik, ortiqcha ustunlarni olib tashladik.

**Shart:** davlat "katta", agar maydoni kamida 3 000 000 km² **yoki** aholisi kamida 25 000 000 bo'lsa.

**Qanday o'tkazish:**
1. 2-blokni chatga tashlang. "Hozir ko'chirib bajaring — har bir so'zni keyingi amaliyotlarda o'rganamiz."
2. CREATE TABLE va INSERT'ni bajaring (Messages'da `INSERT 0 6`).
3. SELECT'dan **oldin** so'rovnoma (sl. 9): "Qaysi biri katta davlat?" Ko'pchilik "Qozog'iston" yoki "ikkalasi ham" deydi — Qozog'iston juda katta-ku.
4. Keyin SELECT. Natija: **Uzbekistan** va **Russia**. Javob — **B**.

**Raqamlar va faktlar** (gapirganda kerak bo'ladi):
- O'zbekiston: maydoni 448 978 km², aholisi 37 mln dan ko'p. Maydoni bo'yicha "katta" emas, lekin aholisi 25 mln dan ko'p — shart bajarildi.
- Qozog'iston: 2 724 900 km² — maydoni bo'yicha dunyoda 9-o'rin. Lekin 3 mln dan kam. Aholisi ~20 mln — 25 mln dan kam. Ikkala shart ham bajarilmadi.
- Rossiya: 17 mln km² dan ortiq, aholisi ~146 mln — ikkala shart ham bajariladi.
- Qirg'iziston (~200 ming km², ~7 mln), Tojikiston (~143 ming km², ~10 mln), Turkmaniston (~491 ming km², ~7 mln) — kichik.
Raqamlar taxminiy, slaydda ham shunday deyilgan. Talaba "aholisi 38 mln-ku" desa — "to'g'ri, yozganim taxminiy; natija o'zgarmaydi".

**Xulosa gap:** "Kompyuter 'taxminan katta'ni bilmaydi. Shart aniq yoziladi va aniq bajariladi. Qozog'iston katta, lekin LeetCode'ning shartiga tushmaydi."

**Vaqt bo'lsa — OR va AND.** `OR` ni `AND` ga almashtirsangiz, faqat Rossiya qoladi: endi ikkala shart ham bajarilishi kerak. Bu 3-amaliydagi WHERE mavzusiga ko'prik bo'ladi.

**Kalit haqida bir gap** (keyingi bo'limga ko'prik): bu jadvalda kalit — davlat nomi (`name ... PRIMARY KEY`). Davlat nomi takrorlanmaydi, shuning uchun kalit bo'la oladi. Talaba familiyasi esa takrorlanadi — u kalit bo'lolmaydi.

**onecompiler'da ishlayotganlar:** butun 2-blokni bir martada joylab Run bosadi — natija pastda chiqadi. U har Run'da hammasini boshidan bajaradi, shuning uchun CREATE ham, SELECT ham bitta oynada tursin.

---

## 7. ER-diagramma: mohiyat, atribut, kalit (sl. 11–12)

**Uy va chizma.** "Uyni chizmasiz qursangiz, keyin devor buzasiz. Bazada devor buzish — millionlab qatorni bir jadvaldan boshqasiga ko'chirish." ER (Entity–Relationship) — mohiyat–aloqa diagrammasi: qog'ozdagi baza.

sl. 11 dagi rasm — bitta narsaning ikki ko'rinishi: chapda chizmadagi **mohiyat** (talaba: talaba_id, familiya, ism, guruh_id), o'ngda bazadagi **jadval** (xuddi shu ustunlar va qatorlar). To'rtta moslik:

| Chizmada | Bazada |
|---|---|
| mohiyat | jadval |
| atribut | ustun |
| bitta yozuv (bitta talaba) | qator |
| aloqa | tashqi kalit (FK) |

**Mohiyatni qanday topish — gapdagi otlar (sl. 12).** Bu eng amaliy usul, talabalar uy vazifasida shundan foydalanadi:
- Mavzuni bir-ikki gap bilan yozing: "Yo'lovchi Afrosiyobning Toshkent–Samarqand reysiga chipta oladi: 5-vagon, 12-o'rin."
- **Otlar** — mohiyat: Yo'lovchi, Reys, Chipta.
- **Fe'llar** — aloqa: "oladi" (yo'lovchi chipta oladi).
- **Xususiyatlar** (son, sana, narx, rang) — atribut: vagon, o'rin — chiptaning atributlari.

Uch gapni ovoz chiqarib o'qing va har birida talabalardan "qaysi so'z ot?" deb so'rang. Uzum gapida "kuryer" ham ot — u ham mohiyat bo'ladi; talaba uni unutsa, "buyurtmani kim olib keladi?" deb eslating.

**Kalit (PK).** "Pasport raqami kabi: har odamda bor, ikki odamda bir xil bo'lmaydi, umr bo'yi o'zgarmaydi." Familiya kalit bo'lolmaydi — guruhda ikki Karimov bo'lishi mumkin. Telefon ham yomon kalit — raqam almashadi. Eng xavfsizi — sun'iy kalit: `talaba_id` (1, 2, 3 ...).

Ehtimoliy savol: **"Pasport raqamini kalit qilsa bo'lmaydimi?"** — Bo'ladi, bu tabiiy kalit. Lekin pasport almashadi (muddati tugaydi), ba'zi talabada hali yo'q bo'lishi mumkin. Shuning uchun amalda sun'iy `id` olinadi, pasport esa alohida ustun (UNIQUE) bo'lib turadi.

---

## 8. Aloqa turlari va tez o'yin (sl. 13–15)

**Ikki savol usuli** — kardinallikni shu ikki savol bilan aniqlash talabaga eng oson:
1. Bitta A'da nechta B bo'lishi mumkin?
2. Bitta B nechta A'ga tegishli bo'lishi mumkin?

Ikkalasiga "ko'p" — M:N. Biriga "bitta", ikkinchisiga "ko'p" — 1:N. Ikkalasiga "bitta" — 1:1.

Misol: "Bitta guruhda nechta talaba?" — ko'p. "Bitta talaba nechta guruhda?" — bitta. Demak, guruh–talaba 1:N.

**Har turga misollar** (slayddagidan tashqari, gapirish uchun):
- 1:1 — fuqaro va ID-karta, avtomobil va davlat raqami, talaba va talabalik guvohnomasi, mamlakat va poytaxt. 1:1 kam uchraydi; ko'pincha ikki jadval bitta qilib qo'yiladi. Alohida saqlash sababi — maxfiylik (pasport ma'lumoti hammaga ko'rinmasin) yoki kam to'ldiriladigan ustunlar.
- 1:N — viloyat va tumanlar, guruh va talabalar, Telegram kanal va postlar, mijoz va buyurtmalar, ona va bolalar. Eng ko'p uchraydigan tur.
- M:N — talaba va fanlar, Telegram'da odam va guruhlar (bir odam ko'p guruhda, guruhda ko'p odam), aktyor va filmlar, buyurtma va mahsulotlar.

**Tez o'yin — javoblar va bahsli joylar:**

| Juftlik | Javob | Nima deyish kerak |
|---|---|---|
| Ona — bola | 1:N | bolaning onasi bitta, onaning bolasi ko'p bo'lishi mumkin. "Ota-ona — bola" esa M:N: bolaning ota-onasi ikkita |
| Shifokor — bemor | M:N | shifokor ko'p bemorni ko'radi, bemor ko'p shifokorga boradi; oraliq — Qabul (sana, tashxis) |
| Futbol klubi — o'yinchi | 1:N | o'yinchi bir paytda bitta klubda. Talaba "transferlar tarixini saqlasak M:N bo'ladi" desa — **u ham to'g'ri**, maqtang: oraliq jadval — Kontrakt (boshlanish, tugash sanasi) |
| Mamlakat — poytaxt | 1:1 | istisno bor: JAR'da uchta poytaxt (Pretoriya, Keyptaun, Blumfontein) — qiziqarli fakt sifatida |
| Muallif — kitob | M:N | ko'pchilik 1:N deydi. "O'tkan kunlar"ning muallifi bitta, lekin darslikning ko'pincha 2–3 muallifi bor. Baza hamma holatni ko'tarishi kerak |
| Instagram: odam — odam (obuna) | M:N | men ko'p odamga obunaman, menga ko'p odam obuna. Ikkala tomon ham bitta jadval — "o'zi bilan o'zi" (sl. 24 C) |
| Telegram kanal — post | 1:N | post bitta kanalda chiqadi (forward — nusxa, alohida post) |
| Yo'lovchi — reys | M:N | oraliq — Chipta (vagon, o'rin, narx) |

O'yin qoidasi: chatga "1 – 1:N, 2 – M:N ..." deb yozishadi, 2 daqiqa. Birinchi bo'lib sakkiztasini to'g'ri yozganni ismi bilan ayting — bu kichik narsa, lekin talabalarni uyg'otadi.

---

## 9. Qarg'a oyog'i va draw.io (sl. 16–18)

**Belgilar (crow's foot):**
- ‖ (ikkita chiziqcha) — "bitta va faqat bitta".
- Qarg'a oyog'i (uch tarmoq) — "ko'p".
- draw.io'da yana doiracha (o) ham uchraydi — "bo'lmasligi ham mumkin" (nol). Masalan, mijozning birorta buyurtmasi bo'lmasligi mumkin — bu LeetCode 183 ning aynan o'zi. Bugun doirachani talab qilmaymiz.

Asosiy qoida: **qarg'a oyog'i "ko'p" tomonda, tashqi kalit (FK) ham o'sha jadvalda.** Guruh ‖——< talaba: oyoq talaba tomonda, `guruh_id` ham talaba jadvalida.

**Chen usuli** (LMS'dagi eski PDF'da): mohiyat — to'rtburchak, atribut — oval, aloqa — romb, chiziq ustida 1 va N. Talaba shunday chizsa ham qabul qiling, muhimi — kalit va kardinallik ko'rinsin.

**draw.io — jonli namoyish (sl. 17–18):**
1. app.diagrams.net → "Device" (kompyuterga saqlash) → Create New Diagram → Blank Diagram.
2. Chap panel pastida **+ More Shapes** → ro'yxatdan **Entity Relation** ni belgilang → Apply. Chap panelda "Entity Relation" bo'limi paydo bo'ladi.
3. **Table** shaklini maydonga torting. Sarlavhani ikki marta bosib — `fakultet`. Qatorlarni ikki marta bosib — `fakultet_id`, `nomi`, `dekan`. Birinchi qator — PK.
4. Qator qo'shish: qatorni tanlab **Ctrl+D** (yoki Ctrl+Enter) — nusxa paydo bo'ladi, keyin nomini o'zgartirasiz. Ortiqcha qator — Delete.
5. Aloqa: Entity Relation bo'limidagi chiziqlardan **1 to Many** ni torting (sichqonchani chiziq ustiga olib borsangiz, nomi chiqadi). Bir uchini "1" jadvalga (fakultet), ikkinchisini "ko'p" jadvalga (guruh) ulang. Qarg'a oyog'i guruh tomonda turishi kerak; teskari bo'lsa — chiziqni tanlab, o'ng panelda uchlarini almashtiring yoki qayta chizing.
6. Xuddi shunday: guruh → talaba, talaba → baho, fan → baho.
7. File → Save as → `karimov_er.drawio`. Keyin File → Export as → PNG.

Chizayotganda har chiziqda talabalardan so'rang: "Bitta guruhda nechta talaba? Bitta talaba nechta guruhda?" Bu kardinallikni ularning o'zi aytishiga olib keladi.

Agar draw.io qotsa yoki vaqt qolmasa — sl. 18 dagi tayyor rasm bilan tushuntiring va "uyda shuni o'zingiz chizasiz" deng.

---

## 10. M:N va oraliq jadval (sl. 19)

Bu darsning eng muhim tushunchasi. Savolni talabalarning o'ziga bering: "Talaba ko'p fan o'qiydi, fanni ko'p talaba o'qiydi. Tashqi kalitni qayerga yozamiz?"
- Talaba jadvaliga `fan_id` yozsak — har talabada bitta katak, demak u bitta fan o'qiydi. Noto'g'ri.
- Fan jadvaliga `talaba_id` yozsak — fanni bitta talaba o'qiydi. Yana noto'g'ri.
- Yechim: o'rtaga yangi jadval — **baho**. Unda ikkala FK bor: `talaba_id` va `fan_id`. Kaliti — ikkalasi birga: `(talaba_id, fan_id)` — bitta talaba bitta fandan bitta baho oladi.

**M:N = ikkita 1:N.** Talaba 1:N baho, fan 1:N baho.

**Oraliq jadvalning o'z ma'lumoti bo'ladi** — bu talabalarga eng ko'p "yoqadigan" fikr, chunki hayotiy:
- Afrosiyob chiptasi — yo'lovchi va reys orasidagi oraliq jadvalning bitta qatori. Vagon, o'rin, narx — na yo'lovchiniki, na reysniki, aynan shu chiptaniki.
- Uzum'dagi buyurtma tarkibi — buyurtma va mahsulot orasida: miqdor (3 dona), o'sha kundagi narx.
- Telegram'dagi a'zolik — odam va guruh orasida: qachon qo'shilgan, admin yoki yo'q.
- Klinikadagi qabul — shifokor va bemor orasida: sana, tashxis.

**So'rovnoma 2:** 1:N da FK qayerga — **B**, "ko'p" tomondagi jadvalga.

---

## 11. LeetCode (sl. 21–25)

### LeetCode nima

leetcode.com — dasturchilar masala yechib mashq qiladigan sayt. Katta IT kompaniyalarda ishga olish suhbatida shunday masalalar beriladi, shuning uchun dasturchilar unda tayyorlanadi. Asosan algoritm masalalari, lekin alohida **Database** bo'limi bor — yuzlab SQL masala. Boshlovchilar uchun **Study Plan → SQL 50** (Top SQL 50) — 50 ta tanlangan masala, bepul. Ro'yxatdan o'tish email, Google yoki GitHub akkaunti bilan; masalani o'qish uchun akkaunt shart emas, yechim yuborish uchun kerak. "Premium" (qulfli) masalalar ham bor — ular bizga kerak emas, darsdagilarning hammasi bepul.

Har bir SQL masala bir xil tuzilgan:
1. `Table: Customers` — jadval nomi va ustunlari (Column Name | Type).
2. Ostida izoh: "id is the primary key", "customerId is a foreign key ..." — kalitlar.
3. "Write a solution to find ..." — nima topish kerak.
4. Example — kirish jadvallari va kutilgan natija.

**Lug'at (sl. 21 pastida):**

| LeetCode'da | Ma'nosi |
|---|---|
| id is the primary key (column with unique values) | id — birlamchi kalit |
| customerId is a foreign key (reference columns) of the ID from the Customers table | customerId — tashqi kalit, Customers jadvalidagi id'ga ishora |
| There is no primary key for this table. It may contain duplicates | kalit yo'q, bir xil qatorlar takrorlanishi mumkin |
| (user_id, follower_id) is the primary key (combination of columns ...) | kalit ikki ustundan (tarkibiy kalit) |
| Return the result table in any order | natija tartibi muhim emas |

Talabalarga ayting: "Inglizchasi qo'rqitmasin — har masalada shu besh-olti ibora takrorlanadi."

Bugungi darsda LeetCode'dan maqsad — **SQL yechish emas, jadval tavsifini o'qish va chizish.** SQL'ni 3–4-amaliyda o'rganamiz; o'shanda shu masalalarga qaytamiz. Quyida har masalaning yechimi siz uchun berilgan — so'rashsa, ko'rsata olasiz. Hammasi PGlite (PostgreSQL 19) da LeetCode'dagi misol ma'lumotlari bilan tekshirilgan, natijalar LeetCode'dagi kutilgan javob bilan bir xil.

### 183. Customers Who Never Order (sl. 22)

**Jadvallar:** Customers (id — PK, name), Orders (id — PK, customerId — FK → Customers.id).
**Savol:** hech narsa buyurtma qilmagan mijozlar.
**Diagramma:** Customers ‖——< Orders, 1:N. Bitta mijozning ko'p buyurtmasi bo'lishi mumkin — yoki birortasi ham bo'lmasligi mumkin (aynan shu masala).
**Misol:** Joe (1), Henry (2), Sam (3), Max (4); buyurtmalar: 1-buyurtma — Sam, 2-buyurtma — Joe. Javob: **Henry, Max**.
**Hayotda:** Uzum'da ro'yxatdan o'tgan, lekin hali hech narsa olmaganlar. Marketing bo'limi ularga promokod yuboradi — ro'yxat aynan shunday so'rov bilan olinadi.

Yechim (siz uchun):

```sql
SELECT name AS Customers
FROM Customers
WHERE id NOT IN (SELECT customerId FROM Orders);

-- yoki LEFT JOIN bilan:
SELECT c.name AS Customers
FROM Customers c
LEFT JOIN Orders o ON o.customerId = c.id
WHERE o.id IS NULL;
```

### 1280. Students and Examinations (sl. 23 A, sl. 24 A)

**Jadvallar:** Students (student_id — PK, student_name), Subjects (subject_name — PK), Examinations (student_id, subject_name — kalit yo'q, takrorlanishi mumkin).
**Diagramma:** Students ‖——< Examinations >——‖ Subjects. **M:N**, oraliq jadval — Examinations.
**Gapirish uchun ikki qiziq joy:**
- Subjects jadvalida kalit — fanning **nomi** (`subject_name`), raqam emas. Bu tabiiy kalit: fan nomlari takrorlanmasa, bo'ladi. Bizda `fan_id` — sun'iy kalit.
- Examinations'da kalit yo'q, chunki bir talaba bir fandan bir necha marta imtihon topshirishi mumkin. Misolda Alice matematikadan 3 marta topshirgan. "Bizda ham shunaqalar bor — qayta topshirish." Agar baho jadvalimizdagidek `(talaba_id, fan_id)` kalit bo'lganida, ikkinchi urinishni yozib bo'lmasdi.

**Savol:** har talaba har fandan necha marta imtihon topshirgan (topshirmagan bo'lsa — 0).

```sql
SELECT s.student_id, s.student_name, sub.subject_name,
       COUNT(e.student_id) AS attended_exams
FROM Students s
CROSS JOIN Subjects sub
LEFT JOIN Examinations e
       ON e.student_id = s.student_id
      AND e.subject_name = sub.subject_name
GROUP BY s.student_id, s.student_name, sub.subject_name
ORDER BY s.student_id, sub.subject_name;
```

Natija: Alice — Math 3, Physics 2, Programming 1; Bob — 1, 0, 1; Alex — 0, 0, 0; John — 1, 1, 1 (12 qator).

### 181. Employees Earning More Than Their Managers (sl. 23 B, sl. 24 B)

**Jadval:** Employee (id — PK, name, salary, managerId).
**Diagramma:** Employee jadvali **o'zi bilan o'zi** bog'langan: managerId shu jadvaldagi id'ga ishora qiladi. 1:N — bitta rahbarning ko'p xodimi bor, har xodimning bitta rahbari (yoki yo'q — eng katta rahbarda managerId bo'sh).
**Nega alohida "Rahbar" jadvali yo'q?** Rahbar ham xodim: uning ham ismi, maoshi bor. Alohida jadval qilsak, bir odam ikki joyda yoziladi. Universitetdan misol: kafedra mudiri ham o'qituvchi.
**Misol:** Joe — 70 000, rahbari Sam (3) — 60 000. Henry — 80 000, rahbari Max (4) — 90 000. Javob: **Joe**.

```sql
SELECT e.name AS Employee
FROM Employee e
JOIN Employee m ON e.managerId = m.id
WHERE e.salary > m.salary;
```

Bitta jadvalga ikki xil nom (`e` — xodim, `m` — rahbar) berib, o'zi bilan birlashtiriladi. Buni 4-amaliyda (JOIN) ko'rsatish mumkin.

### 1729. Find Followers Count (sl. 23 C, sl. 24 C)

**Jadval:** Followers (user_id, follower_id), kalit — ikkalasi birga.
**Diagramma:** **M:N, o'zi bilan o'zi.** Masalada faqat Followers jadvali bor; to'liq chizmada Users jadvali bo'ladi (biz qo'shdik), Followers — uning oraliq jadvali. Ikkala ustun ham foydalanuvchi: biri obuna bo'lgan, biri obunachi.
**Hayotda:** Instagram, Telegram kanallari, TikTok — hammasida shunday jadval bor.
**Nega kalit ikki ustundan?** Bitta odam boshqasiga ikki marta obuna bo'la olmaydi — `(user_id, follower_id)` jufti takrorlanmaydi.
**Misol:** 0 ning obunachisi — 1; 1 ning obunachisi — 0; 2 ning obunachilari — 0 va 1. Javob: (0, 1), (1, 1), (2, 2).

```sql
SELECT user_id, COUNT(follower_id) AS followers_count
FROM Followers
GROUP BY user_id
ORDER BY user_id;
```

### 1527. Patients With a Condition (sl. 25)

**Jadval:** Patients (patient_id — PK, patient_name, conditions). `conditions` da bir nechta kasallik kodi probel bilan yozilgan: "ACNE DIAB100".
**Savol:** 1-tur diabeti borlar — kod DIAB1 bilan boshlanadi. Javob: Bob va George.
**Nega "yomon loyiha":** bitta katakda bir nechta qiymat. Bu 1-ma'ruzadagi birinchi normal shakl (1NF) buzilishi. Natijada qidirish hiylaga aylanadi:

```sql
SELECT patient_id, patient_name, conditions
FROM Patients
WHERE conditions LIKE 'DIAB1%'       -- birinchi kod DIAB1...
   OR conditions LIKE '% DIAB1%';    -- yoki probeldan keyingi kod DIAB1...
```

`LIKE '%DIAB1%'` deb yozish xato: "SADIAB100" kabi boshqa kod ham topilib qoladi, chunki DIAB1 so'z o'rtasida ham uchraydi. LeetCode javobni yashirin test ma'lumotlarida ham tekshiradi, shuning uchun bunday yechim o'tmasligi mumkin.

**To'g'ri loyiha:** bemor (bemor_id, ism) — bemor_kasallik (bemor_id, kasallik_kodi) — kasallik (kasallik_kodi, nomi). M:N, har katakda bitta qiymat. Qidiruv oddiy bo'ladi: `WHERE kasallik_kodi LIKE 'DIAB1%'`. Talabalarga: "Uy vazifasida bitta katakka ikkita telefon yozsangiz — mana shu xato."

---

## 12. Tipik xatolar va uy vazifasini tekshirish (sl. 26, 28)

Har diagrammaga to'rt savol — 30 soniyada tekshirasiz:
1. Har jadvalda PK bormi?
2. Har chiziqda qarg'a oyog'i tomonidagi jadvalda FK bormi?
3. Kamida bitta M:N oraliq jadval bilan chizilganmi, oraliq jadvalda o'z ustuni (miqdor, sana, narx) bormi?
4. Mohiyatlar — ot, atributlar — bitta qiymat, `yoshi` yo'qmi?

Sl. 26 dagi oltita xato va qanday tuzatish:

| Xato | Talabaga nima deyish |
|---|---|
| Kalit yo'q yoki familiya kalit | "Ikki Karimov kelsa-chi? `mijoz_id` qo'ying." |
| Guruh jadvalida `talaba_id` | "Guruh qatoriga 25 talabani qanday sig'dirasiz? FK 'ko'p' tomonga." |
| M:N oraliq jadvalsiz | "Chiziqni qanday jadvalga aylantirasiz? O'rtaga jadval qo'ying." |
| Bitta katakda ikkita telefon | "LeetCode 1527 ni eslang. Bitta katak — bitta qiymat." |
| `yoshi` atributi | "Keyingi yil kim o'zgartiradi? Tug'ilgan sanani saqlang." |
| Mohiyat — fe'l ("Ro'yxatdan o'tkazish") | "Ot qiling: Ro'yxat, Qabul." |

**Ko'chirma va AI belgilari:** ikki talabaning diagrammasi bir xil (bir xil joylashuv, bir xil xato) — ikkalasiga 0 (topshiriqda yozilgan). AI chizgan rasm odatda draw.io fayli bo'lmaydi: faqat PNG, mavzu variantga mos emas yoki atributlar inglizcha va "umumiy" (created_at, updated_at hamma jadvalda). `.drawio` fayl talab qilinishining sababi ham shu.

---

## Ilova A · Lug'at

| O'zbekcha | Inglizcha | Ruscha |
|---|---|---|
| ma'lumotlar bazasi | database | база данных |
| MBBT | DBMS | СУБД |
| mohiyat | entity | сущность |
| atribut | attribute | атрибут |
| birlamchi kalit | primary key | первичный ключ |
| tashqi kalit | foreign key | внешний ключ |
| tarkibiy kalit | composite key | составной ключ |
| aloqa | relationship | связь |
| kardinallik | cardinality | кардинальность (мощность связи) |
| oraliq jadval | junction table | связующая (промежуточная) таблица |
| qarg'a oyog'i | crow's foot | «воронья лапка» |
| so'rov | query | запрос |

## Ilova B · Yakuniy test uchun 10 fakt

1. MBBT — ma'lumotlarni saqlaydigan, boshqaradigan va so'rovlarga javob beradigan dasturiy tizim.
2. PostgreSQL odatda 5432-portda ishlaydi (MySQL — 3306).
3. ER-diagrammada mohiyat — jadval, atribut — ustun.
4. Birlamchi kalit takrorlanmaydi va bo'sh bo'lmaydi.
5. Tashqi kalit boshqa jadvalning birlamchi kalitiga ishora qiladi.
6. 1:N aloqada FK "ko'p" tomondagi jadvalda.
7. M:N aloqa oraliq jadval bilan ifodalanadi; uning kaliti odatda ikki FK'dan iborat.
8. Crow's foot belgisida qarg'a oyog'i — "ko'p" tomoni.
9. Bitta katakda bitta qiymat — birinchi normal shakl (1NF).
10. Jadval o'zi bilan o'zi bog'lanishi mumkin (rahbar ham xodim) — bu rekursiv aloqa.

## Ilova C · Vaqt ortsa

**"LeetCode'ning o'zini chizing."** Kuchli talabalar uchun: LeetCode saytining bazasi qanday bo'lishi mumkin? Javob: Foydalanuvchi, Masala, Urinish (submission: til, natija "Accepted" yoki "Wrong Answer", vaqt), Teg (Easy/Medium/Hard, "Database"). Foydalanuvchi va Masala — M:N, oraliq jadval — Urinish (bitta odam bitta masalaga ko'p marta yuboradi). Masala va Teg — M:N.

**"HEMIS'ni chizing."** Talaba, Guruh, Fan, O'qituvchi, Dars jadvali, Davomat, Baho. Davomat — talaba va dars orasida (M:N, ustuni: keldi/kelmadi).

## Ilova D · Bilmagan savolga

- "Yaxshi savol. Keyingi amaliyotda jadval yaratganda sinab ko'ramiz."
- "Xato matnini LMS forumiga yozing — ko'rib javob beraman."
- Taxmin qilib javob bermang: noto'g'ri javob keyin talabaning boshida qoladi.
