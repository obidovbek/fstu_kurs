# KT 1-ma'ruza — o'qituvchi uchun tayyorgarlik matni

**Kimga:** o'qituvchining o'ziga. Bu talabalar uchun emas. Maqsad: mavzuni o'zingiz tushunib olishingiz va 1 soat erkin, hayotiy misollar bilan gapira olishingiz.
**Dars:** chorshanba, 09.12.2026, 13:00 · BBB. Slaydlar: `slaydlar.pdf` (26 ta). Vaqt rejasi: `konspekt.md`. Dars paytida qarash uchun: `yoriqnoma.pdf`.

**Qanday o'qish kerak (jami ~1 soat):**
1. Bugun kechqurun shu matnni boshidan oxirigacha o'qing (~40 daqiqa). **Qalin** yozilgan gaplar eng muhimi.
2. [A ilovadagi](#a-ilova-jonli-namoyish--5-ta-buyruq) 5 ta buyruqni o'z kompyuteringizda bir marta bajaring (~5 daqiqa). Darsda shular "jonli misol" bo'ladi.
3. Ertaga darsdan oldin faqat `yoriqnoma.pdf` ni bir ko'rib chiqing (~10 daqiqa).

Har bo'limdagi belgilar:
- 🎯 **Bir gapda** — shu blokdan talaba olib ketishi kerak bo'lgan bitta fikr.
- 📖 **O'zingiz uchun** — tushuntirish (talabaga aytish shart emas).
- 🗣 **Talabalarga aytib bering** — tayyor hikoya yoki misol, shundayicha gapirsa bo'ladi.
- 💻 **Jonli namoyish** — ekranni ulashib ko'rsatiladigan narsa.
- ❓ **Chatga savol** — talabalarni jonlantirish uchun (javobni chatga yozishadi).
- ⚠️ **Chalkashtirmang** — o'zingiz ham, talabalar ham ko'p adashadigan joylar.
- 💬 **Agar so'rashsa** — ehtimoliy savollarga javob.

---

## 0. Katta rasm: butun fan 5 daqiqada (o'zingiz uchun)

Kompyuter tarmoqlari fani bitta savolga javob beradi: **ma'lumot bir qurilmadan boshqasiga qanday yetib boradi?** Bu savol uchta kichik savolga bo'linadi:

| Savol | Javob beradigan narsa | Qaysi darsda chuqurroq |
|---|---|---|
| **Kimga?** | Manzillar: MAC, IP, port | 1-, 2-amaliy |
| **Qaysi yo'ldan?** | Switch, router, marshrutlash | 3-, 4-, 5-amaliy, 2-ma'ruza |
| **Qanday qoida bilan?** | Protokollar: Ethernet, IP, TCP, HTTP… | hammasida |

**OSI modeli — fanning mundarijasi.** Keyingi 8 dars aslida shu modelning sathlarini birma-bir ochadi:

| Sath | Keyingi darslar |
|---|---|
| 1–2 (kabel, switch, MAC) | 1-amaliy (birinchi LAN, ping), 3-amaliy (switch sozlash), 4-amaliy (VLAN) |
| 3 (IP, router) | 2-amaliy (IP manzil, subnetting), 5-amaliy (marshrutlash), 2-ma'ruza |
| 4 (TCP, UDP, port) | 2-ma'ruza |
| 7 (DHCP, DNS, Web, pochta) | 6-amaliy, 3-ma'ruza |

Shuning uchun ma'ruza "**Tarmoq xaritasi**" deb ataladi. Talabalarga shunday deyishingiz mumkin: *"Bugun xaritani chizamiz, keyingi 8 darsda shu xarita bo'yicha sayohat qilamiz."*

**Siz bilishingiz shart bo'lgan eng kam narsa** (qolgani bonus):
1. Tarmoq = qurilmalar + oraliq qurilmalar (switch, router) + muhit (kabel, havo) + qoidalar (protokollar).
2. Switch bitta tarmoq ichida **MAC** bo'yicha ishlaydi (2-sath); router tarmoqlarni ulaydi, **IP** bo'yicha yo'l tanlaydi (3-sath).
3. OSI 7 sath, TCP/IP 4 sath; har sathning birligi: bit → kadr → paket → segment → ma'lumot.
4. Jo'natishda ma'lumot "konvertlarga o'raladi" (inkapsulyatsiya), qabul qilishda ochiladi.

---

## Kirish · 0–5 daqiqa · slaydlar 1–4

🎯 **Bir gapda:** 9 ta jonli dars bor; ma'ruzada tushuncha, amaliyotda Packet Tracer bilan o'z qo'lingiz bilan.

🗣 **Darsni hikoya bilan boshlang (1 daqiqa):**
> "Assalomu alaykum. Bir savol bilan boshlaymiz: bugun ertalabdan beri tarmoqdan necha marta foydalandingiz? Telegram'da xabar yozdingiz, Click yoki Payme bilan to'lov qildingiz, YouTube ko'rdingiz, hozir esa LMS orqali shu darsga kirdingiz. Men hozir o'z kompyuterimdan gapiryapman, siz uyingizda eshityapsiz: ovozim yuzlab kilometrni sekundning bir qismida bosib o'tyapti. Bugun shu qanday ishlashining xaritasini chizamiz."

❓ **Chatga savol:** *"Bugun ertalab tarmoqdan foydalangan bitta ilovani chatga yozing."* 20–30 soniya kuting, 3–4 tasini ovoz chiqarib o'qing. Bu talabalarni "uyg'otadi" va kim darsda ekanini ko'rsatadi.

Keyin `konspekt.md` dagi tashkiliy gaplar: 9 dars, Packet Tracer, baholash, dars yozib olinyapti. So'rovnoma 0: "Packet Tracer bormi?"

> **Maslahat:** "Yo'q" deganlar ko'p bo'lsa: "Juma kuni 1-amaliyotgacha o'rnating, havola LMS e'lonida. O'rnatolmasangiz ham darsga kiring, ekranimda ko'rib borasiz."

---

## 1-blok · 5–15 daqiqa · Tarmoq nima · slaydlar 5–8

🎯 **Bir gapda:** tarmoq — kelishilgan qoidalar bo'yicha bir-biri bilan ma'lumot almashadigan qurilmalar; uning 4 qismi bor: oxirgi qurilmalar, oraliq qurilmalar, muhit va qoidalar.

### 1.1. Tarmoqning to'rt qismi — yo'l harakati misolida

📖 Eng yaxshi o'xshatish — **shahar yo'llari**:

| Tarmoqda | Yo'lda | Misol |
|---|---|---|
| Oxirgi qurilmalar (end devices) | Mashinalar: yo'l shulardan boshlanadi va shularda tugaydi | Telefon, noutbuk, printer, server |
| Oraliq qurilmalar | Chorrahalar, svetoforlar, yo'l ko'rsatkichlari | Switch, router, Wi-Fi nuqtasi |
| Muhit (media) | Yo'lning o'zi: asfalt, ko'prik | Mis kabel, optik tola, radio to'lqin (havo) |
| Qoidalar (protokollar) | Yo'l harakati qoidalari | Ethernet, IP, TCP, HTTP |

🗣 *"Yo'l harakati qoidalari bo'lmasa, eng yaxshi yo'lda ham avariya bo'ladi. Tarmoqda ham shunday: protokol — bu ikki qurilma oldindan kelishib olgan qoida: kim birinchi gapiradi, qanday tilda, xabar yetib kelganini qanday tasdiqlaydi."*

**Protokolni odamlar hayotidan tushuntirish:** telefon qo'ng'irog'i ham protokol: "Allo" → "Assalomu alaykum, men Bekzodman" → suhbat → "Xayr" → go'shakni qo'yish. Agar biri "Allo" demasdan gapira boshlasa yoki go'shakni xayrlashmasdan qo'ysa — "protokol buzildi". Kompyuterlar ham aynan shunday qat'iy tartib bilan gaplashadi.

**Server va mijoz (client):** Telegram ilovasi telefoningizda — mijoz; xabarlaringiz saqlanadigan katta kompyuterlar — server. LMS ham shunday: brauzeringiz mijoz, `lms.fstu.uz` server.

### 1.2. Oraliq qurilmalar: hub, switch, router, access point

📖 Bu — darsning eng ko'p so'raladigan qismi. Uchta o'xshatishni yodlab oling:

**Hub (konsentrator) — to'yxonadagi mikrofon.**
🗣 *"To'yda boshlovchi mikrofonga: 'Alisher aka, mashinangizni olib qo'ying!' deydi. Zaldagi 300 kishi hammasi eshitadi, faqat Alisher aka o'rnidan turadi. Hub ham shunday: bir portga kelgan signalni hamma portlarga yuboradi. Kerakli kompyuter oladi, qolganlari tashlab yuboradi. Kamchiligi: hamma eshitadi (xavfsiz emas) va ikki kishi bir vaqtda gapirsa — to'qnashuv (collision). Shuning uchun hub bugun deyarli ishlatilmaydi."*

**Switch (kommutator) — tajribali pochtachi yoki kotiba.**
🗣 *"Katta ofisda kotiba kim qaysi xonada o'tirishini daftarga yozib olgan. Xat kelsa, uni hammaga emas, faqat kerakli xonaga olib boradi. Switch ham har bir portiga qaysi qurilma ulanganini jadvalda saqlaydi (MAC manzil jadvali) va kadrni faqat kerakli portga yuboradi."*

📖 Switch bu jadvalni **o'zi o'rganadi**: kadr kelganda jo'natuvchining MAC manzilini va qaysi portdan kelganini yozib oladi. Qabul qiluvchi hali jadvalda bo'lmasa, birinchi marta hammaga yuboradi (xuddi hub kabi), javob kelgach uni ham yozib oladi. Juma kuni Packet Tracer'da shuni ko'rasiz.

**Router (marshrutizator) — pochtaning saralash markazi yoki navigator.**
🗣 *"Switch faqat 'o'z binosi' ichida ishlaydi. Xat boshqa shaharga ketishi kerak bo'lsa — saralash markazi qaror qiladi: Samarqandga ketadigan xat qaysi mashinaga, qaysi yo'ldan. Router ham shunday: turli tarmoqlarni (masalan, uyingiz tarmog'i va provayder tarmog'ini) ulaydi va paketni IP manzil bo'yicha qaysi yo'ldan yuborishni tanlaydi. Yandex Go'dagi navigatorni eslang: u ham manzilni olib, yo'l tanlaydi."*

**Access point (simsiz ulanish nuqtasi)** — kabelli tarmoqqa "havodagi eshik": telefonlar va noutbuklar radio to'lqin orqali ulanadi.

**Uydagi "Wi-Fi router" — bitta qutida 3–4 qurilma:**
🗣 *"Uydagi Wi-Fi routeringizga qarang. Orqasida 4 ta bir xil rangli port bor (ko'pincha sariq) — bu ichidagi **switch**. Bitta alohida rangli port (ko'pincha ko'k, 'WAN' yoki 'Internet' deb yozilgan) — provayderga ulanadi, bu **router** qismi. Antennalari — **access point**. Optik internet bo'lsa, yonida yana bir quti turadi — bu optik modem (ONT)."*

❓ **Chatga savol:** *"Uyingizdagi routerning orqasida nechta port bor? Rangi qanaqa?"*

### 1.3. Qisqa tarix — hikoya sifatida (2–3 daqiqa)

📖 Sanalarni yodlash shart emas, hikoya muhim. Slaydda sanalar bor.

🗣 Shunday aytib berish mumkin:
> "1957 yilda SSSR birinchi sun'iy yo'ldoshni uchirdi. AQSh bundan cho'chib, 1958 yilda ARPA degan ilmiy agentlik tuzdi. Shu agentlik 1969 yilda 4 ta universitet kompyuterini ulab, **ARPANET** tarmog'ini qurdi — Internetning bobosi.
> Birinchi xabar qiziq bo'lgan: 1969 yil 29 oktyabrda olimlar boshqa kompyuterga 'LOGIN' so'zini yubormoqchi bo'lishgan. 'L' ketdi, 'O' ketdi — va tizim qotib qoldi. Shunday qilib tarixdagi birinchi tarmoq xabari 'LO' bo'lib qoldi.
> 1971 yilda birinchi elektron pochta yuborildi — '@' belgisi o'shanda tanlangan. 1973 yilda Ethernet ixtiro qilindi — bugungi kabelli tarmoqlar asosi. 1974 yilda TCP/IP protokollari yozildi va **1983 yil 1 yanvarda** ARPANET to'liq TCP/IP'ga o'tdi — shu kunni Internetning tug'ilgan kuni deyishadi. 1991 yilda Tim Berners-Lee birinchi veb-saytni ochdi — `info.cern.ch`, u hali ham ishlaydi. 1997 yilda Wi-Fi standarti chiqdi. Bugun dunyoda 5,5 milliarddan ortiq odam Internetdan foydalanadi."

**Paket kommutatsiyasi — ARPANET'ning asosiy g'oyasi** (talabalarga tushuntirsa bo'ladi):
🗣 *"Eski telefon tarmog'ida qo'ng'iroq qilganingizda sizga alohida 'sim yo'li' ajratilardi: gapirmasangiz ham, u sizniki. Bu — kanal kommutatsiyasi. ARPANET boshqacha ishladi: xabar kichik **paketlarga** bo'linadi, har bir paket o'z yo'li bilan boradi va oxirida yig'iladi. Bitta yo'l buzilsa, paketlar boshqa yo'ldan boradi. Bitta yo'ldan minglab odamning paketlari navbat bilan o'tadi — arzon va ishonchli. Bugungi Internet butunlay shunday ishlaydi."*

### ⚠️ Chalkashtirmang
- **Internet ≠ veb (WWW).** Internet — tarmoqlar tarmog'i, ya'ni "yo'llar". Veb (saytlar) — shu yo'llardagi xizmatlardan biri. Elektron pochta, Telegram, onlayn o'yinlar ham Internetda ishlaydi, lekin ular "sayt" emas.
- **Wi-Fi ≠ Internet.** Wi-Fi — faqat telefon bilan uydagi router orasidagi simsiz ulanish (bir necha o'n metr). Internet esa routerdan keyin, provayder orqali keladi. "Wi-Fi bor, internet yo'q" degan holat shundan: telefon routerga ulangan, lekin router provayderga ulanmagan.
- **Modem ≠ router.** Modem signalni bir turdan boshqasiga o'giradi (masalan, optik yorug'likni elektr signalga). Router tarmoqlar orasida yo'l tanlaydi. Uyda ko'pincha ikkalasi bitta qutida.

### 💬 Agar so'rashsa
- **"Switch va router farqi?"** — Switch bitta tarmoq ichida qurilmalarni ulaydi (MAC bo'yicha). Router turli tarmoqlarni ulaydi va yo'l tanlaydi (IP bo'yicha). Uy tarmog'i va Internet — ikki xil tarmoq, ular orasida router turadi.
- **"Hub hozir bormi?"** — Deyarli yo'q, o'rnini switch egallagan. Lekin Packet Tracer'da bor, o'rganish uchun.
- **"Internet kimniki?"** — Hech kimniki emas: minglab provayderlar va kompaniyalarning tarmoqlari o'zaro kelishuv bilan ulangan. Shuning uchun "tarmoqlar tarmog'i".

---

## 2-blok · 15–25 daqiqa · Tasnif, topologiya, standartlar · slaydlar 9–12

🎯 **Bir gapda:** tarmoqlar hajmi bo'yicha PAN/LAN/MAN/WAN bo'ladi; qurilmalar har xil shaklda ulanadi (topologiya), bugun eng ko'pi — yulduz; turli firma qurilmalari bir-birini standartlar tufayli tushunadi.

### 2.1. Hajm bo'yicha — o'zbek hayotidan misollar

| Tur | To'liq nomi | Hudud | Talabalarga misol |
|---|---|---|---|
| **PAN** | Personal Area Network | 1–10 m | Telefon + Bluetooth quloqchin + aqlli soat |
| **LAN** | Local Area Network | xona, bino, kampus | Uydagi Wi-Fi; universitet kompyuter sinfi |
| **MAN** | Metropolitan Area Network | shahar | Provayderning shahar bo'ylab optik tarmog'i; shahar kameralari tarmog'i |
| **WAN** | Wide Area Network | mamlakat, dunyo | Bank filiallari va bankomatlar tarmog'i; Internet — eng katta WAN |

🗣 *"Click orqali to'lov qilganingizda ma'lumot telefoningizdan (PAN, LAN) chiqib, provayder tarmog'i (MAN) orqali bankning boshqa shahardagi serverigacha (WAN) boradi. Bitta to'lovda to'rttalasi ishtirok etadi."*

📖 **Boshqa tasniflar** (slaydda yo'q, vaqt bo'lsa aytasiz):
- **Muhit bo'yicha:** simli va simsiz.
- **Ishlash usuli bo'yicha:** *mijoz–server* (LMS: hamma bitta serverga murojaat qiladi) va *teng huquqli, peer-to-peer* (torrent: har bir kompyuter ham oladi, ham beradi).
- **Egasi bo'yicha:** xususiy (korxona ichki tarmog'i) va umumiy (Internet).

### 2.2. Topologiyalar — "qurilmalar qanday shaklda ulangan"

| Topologiya | Hayotiy o'xshatish | Afzalligi | Kamchiligi |
|---|---|---|---|
| **Shina (bus)** | Bitta koridor, hamma eshik shu koridorga ochiladi | Kabel kam, arzon | Kabel bir joyda uzilsa — hammasi to'xtaydi; hamma bir-birini eshitadi |
| **Yulduz (star)** | Velosiped g'ildiragi: hamma "spitsa" markazga | Bitta kabel uzilsa, faqat bitta kompyuter uziladi; qo'shish oson | Markaz (switch) buzilsa — hammasi to'xtaydi |
| **Halqa (ring)** | Estafeta: "tayoq" qo'lma-qo'l uzatiladi | Navbat bilan, to'qnashuv yo'q | Bitta qurilma buzilsa, halqa uziladi |
| **To'liq bog'langan (mesh)** | Har bir shahardan har bir shaharga to'g'ridan-to'g'ri yo'l | Juda ishonchli: yo'l ko'p | Juda qimmat, kabel juda ko'p |
| **Daraxt (tree)** | Universitet: bosh bino → fakultetlar → xonalar | Kattalashtirish oson | Yuqoridagi tugun buzilsa, pastdagi shox uziladi |

🗣 **Halqa uchun hikoya:** *"Token Ring tarmog'ida 'token' — bu maxsus 'gapirish tayog'i'. Majlisda faqat qo'lida mikrofon bo'lgan odam gapirganiday, faqat tokenni olgan kompyuter ma'lumot yuboradi. Shuning uchun to'qnashuv bo'lmaydi."*

🗣 **Mesh nega qimmat — hisoblab ko'rsating:** to'liq bog'langan tarmoqda kabellar soni = **n·(n−1)/2**.
- 5 ta kompyuter → 5·4/2 = **10** ta kabel;
- 10 ta → **45** ta;
- 50 ta → **1225** ta kabel!
*"Shuning uchun to'liq mesh faqat eng muhim joylarda — masalan, Internetning magistral routerlari orasida ishlatiladi."*

❓ **Chatga savol:** *"Uyingizdagi Wi-Fi tarmog'i qaysi topologiya?"* — Javob: **yulduz**; router markazda, telefonlar unga ulangan.

📖 **Fizik va mantiqiy topologiya** (savol bo'lsa): fizik — kabellar qanday tortilgan; mantiqiy — ma'lumot qanday yuradi. Masalan, hub fizik jihatdan yulduz, lekin mantiqan shina kabi ishlaydi (hammaga yuboradi).

### 2.3. Standartlar — nega kerak?

🗣 **Eng tushunarli misol — temir yo'l:** *"MDH davlatlarida, jumladan O'zbekistonda temir yo'l izining kengligi 1520 mm, Yevropada esa 1435 mm. Shuning uchun Belarus–Polsha chegarasida poyezdlarning g'ildiraklari almashtiriladi — soatlab vaqt ketadi. Standart bo'lmasa, tarmoqda ham shunday bo'lardi: Samsung telefoni Huawei routeriga ulanmasdi."*

Yana misollar: telefon zaryadlovchisi (hozir deyarli hammasi USB-C — standart), elektr rozetka, A4 qog'oz.

**Standart tashkilotlari:**

| Tashkilot | Nima qiladi | Talaba eslab qolishi kerak |
|---|---|---|
| **IEEE** (Elektr va elektronika muhandislari instituti) | Kabel va simsiz tarmoq standartlari — **802 oilasi** | 802.3 = Ethernet, 802.11 = Wi-Fi, 802.15 = Bluetooth/ZigBee |
| **IETF** (Internet muhandisligi guruhi) | Internet protokollari, hujjatlari **RFC** deb ataladi | IP, TCP, HTTP — shu yerdan |
| **ISO** (Xalqaro standartlashtirish tashkiloti) | **OSI modeli** (1984) | |
| **ITU** (Xalqaro elektraloqa ittifoqi, BMT tarkibida) | Telefon, mobil aloqa, X.25 | |

**IEEE 802 — darsda kerak bo'ladiganlari:**
- **802.3** — Ethernet (kabel).
- **802.11** — Wi-Fi. Avlodlari: 802.11n = Wi-Fi 4, 802.11ac = Wi-Fi 5, 802.11ax = Wi-Fi 6, 802.11be = Wi-Fi 7. *"Yangi telefon qutisida 'Wi-Fi 6' yozilgan bo'lsa — bu 802.11ax degani."*
- **802.15.1** — Bluetooth, **802.15.4** — ZigBee (aqlli uy datchiklari).
- **802.1Q** — VLAN. *"4-amaliyotda VLAN'ni sozlaganda shu raqamni yana ko'rasiz."*

🗣 **Qiziqarli fakt (talabalar yaxshi eslab qoladi):** *"IETF har yili 1 aprelda hazil standartlar chiqaradi. 1990 yilda **RFC 1149** chiqqan: 'IP paketlarni kabutar orqali uzatish standarti'. 2001 yilda Norvegiyada dasturchilar buni rostdan sinab ko'rishgan: 9 ta paketni kabutarlarga bog'lab yuborishgan, 4 tasi yetib kelgan. Ya'ni 55% paket yo'qolgan va ping bir necha soat bo'lgan."*

### ⚠️ Chalkashtirmang
- **IEEE 802.3 = Ethernet, 802.11 = Wi-Fi.** Testda shu ikkisini ko'p almashtirishadi.
- **"Wi-Fi" — tijorat nomi, standart esa IEEE 802.11.**

### 💬 Agar so'rashsa
- **"Nega bugun shina ishlatilmaydi?"** — Bitta kabel uzilsa butun tarmoq to'xtaydi, bir vaqtda faqat bitta qurilma gapira oladi. Switch arzonlashgach hamma yulduzga o'tdi.
- **"RFC nima?"** — "Request for Comments", ya'ni "fikr bildirish uchun so'rov". Internet standartlari shunday nomlanadi, raqam bilan: IP — RFC 791, HTTP — RFC 9110.

---

## 3-blok · 25–45 daqiqa · OSI va TCP/IP · slaydlar 13–19 · ASOSIY BLOK

🎯 **Bir gapda:** tarmoq ishi 7 ta (amalda 4 ta) sathga bo'lingan; har sath faqat o'z ishini qiladi va ma'lumotga o'z "konvertini" qo'shadi.

> Bu blokka 20 daqiqa. Vaqt yetmasa, 4-blokni qisqartiring, bu blokni emas.

### 3.1. Nega sathlarga bo'lingan? (slayd 13)

📖 Ma'lumot yuborish — juda murakkab ish: elektr signali, xatolarni tekshirish, manzil topish, yo'qolganini qayta yuborish, shifrlash… Hammasini bitta dasturda yozish mumkin emas. Shuning uchun ish **qavatlarga** bo'lingan: har bir qavat faqat o'z ishini biladi, pastki qavatdan xizmat oladi va yuqorigiga xizmat beradi.

🗣 **Eng kuchli hayotiy dalil:**
> "Telefoningizda Telegram'da yozishib turibsiz, uydan chiqdingiz: telefon Wi-Fi'dan mobil internetga o'tdi. Chat uzildimi? Yo'q. Telegram buni sezmadi ham. Chunki faqat **pastki** sathlar almashdi (Wi-Fi o'rniga 4G), **yuqori** sathlar (Telegram, uning protokollari) o'zgarmadi. Sathlarga bo'lishning foydasi shu: bitta qavatni almashtirsangiz, qolganlari ishlayveradi."

Yana bir foyda — **nosozlikni topish oson**: IT mutaxassisi pastdan yuqoriga tekshiradi: "Kabel ulanganmi? (1-sath) → Wi-Fi'ga ulanganmi? (2) → IP oldimi? (3) → Sayt ochilyaptimi? (7)". (Vaqt qolsa, oxiridagi "Qaysi sath?" o'yinini o'ynating, [D ilova](#d-ilova-vaqt-ortib-qolsa--qaysi-sath-oyini).)

### 3.2. Pochta hikoyasi — OSI'ning 7 sathi bitta posilkada (slayd 14)

📖 Bu o'xshatishni yaxshi o'zlashtirib oling, qolgan hamma narsani shunga bog'lab tushuntirasiz. Vaziyat: **Farg'onadagi talaba Samarqanddagi do'stiga katta kitob (300 bet) jo'natyapti.**

| № | Sath | Pochtada nima bo'ladi | Tarmoqda nima bo'ladi |
|---|---|---|---|
| 7 | **Amaliy** | Siz xat yozasiz: "Salom, mana kitob" — bu **mazmun** | Brauzer HTTP so'rovini tuzadi: "menga shu sahifani ber" |
| 6 | **Taqdimot** | Do'stingiz o'qiy oladigan tilda, lotin yozuvida yozasiz; maxfiy bo'lsa — shifr bilan | Ma'lumot formati (UTF-8, JPEG, MP4), shifrlash (HTTPS), siqish |
| 5 | **Seans** | "Har hafta yozishib turamiz" deb kelishasiz; yozishmani boshlash va tugatish | Aloqa seansini ochish, ushlab turish, yopish |
| 4 | **Transport** | Kitob bitta qutiga sig'maydi → 3 ta qutiga bo'lasiz va raqamlaysiz: 1/3, 2/3, 3/3. "Yetib kelganini tasdiqlang" belgisini qo'yasiz | Ma'lumot **segment**larga bo'linadi va raqamlanadi; **port** — qaysi dasturga; TCP yetib kelganini tekshiradi |
| 3 | **Tarmoq** | Qutiga **manzil** yozasiz: shahar, ko'cha, uy. Pochta yo'lni tanlaydi: Farg'ona → Toshkent → Samarqand | **IP manzil** qo'shiladi → **paket**. Routerlar yo'l tanlaydi |
| 2 | **Kanal** | Har bir pochta bo'limidan **keyingi bo'limgacha** yo'l varaqasi: "Farg'ona → Qo'qon". Qo'qonda bu varaqa olib tashlanib, yangisi yopishtiriladi: "Qo'qon → Toshkent" | **MAC manzil** qo'shiladi → **kadr**. Faqat qo'shni qurilmagacha; har routerda yangilanadi |
| 1 | **Fizik** | Mashina, yo'l, asfalt — qutilarni jismonan tashiydi | **Bitlar** elektr, yorug'lik yoki radio signal bo'lib kabeldan/havodan o'tadi |

**Eng muhim xulosa (2- va 3-sath farqi):** qutidagi asosiy manzil (IP) Farg'onadan Samarqandgacha **o'zgarmaydi**, yo'l varaqasi (MAC) esa **har bir bo'limda almashadi**. Ya'ni IP — oxirgi manzil, MAC — faqat "keyingi qadam".

**Har sathni yana bir marta, oddiy tilda:**

**7 — Amaliy (Application).** Dasturlar foydalanadigan **protokollar**: HTTP/HTTPS (sayt), DNS (nomni IP'ga o'girish), SMTP/IMAP (pochta), FTP (fayl). ⚠️ Chrome yoki Telegram'ning *o'zi* 7-sath emas — ular ishlatadigan protokol 7-sath.

**6 — Taqdimot (Presentation).** Ma'lumotning **ko'rinishi**: format, kodlash, shifrlash, siqish.
🗣 *"Telefonda kimdir yuborgan matn '�������' bo'lib ochilganini ko'rganmisiz? Yoki kirill harflari g'alati belgilarga aylanganini? Bu — kodlash mos kelmagan, ya'ni taqdimot sathidagi muammo. Brauzerdagi qulf belgisi (HTTPS) — shifrlash, u ham shu sathning ishi."*

**5 — Seans (Session).** Aloqani **ochish, ushlab turish, yopish**.
🗣 *"LMS'ga bir marta parol bilan kirasiz, keyin sahifadan sahifaga o'tsangiz, har safar parol so'ramaydi — seans ochiq. 2 soat hech narsa qilmasangiz, 'seans tugadi, qayta kiring' deydi. Katta fayl yuklayotganda internet uzilib, keyin to'xtagan joyidan davom etsa — bu ham seans sathining g'oyasi."*

**4 — Transport.** Ikki vazifa: (1) **qaysi dasturga** — port raqami; (2) **qanday yetkazish** — TCP yoki UDP.
- **Port:** bitta kompyuterda bir vaqtda brauzer, Telegram va BBB ishlayapti. Kelgan ma'lumot qaysi biriga? Port raqami hal qiladi. HTTP = 80, HTTPS = 443, DNS = 53.
- **TCP — ro'yxatli (buyurtma) xat:** yetib kelganini tasdiqlaydi, yo'qolganini qayta yuboradi, tartibini tiklaydi. Sekinroq, lekin ishonchli. Sayt, fayl, pochta, Telegram xabarlari.
- **UDP — jonli radio efiri:** yuboradi va tekshirmaydi. Tez, lekin bo'lak yo'qolsa — yo'qoldi. Video qo'ng'iroq, onlayn o'yin, DNS so'rovi.

🗣 **BBB'ning o'zidan misol — juda ta'sirli:**
> "Hozir siz meni eshityapsiz. Ovozim asosan **UDP** orqali kelyapti. Agar ovoz bir soniya 'xirillab' yoki uzilib qolsa — demak bir nechta paket yo'qoldi, va ular qayta so'ralmadi. Nega? Chunki 2 soniya oldingi so'zni hozir eshitishdan foyda yo'q — jonli suhbatda tezlik muhimroq. Lekin LMS'dan PDF yuklab olsangiz, bitta bayt ham yo'qolmasligi kerak — u yerda **TCP**."

🗣 **TCP aloqani qanday boshlaydi (3 qadamli salomlashish):** *"Telefonda: 'Allo, eshityapsizmi?' — 'Ha, eshityapman, siz meni eshityapsizmi?' — 'Ha, eshityapman.' Shundan keyingina asosiy gap boshlanadi. TCP ham shunday: SYN → SYN-ACK → ACK."*

**3 — Tarmoq (Network).** **IP manzil** va **yo'l tanlash** (marshrutlash). Qurilma — **router**.
- IP manzil — "yashash manzili": tarmoq o'zgarsa, o'zgaradi. Uyda bir IP, universitet Wi-Fi'ida boshqa IP.
- IPv4 manzil 4 ta sondan iborat, har biri 0–255: `192.168.1.10`. Jami ~4,3 milliard manzil — dunyoga yetmay qolgan. Shuning uchun: (1) uydagi 10 ta qurilma Internetga **bitta tashqi IP** bilan chiqadi (NAT), (2) yangi IPv6 yaratilgan (3-ma'ruzada).
- `192.168.x.x` va `10.x.x.x` — **ichki (xususiy)** manzillar; Internetda ko'rinmaydi, faqat uy/ofis ichida.
- **TTL** — paketning "umri": har router 1 ga kamaytiradi, 0 bo'lsa paket tashlanadi. Paket abadiy aylanib yurmasligi uchun.

**2 — Kanal (Data Link).** Qo'shni qurilmaga **kadr** bilan yetkazish, **MAC manzil**, xatoni aniqlash. Qurilma — **switch**. Wi-Fi ham 2-sathda ishlaydi (o'z kadrlari bor).
- MAC manzil — tarmoq kartasining "pasporti": 6 bayt, 16 lik sanoqda: `00:1A:2B:3C:4D:5E`. **Birinchi yarmi — ishlab chiqaruvchi** kodi.
- Kadr oxirida "nazorat yig'indisi" (FCS) bor: yo'lda bitta bit buzilsa, qabul qiluvchi buni sezadi va kadrni tashlaydi.
- 🗣 *"Uydagi routerda 'MAC filtr' degan sozlama bor: farzandingiz telefonini MAC manzili bo'yicha kechasi Internetdan uzib qo'yishingiz mumkin. Yangi telefonlar esa xavfsizlik uchun har Wi-Fi tarmog'iga 'tasodifiy MAC' bilan ulanadi."*

**1 — Fizik (Physical).** Bitlarni (0 va 1) **signalga** aylantirish: misda — elektr kuchlanishi, optikada — yorug'lik chaqnashi, Wi-Fi'da — radio to'lqin. Kabel, ulagich (RJ-45), hub, repiter. Muammo misoli: kabel uzilgan, routerdagi chiroq yonmayapti.

**Eslab qolish uchun jumla** (pastdan yuqoriga, inglizcha bosh harflar):
**P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way → Physical, Data link, Network, Transport, Session, Presentation, Application.
🗣 *"O'zbekcha o'zingiz to'qib ko'ring, chatga yozing — eng yaxshisini keyingi darsda aytaman."* (Talabalarga kichik ijodiy topshiriq; qiziqtiradi.)

### 3.3. Uchta manzil (slayd 15)

| Manzil | Sath | Hayotdagi o'xshashi | O'zgaradimi? | Ko'rinishi |
|---|---|---|---|---|
| **MAC** | 2 | Pasport, JShShIR — shaxsning o'zi | Yo'q, kartaga zavodda yoziladi | `00:1A:2B:3C:4D:5E` |
| **IP** | 3 | Yashash manzili | Ha, tarmoqqa qarab | `192.168.1.10` |
| **Port** | 4 | Ko'p qavatli uyda kvartira raqami (uyga keldi, endi kimga?) | Dasturga bog'liq | 80, 443, 53 |

🗣 *"Pochtachi avval shahar va ko'chani topadi (IP), uyga keladi, keyin kvartira raqamiga qaraydi (port), eshik oldida esa kimligingizni tekshiradi (MAC). Uchalasi birga ishlaydi."*

**Qurilma → sath (testda albatta bo'ladi):** hub, repiter, kabel — **1**; switch, Wi-Fi nuqtasi — **2**; router — **3**.

💻 **Jonli namoyish (2 daqiqa):** cmd'da `ipconfig /all` — o'z kompyuteringizning MAC manzili ("Physical Address") va IP manzilini ("IPv4 Address") ko'rsating. 🗣 *"Mana mening kompyuterimning pasporti va hozirgi manzili. Siz ham hozir o'z kompyuteringizda `ipconfig /all` deb yozing, chatga faqat MAC manzilning birinchi uch juftini yozing."* (Birinchi uch juft = ishlab chiqaruvchi; to'liq manzilni yozdirmang.) Tafsilot — [A ilova](#a-ilova-jonli-namoyish--5-ta-buyruq).

### 3.4. TCP/IP modeli (slayd 16)

📖 **Tarixiy fakt — muhim:** TCP/IP **avval** paydo bo'lgan (1974–1983, amaliyotdan), OSI **keyin** (1984, nazariy model sifatida). Internet TCP/IP'da qurilgan va shunday qolgan.

🗣 *"OSI — darslikdagi xarita, TCP/IP — haqiqiy yo'l. OSI'ni bilish kerak, chunki mutaxassislar shu tilda gaplashadi: 'bu 2-sath muammosi', 'bu 3-sath switch' deyishadi. Lekin kompyuteringizda aslida TCP/IP ishlaydi."*

| TCP/IP sathi | OSI'dagi sathlar | Protokollar |
|---|---|---|
| **Amaliy** | 7 + 6 + 5 | HTTP, DNS, FTP, SMTP |
| **Transport** | 4 | TCP, UDP |
| **Internet** | 3 | IP, ICMP (ping), ARP |
| **Tarmoqqa kirish** | 2 + 1 | Ethernet, Wi-Fi |

📖 Ba'zi kitoblarda **5 sathli** model uchraydi (TCP/IP, lekin pastki sath fizik va kanalga ajratilgan). Talaba "kitobda 5 ta deyilgan" desa — xato emas, bu oraliq variant.

### 3.5. Inkapsulyatsiya (slayd 17)

🎯 Jo'natishda har sath ma'lumotga **o'z sarlavhasini (header)** qo'shadi — xuddi konvertni yana kattaroq konvertga solgandek. Qabul qiluvchida teskari tartibda ochiladi — **dekapsulyatsiya**.

```
Ma'lumot:                                  [ HTTP: "sahifani ber" ]
Transport (+port):                 [TCP sarlavha | ma'lumot]            → SEGMENT
Tarmoq (+IP):              [IP sarlavha | TCP | ma'lumot]               → PAKET
Kanal (+MAC):   [Eth sarlavha | IP | TCP | ma'lumot | FCS]              → KADR
Fizik:          0101100101110010110...                                  → BITLAR
```

🗣 *"Matryoshkani eslang: eng kichigi — sizning xabaringiz, har sath uni o'z qo'g'irchog'iga soladi. Qabul qiluvchi tomonda har sath faqat o'z qo'g'irchog'ini ochadi va ichidagini yuqoriga uzatadi."*

**Birliklarni eslab qolish:** "**B**ir **K**itob **P**ochtadan **S**ekin keldi" → **B**it, **K**adr, **P**aket, **S**egment (pastdan yuqoriga: 1, 2, 3, 4).

🗣 **Ko'prik keyingi darsga:** *"Juma kuni Packet Tracer'ning Simulation rejimida xuddi shu konvertlarni ekranda ko'rasiz: paketni bosasiz — ichida qatlam-qatlam sarlavhalar."*

### 3.6. Hammasini bog'laydigan hikoya: "lms.fstu.uz ni ochganingizda nima bo'ladi"

📖 Vaqt bo'lsa (3–4 daqiqa), shu hikoya bilan blokni yakunlang. Hammasi 1 soniyadan kam vaqtda bo'ladi:

1. Telefoningiz Wi-Fi'ga ulanganda router unga **IP manzil** bergan (DHCP — 6-amaliyotda o'rganasiz).
2. Siz `lms.fstu.uz` deb yozasiz. Kompyuter faqat raqamlarni tushunadi, shuning uchun **DNS**dan so'raydi: "lms.fstu.uz ning IP manzili qanday?" *(DNS — telefoningizdagi kontaktlar ro'yxati: ismni yozasiz, telefon raqamni o'zi topadi.)*
3. IP ma'lum bo'ldi. Lekin bu boshqa tarmoq → paketni uydagi **routerga** yuborish kerak. Routerning MAC manzili **ARP** orqali topiladi.
4. Brauzer server bilan **TCP** aloqa ochadi (3 qadamli salomlashish), port **443** (HTTPS).
5. Aloqa **shifrlanadi** (qulf belgisi).
6. Brauzer **HTTP** so'rov yuboradi: "bosh sahifani ber". So'rov konvertlarga o'raladi (segment → paket → kadr → bitlar).
7. Paket 5–15 ta **router** orqali sakrab o'tadi; har birida MAC almashadi, IP o'zgarmaydi.
8. Server javob qaytaradi, javob segmentlarga bo'linib keladi, TCP ularni tartib bilan yig'adi, brauzer sahifani chizadi.

### ⚠️ Chalkashtirmang
- **Segment (4) — paket (3) — kadr (2) — bit (1).** Testdagi eng ko'p xato.
- **Switch — 2-sath, router — 3-sath.** ("Layer 3 switch" degan qurilma ham bor — router ishini ham qila oladigan switch, korxonalarda. Testda oddiy switch = 2.)
- **"Port" so'zining ikki ma'nosi:** (1) switch yoki routerdagi **fizik uya** — kabel ulanadigan joy; (2) transport sathidagi **raqam** — 80, 443. Kontekstga qarab ajrating, talabalarga ham ayting.
- **OSI 7 sath, TCP/IP 4 sath.** TCP/IP'dagi "Amaliy" sath OSI'ning 3 ta sathini o'z ichiga oladi.
- **7-sath — dastur emas, protokol.** Chrome emas, HTTP.

### 💬 Agar so'rashsa
- **"Nega OSI'da 7, TCP/IP'da 4 ta?"** — TCP/IP amaliyotdan chiqqan: yuqori 3 sathni dasturning o'zi bajaradi, pastki 2 sathni tarmoq kartasi bajaradi — alohida ajratish shart bo'lmagan.
- **"Wi-Fi qaysi sathda?"** — 1 va 2 (radio signal + Wi-Fi kadrlari).
- **"Firewall qaysi sathda?"** — Oddiysi 3–4-sathda (IP va port bo'yicha to'sadi), zamonaviylari 7-sathgacha qaraydi. 3-ma'ruzada.
- **"ARP qaysi sathda?"** — 2 va 3 orasida: IP manzil bo'yicha MAC'ni topadi. TCP/IP'da "Internet" sathiga kiritiladi.
- **"VPN nima?"** — Ochiq Internet ichidagi shifrlangan "tunnel". 3-ma'ruzada.
- **"MAC o'zgartirsa bo'ladimi?"** — Kartaga zavodda yozilgan, lekin dastur orqali boshqasini ko'rsatish mumkin (telefonlardagi "tasodifiy MAC" shu).

---

## 4-blok · 45–53 daqiqa · Fizik muhit va Ethernet · slaydlar 20–21

🎯 **Bir gapda:** ma'lumot mis kabelda elektr, optikada yorug'lik, havoda radio to'lqin bo'lib yuradi; LAN'larning asosiy texnologiyasi — Ethernet.

> Vaqt kam qolsa, bu blokdan faqat 3 narsa: kabel turlari jadvali, Mbit va MB farqi, Ethernet kadrida MAC manzillar bor.

### 4.1. Kabellar (slayd 20)

**O'ralgan juftlik (UTP, "vitaya para")** — ofis va uydagi oddiy kabel.
- Ichida 8 ta sim, juft-juft o'ralgan (4 juft). **Nega o'ralgan?** Tashqi elektromagnit shovqin ikkala simga bir xil ta'sir qiladi va o'ralganda bir-birini "so'ndiradi". Qancha zich o'ralsa, shuncha sifatli.
- Ulagichi — **RJ-45** (telefon ulagichidan biroz kattaroq).
- Kategoriyalar: **Cat5e** — 1 Gbit/s; **Cat6** — 1 Gbit/s, qisqa masofada 10 Gbit/s; **Cat6a** — 10 Gbit/s. Hammasida chegara — **100 metr**.
- **UTP** — ekransiz, **STP** — folga bilan ekranlangan (zavod sexlari kabi shovqinli joylar uchun).
- 🗣 **Ko'prik:** *"Juma kuni Packet Tracer'da ikki xil kabel tanlaysiz: **to'g'ri (straight-through)** — har xil qurilmalarni ulash uchun (kompyuter–switch), **kesishgan (crossover)** — bir xil qurilmalarni ulash uchun (kompyuter–kompyuter)."*

**Koaksial** — televizor antenna kabeli. Eski Ethernet shu bilan ishlagan, hozir asosan kabel televideniyesida.

**Optik tola** — shisha ip, ichida **yorug'lik** yuradi.
- Afzalliklari: juda tez (10–100+ Gbit/s), juda uzoq (o'nlab km), elektromagnit shovqin va chaqmoq ta'sir qilmaydi, ulanib "eshitish" juda qiyin.
- **Bir modali** (single-mode, ko'pincha sariq qobiq) — lazer, km'lab masofa; **ko'p modali** (multi-mode, to'q sariq yoki moviy) — yuzlab metr, bino ichida.
- 🗣 *"Ko'p provayderlar hozir uyga optika tortib beradi — eshik yonida kichik oq quti (ONT) turgan bo'lsa, sizda optika bor."*

🗣 **Afsonani buzing (talabalar ko'pincha bilmaydi):**
> "Sizningcha, Amerikadagi saytga ulanganingizda ma'lumot qayerdan o'tadi — sun'iy yo'ldoshdanmi? Yo'q! Qit'alararo trafikning **99% dan ortig'i okean tubidagi optik kabellar** orqali o'tadi. Okean tubida yuz minglab kilometr kabel yotibdi. Sun'iy yo'ldosh — faqat kabel yo'q joylar uchun."

**Simsiz muhit:**
- **Wi-Fi 2,4 GHz** — uzoqroqqa yetadi, devordan yaxshi o'tadi, lekin sekinroq va shovqinli. **5 GHz** — tezroq, lekin devor uni ko'proq to'sadi.
- 🗣 *"Mikroto'lqinli pech ham 2,4 GHz atrofida ishlaydi. Oshxonada pech yoqilganda Wi-Fi sekinlashganini sezganmisiz? Sababi shu."*
- Mobil aloqa (4G, 5G), Bluetooth, sun'iy yo'ldosh (Starlink).

### 4.2. O'tkazuvchanlik va kechikish

| Tushuncha | Nima | O'lchov | O'xshatish |
|---|---|---|---|
| **O'tkazuvchanlik** (bandwidth) | Sekundiga qancha ma'lumot o'tadi | Mbit/s, Gbit/s | Avtomagistraldagi **polosalar soni** |
| **Kechikish** (latency) | Bitta paket qancha vaqtda yetib boradi | millisekund (ms) | Farg'onadan Toshkentgacha **yo'l vaqti** |

🗣 *"Polosa ko'p bo'lsa, bir vaqtda ko'p mashina o'tadi (film tez yuklanadi). Lekin yo'l qancha keng bo'lmasin, Toshkentgacha baribir bir necha soat ketadi — bu kechikish. Film ko'ruvchiga o'tkazuvchanlik muhim, onlayn o'yinchiga esa kechikish ('ping') muhim."*

🗣 **Hamma uchraydigan hayotiy savol — Mbit va MB:**
> "Provayder '100 Mbit/s' tarif sotadi, lekin fayl yuklasangiz brauzer '12 MB/s' ko'rsatadi. Aldashyaptimi? Yo'q! **1 bayt = 8 bit.** 100 Mbit/s ÷ 8 = **12,5 MB/s**. Provayder **bit**da (kichik **b**), brauzer **bayt**da (katta **B**) yozadi."

📖 Fizik chegara: optikada yorug'lik ~200 000 km/s tezlikda yuradi, ya'ni har 1000 km ga kamida ~5 ms. Shuning uchun Amerikadagi serverga ping hech qachon 1 ms bo'lmaydi.

💻 **Jonli namoyish (1 daqiqa):** `ping 8.8.8.8` — "time=…ms" — bu kechikish. [A ilova](#a-ilova-jonli-namoyish--5-ta-buyruq).

### 4.3. Ethernet (slayd 21)

📖 **Ethernet (IEEE 802.3)** — kabelli LAN'larning asosiy texnologiyasi. 1973 yilda ixtiro qilingan, shundan beri ko'p marta tezlashgan, lekin nomi va asosiy g'oyasi o'zgarmagan:
10 Mbit/s → **Fast Ethernet** 100 Mbit/s → **Gigabit Ethernet** 1 Gbit/s → 10, 40, 100, 400 Gbit/s.

**Nomlar qanday o'qiladi:** `100BASE-TX`, `1000BASE-T` → **tezlik (Mbit/s) + BASE + muhit** (T = o'ralgan juftlik, F/SX/LX = optika).

**Ethernet kadri** (2-sath konverti):

| Preambula | **Qabul qiluvchi MAC** | **Jo'natuvchi MAC** | Tur | Ma'lumot (46–1500 bayt) | FCS (nazorat) |
|---|---|---|---|---|---|

🗣 *"E'tibor bering: kadrda **birinchi** qabul qiluvchining manzili turadi. Nega? Switch kadrning boshini o'qishi bilan qayerga yuborishni bilib oladi va oxirini kutmasdan uzata boshlaydi — vaqt tejaladi. Oxiridagi FCS — nazorat yig'indisi: yo'lda bitta bit buzilsa ham, qabul qiluvchi sezadi."*

**To'qnashuv (collision) — BBB misolida:**
🗣 *"Eski Ethernet'da (hub davrida) hamma bitta 'sim'da gaplashgan — xuddi BBB'da hammangiz bir vaqtda mikrofonni yoqsangiz bo'ladigan holat: hech kim hech narsani tushunmaydi. Buni to'qnashuv deyiladi. Qoida shunday edi: avval tingla, jim bo'lsa gapir; to'qnashsang — tasodifiy vaqt kutib qayta urin (CSMA/CD). Bugun switch har bir kompyuterga alohida 'yo'lak' beradi va ikki tomonlama (full-duplex) ishlaydi — to'qnashuv bo'lmaydi."*

### 4.4. Eski WAN texnologiyalari (slayd 21, 1 daqiqa)

📖 Dasturda bor (M5), testda chiqishi mumkin, lekin chuqur kirmang:

| Texnologiya | Qachon | Xususiyati | Qayerda ishlatilgan |
|---|---|---|---|
| **X.25** | 1970-yillar | Sekin, lekin har qadamda xatoni tekshiradi (o'sha davr liniyalari yomon edi) | Banklar, bankomatlar, kassa terminallari |
| **Frame Relay** | 1990-yillar | Tezroq: xatoni tekshirishni oxirgi qurilmalarga qoldirgan | Korxona filiallarini ulash |
| **ATM** | 1990-yillar | Ma'lumot **53 baytlik** bir xil "yacheyka"larda (5 bayt sarlavha + 48 bayt ma'lumot); ovoz, video va ma'lumot birga | Provayder magistrallari |

🗣 *"Bugun ularning o'rnini optika, Metro Ethernet va MPLS egallagan. Bular — tarmoqlar tarixidagi 'eski poyezdlar'."*

⚠️ **ATM** bu yerda — *Asynchronous Transfer Mode*, bankomat emas! (Inglizchada bankomat ham "ATM" — qiziq tasodif, talabalarga hazil sifatida aytsa bo'ladi.)

---

## Xulosa · 53–60 daqiqa · slaydlar 22–26

🗣 **Butun darsni bitta jumlada yakunlang:**
> "Ma'lumot ilovada tug'iladi, har sathda yangi konvertga o'raladi, kabel yoki havo orqali bit bo'lib ketadi; switch uni MAC bo'yicha qo'shni qurilmaga yetkazadi, routerlar IP bo'yicha yo'l topadi, qabul qiluvchida esa konvertlar teskari tartibda ochiladi."

Keyin `konspekt.md` dagi 3 ta yakuniy savol (so'rovnoma) va uy vazifasi. Oxirgi gap:
> "Juma kuni 13:00 da 1-amaliyot. Packet Tracer'ni o'rnatib keling — bugungi xaritani o'z qo'lingiz bilan quramiz."

---

## A ilova. Jonli namoyish — 5 ta buyruq

**Bugun kechqurun bir marta sinab ko'ring.** Windows: `Win + R` → `cmd` → Enter. Ertaga dars boshlanishidan oldin cmd oynasini ochib qo'ying, kerak bo'lganda ekranni ulashasiz.

| Buyruq | Nimani ko'rasiz | Talabalarga nima deysiz | Qaysi blokda |
|---|---|---|---|
| `ipconfig /all` | **Physical Address** (MAC), **IPv4 Address** (IP), **Default Gateway** (routeringiz IP'si), **DNS Servers** | "Mana pasport (MAC), mana manzil (IP), mana uydan chiqish eshigi — router (Gateway)." | 3-blok, uchta manzil |
| `ping 8.8.8.8` | 4 ta javob: `time=25ms TTL=…` | "8.8.8.8 — Google'ning DNS serveri. time — kechikish, paket borib-kelgan vaqt." | 4-blok, kechikish |
| `tracert -d -h 15 google.com` | 1, 2, 3… qatorlar — har biri bitta **router** | "Paket Google'gacha shuncha routerdan o'tdi. Birinchi qator — uydagi routerim." | 3-blok, router / 3.6 hikoya |
| `nslookup lms.fstu.uz` | `Address: …` — LMS serverining IP manzili | "Biz nom yozamiz, kompyuter raqam (IP) bilan ishlaydi. DNS — kontaktlar ro'yxati." | 3.6 hikoya |
| `arp -a` | IP manzil ↔ MAC manzil jadvali | "Kompyuterim qo'shnilarining IP va MAC'ini eslab qolgan — bu ARP jadvali." | 3-blok (ixtiyoriy) |

**Bilib qo'ying (hayron qolmaslik uchun):**
- `tracert` 20–40 soniya ishlaydi. Ba'zi qatorlarda `*  *  *  Request timed out` chiqadi — bu normal: ba'zi routerlar javob bermaslikka sozlangan. Talabalarga ham shunday ayting.
- `ipconfig /all` da bir nechta adapter chiqadi (Wi-Fi, Ethernet, virtual, Docker…). Qaysi biri ishlayotganini ko'rish uchun **IPv4 Address** to'ldirilgan va "Media disconnected" yozilmagan adapterga qarang.
- IP `192.168.x.x` bo'lsa — bu ichki manzil, ekranda ko'rsatish xavfsiz. Tashqi IP'ingiz bu buyruqlarda ko'rinmaydi.
- IP `169.254.x.x` bo'lsa — kompyuter routerdan IP ololmagan (DHCP ishlamagan). Bu ham yaxshi misol: "IP yo'q — internet yo'q, 3-sath muammosi".

---

## B ilova. Lug'at — o'zbekcha · inglizcha · ruscha

Talabalar ruscha yoki inglizcha atama ishlatsa, tanib olish uchun.

| O'zbekcha | Inglizcha | Ruscha |
|---|---|---|
| Kommutator | Switch | Коммутатор |
| Marshrutizator | Router | Маршрутизатор |
| Konsentrator | Hub | Концентратор |
| Simsiz ulanish nuqtasi | Access point | Точка доступа |
| O'ralgan juftlik | Twisted pair (UTP) | Витая пара |
| Optik tola | Optical fiber | Оптоволокно |
| Kadr | Frame | Кадр |
| Paket | Packet | Пакет |
| Segment | Segment | Сегмент |
| Kanal sathi | Data link layer | Канальный уровень |
| Tarmoq sathi | Network layer | Сетевой уровень |
| Transport sathi | Transport layer | Транспортный уровень |
| Seans sathi | Session layer | Сеансовый уровень |
| Taqdimot sathi | Presentation layer | Уровень представления |
| Amaliy sath | Application layer | Прикладной уровень |
| Fizik sath | Physical layer | Физический уровень |
| O'tkazuvchanlik | Bandwidth | Пропускная способность |
| Kechikish | Latency | Задержка |
| Asosiy shlyuz | Default gateway | Шлюз по умолчанию |
| Inkapsulyatsiya | Encapsulation | Инкапсуляция |
| Yulduz / shina / halqa / to'liq bog'langan | Star / bus / ring / mesh | Звезда / шина / кольцо / ячеистая |
| To'qnashuv | Collision | Коллизия |

---

## C ilova. Yakuniy test uchun 15 ta "albatta biladigan" fakt

Darsda shularni urg'u bilan ayting — talabalar testda shulardan uchratadi.

1. ARPANET — 1969; Internet TCP/IP'ga o'tgan kun — 1983 yil 1 yanvar; WWW — 1991.
2. LAN — bino; MAN — shahar; WAN — mamlakat/dunyo; PAN — 10 m gacha.
3. Bugungi LAN'larda eng ko'p topologiya — **yulduz**.
4. To'liq bog'langan tarmoqda kabellar soni — **n(n−1)/2**.
5. IEEE 802.3 — **Ethernet**; 802.11 — **Wi-Fi**; 802.15 — Bluetooth.
6. OSI — **ISO**, 1984 yil, **7 sath**; TCP/IP — **4 sath**.
7. OSI tartibi (pastdan): Fizik, Kanal, Tarmoq, Transport, Seans, Taqdimot, Amaliy.
8. Birliklar: **bit (1), kadr (2), paket (3), segment (4)**.
9. Hub — 1, switch — 2, router — 3-sath.
10. MAC — 2-sath, **48 bit** (6 bayt); IP (IPv4) — 3-sath, **32 bit**; port — 4-sath.
11. TCP — ishonchli, aloqa o'rnatadi; UDP — tez, tasdiqsiz.
12. HTTP — 80, HTTPS — 443, DNS — 53.
13. HTTP, DNS, FTP, SMTP — amaliy sath; TCP, UDP — transport; IP, ICMP — tarmoq/Internet.
14. UTP — 100 m gacha; optika — km'lab, elektromagnit shovqin ta'sir qilmaydi.
15. ATM yacheykasi — **53 bayt**; X.25, Frame Relay, ATM — eski WAN texnologiyalari.

---

## D ilova. Vaqt ortib qolsa — "Qaysi sath?" o'yini

Darsni jonlantirishning eng oson yo'li. Vaziyatni o'qiysiz, talabalar chatga sath raqamini yozadi. Birinchi to'g'ri javob bergan talabani ismi bilan maqtang.

| Vaziyat | Javob |
|---|---|
| Kabelni sichqon kemirib qo'ydi | **1** — fizik |
| Routerdagi chiroq yonmayapti | **1** |
| Telefon Wi-Fi'ga ulanmayapti, parol xato | **2** — kanal |
| Switch kadrni kerakli portga yubordi | **2** |
| Kompyuter IP ololmadi (169.254…) | **3** — tarmoq |
| Router paketga yo'l tanladi | **3** |
| Video qo'ng'iroqda ovoz bo'linib-bo'linib keldi (paket yo'qoldi) | **4** — transport (UDP) |
| Fayl yuklanganda yo'qolgan bo'lak qayta yuborildi | **4** (TCP) |
| LMS "seans tugadi, qayta kiring" dedi | **5** — seans |
| Matn g'alati belgilar bo'lib ochildi | **6** — taqdimot |
| Brauzerda qulf belgisi (shifrlangan) | **6** |
| Sayt "404 — sahifa topilmadi" dedi | **7** — amaliy |

---

## E ilova. Bilmagan savolga qanday javob berish

Mavzu siz uchun yangi — bu normal. Talaba chuqur savol bersa, quyidagi iboralardan birini ishlating, keyin `konspekt.md` dagi "Tez-tez beriladigan savollar"ga yoki shu matnga qarang:

- *"Yaxshi savol. Bu 2-ma'ruzaning mavzusi (23-dekabr) — o'shanda batafsil ko'ramiz."* (TCP, marshrutlash, IP tafsiloti bo'lsa.)
- *"Buni juma kuni Packet Tracer'da ko'zimiz bilan ko'ramiz — shunda tushunarliroq bo'ladi."* (Switch, kabel, ping, kadr bo'lsa.)
- *"Aniq javobni LMS forumiga yozaman."* — keyin menga (Claude'ga) savolni yuboring, javob tayyorlab beraman.

Hech qachon taxmin qilib noto'g'ri javob bermang — "keyingi darsda aniq aytaman" degan javob o'qituvchining obro'sini tushirmaydi.
