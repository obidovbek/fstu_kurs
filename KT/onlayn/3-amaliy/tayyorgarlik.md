# KT 3-amaliy — o'qituvchi uchun tayyorgarlik matni

Bu matn sizning o'zingiz uchun, talabalarga berilmaydi. Maqsad — har bir buyruq nima uchun yozilayotganini bilib turish, "nega?" degan savolga bemalol javob berish va Packet Tracer'da kutilmagan narsa chiqsa, sarosimaga tushmaslik.

Darsdan bir kun oldin:
1. Shu matnni o'qing — 40 daqiqa. Buyruqlarni yodlash shart emas: ular slaydlarda, `yoriqnoma.pdf` da va `buyruqlar.txt` da bor. Nima uchun yozilishini tushunsangiz yetadi.
2. `packet-tracer.md` dagi ikki "Kechqurun" bo'limini bajaring — 45 daqiqa. Bu eng muhimi: qo'l bilan bir marta yozgan buyruq ertaga ekranda tanish bo'ladi.
3. PC0 va Laptop0 ning MAC manzilini `yoriqnoma.pdf` ning 1-betiga yozib qo'ying.

Slaydlardagi va shu matndagi buyruqlar Packet Tracer 9.0.1 ning o'z buyruqlar ma'lumotnomasi bo'yicha tekshirilgan (2960 switch va 2911 router). Ekrandagi xabarlar dastur ichidagi matnlar va eski LMS amaliyotlaridagi skrinshotlar bilan solishtirilgan. Dasturni avtomatik yurgizib bo'lmadi, shuning uchun kechqurungi mashq shart: MAC manzillar, vaqt va ba'zi qatorlarning joylashuvi sizda biroz boshqacha bo'lishi mumkin.

---

## 1. Bugungi dars nima haqida

2-amaliyda routerni sichqoncha bilan sozladik: Config oynasi, katakchalar, "Port Status: On". O'sha oynaning pastida "Equivalent IOS Commands" degan joy bor edi — biz bosgan narsalarni router o'z tilida yozib borardi. Bugun o'sha tilda o'zimiz gaplashamiz. Haqiqiy Cisco qurilmasida Config oynasi yo'q: qora ekran va buyruqlar, xolos.

Darsni bitta rasm bilan tushuntirish mumkin: **ofis binosi**. Switch — qavatdagi yo'lak, router — binoning darvozasi, kompyuterlar — xonalar. Bugun biz binoga tartib o'rnatamiz:

| Savol | Javob | Slaydlar |
|---|---|---|
| Qurilma bilan qanday gaplashamiz? | CLI va uning rejimlari | 3–4 |
| Kim kira oladi? | Nom, parollar, banner | 5–11 |
| Sozlama tok o'chganda yo'qolmasin | running → startup | 12–14 |
| Qurilmalarga manzil | Router porti, switch'ning Vlan1 va gateway | 15–18, 21–23 |
| Admin o'z stolidan boshqarsin | Telnet, keyin SSH | 19–20, 24–27 |
| Begona noutbuk ulansa | Port security | 28–31 |

Vaqtingiz juda kam bo'lsa, mana shu beshta narsani biling — darsni o'tasiz:
1. Rejimlar: `>` → `enable` → `#` → `configure terminal` → `(config)#` → `interface …` yoki `line …` → `(config-if)#`, `(config-line)#`. `exit` — bir qadam orqaga, `end` — to'g'ri `#` ga.
2. Uchta qulf: konsol (`line console 0` + `password` + `login`), masofa (`line vty`), `#` uchun `enable secret`. Ochiq parollarni `service password-encryption` yashiradi.
3. Sozlama ikki joyda: ishlab turgani (running) va yoqilganda o'qiladigani (startup). Saqlash — `copy running-config startup-config`.
4. Router porti o'chiq keladi: `ip address` + `no shutdown`. Switch'ga IP — `interface vlan 1` ga, boshqa tarmoq uchun `ip default-gateway`.
5. SSH: nom, `ip domain-name`, kalit 1024, `username`, `login local`, `transport input ssh`. Port security: `switchport mode access`, `port-security`, `maximum 1`, `sticky`, `violation shutdown`.

---

## 2. CLI va rejimlar (sl. 3–4)

**CLI nima.** Cisco qurilmalarining ichida o'z operatsion tizimi bor — IOS. Uning ekrani yo'q. Haqiqiy switch'ga admin kompyuterini maxsus kabel bilan ulaydi: bir uchi switch'ning "Console" deb yozilgan portiga, ikkinchisi kompyuterning USB'siga. Kompyuterda PuTTY kabi oddiy terminal dasturi ochiladi — va o'sha qora ekran chiqadi. Packet Tracer'dagi **CLI** yorlig'i aynan shu ulanishning o'rnini bosadi.

Talaba so'rashi mumkin: "Nega oyna yo'q, sichqoncha qulay-ku?" Uchta javob bor. Birinchisi — buyruq bir xil: 2005 yildagi switch'da ham, bugungisida ham `hostname` — `hostname`. Ikkinchisi — tez: 50 ta switch'ga bir xil sozlamani matn faylidan nusxalab qo'yasiz. Uchinchisi — buyruqlar matn, ularni saqlab, solishtirib, boshqa adminga yuborish mumkin. Sichqoncha bosishlarini esa yuborib bo'lmaydi.

**Rejimlar — telefon.** Slayddagi taqqoslash shunday:
- `Switch>` — **qulflangan telefon.** Soatni, xabar kelganini ko'rasiz, lekin hech narsani o'zgartira olmaysiz. Bu yerda `ping`, oddiy `show` buyruqlari ishlaydi.
- `enable` → `Switch#` — **qulf ochildi.** Hamma narsani ko'rasiz (`show running-config`), saqlaysiz (`copy`), qayta yuklaysiz (`reload`). Lekin sozlamani o'zgartirish hali yo'q.
- `configure terminal` → `Switch(config)#` — **Sozlamalar ilovasi.** Butun qurilmaga tegishli narsalar: nom, parollar, banner.
- `interface g0/0` → `(config-if)#` yoki `line console 0` → `(config-line)#` — **Sozlamalar ichidagi bo'lim**, masalan Wi-Fi. Faqat bitta port yoki bitta kirish yo'li sozlanadi.

Orqaga yurish: `exit` — telefondagi «Orqaga» tugmasi (bir pog'ona), `end` yoki Ctrl+Z — «Bosh ekran» (to'g'ri `#` ga). `disable` — `#` dan `>` ga qaytish, ya'ni telefonni qayta qulflash.

Eng muhim odat — **taklifnomaga qarash**. Talabaning "buyruq ishlamayapti" degan shikoyatlarining ko'pi bitta sababdan: buyruq boshqa rejimda yozilgan. `hostname` ni `Switch#` da yozsa — xato, `(config)#` da yozsa — ishlaydi. Darsda har safar ovoz chiqarib ayting: "Qarang, qavs ichida config — sozlash rejimidamiz."

**Yordam va qisqartmalar (sl. 4):**
- `?` — shu joyda nima yozish mumkin. Enter bosish shart emas, `?` ning o'zi kifoya. Bu IOS'ning eng foydali tugmasi: "bilmasangiz — so'rang".
- `co?` (bo'sh joysiz) — `co` bilan boshlanadigan buyruqlar: `configure`, `connect`, `copy`. `copy ?` (bo'sh joy bilan) — `copy` dan keyin nima yozish mumkin.
- **Tab** — so'zni to'ldiradi: `conf` + Tab → `configure`.
- Qisqartma — so'zning boshqa buyruqlar bilan adashmaydigan boshi: `en` = `enable`, `conf t` = `configure terminal`, `int g0/0` = `interface GigabitEthernet0/0`, `sh ip int br` = `show ip interface brief`. Adminlar shunday yozadi, lekin darsda birinchi marta to'liq yozing, keyin qisqartmani ko'rsating.
- **↑** — oldingi buyruq. Xato yozilgan uzun buyruqni qaytadan yozish shart emas.
- `--More--` — natija bir ekranga sig'madi. **Space** — keyingi sahifa, **Enter** — keyingi qator, **q** — chiqish.

**Uchta xato xabari** — slayddagi jadvalni talabalar daftarga yozib olsin:
- `% Invalid input detected at '^' marker.` — so'z xato yoki bu rejimda bunday buyruq yo'q. `^` belgisi xato boshlangan harfning tagida turadi.
- `% Incomplete command.` — buyruq chala. Masalan, `ip address` dan keyin manzil va maska yozilmagan.
- `% Ambiguous command: "s"` — qisqartma juda qisqa, bir nechta buyruqqa to'g'ri keladi (`show`, `ssh`, `setup`).

**`Translating "shw"...` nima uchun.** `Switch>` da notanish so'z yozsangiz, IOS uni kompyuter nomi deb o'ylaydi va unga ulanmoqchi bo'ladi (eski Telnet odati). Nom bo'yicha manzil topish uchun DNS serverni qidiradi — `255.255.255.255` ga, ya'ni hammaga so'rov yuboradi va javob kutadi. Shu kutish bir necha soniya, haqiqiy qurilmada yarim daqiqagacha cho'ziladi. Oxirida `% Unknown command or computer name, or unable to find computer address` chiqadi. Davosi — `no ip domain-lookup`: "nomlarni DNS'dan izlama". Bu buyruqni yangi qurilmada birinchilardan yozish odat tusiga kirgan.

**`do`.** `(config)#` da turib `show` yozib bo'lmaydi: `show` — `#` rejimining buyrug'i. `do show running-config` — "sozlashdan chiqmasdan `#` dagi buyruqni bajar". So'rovnoma 2 (sl. 14) aynan shu haqida.

---

## 3. Nom, konsol paroli va enable secret (sl. 5–9)

**Nega nom kerak.** Packet Tracer'da uchta CLI oynasi ochiq, ikkitasida `Switch#`. Qaysi biri SW1? Haqiqiy ishda bundan ham yomon: admin Telnet orqali beshta qurilmaga ulangan, xato oynada `reload` yozib yuborsa — boshqa binodagi switch o'chadi. Nom taklifnomada turadi va har buyruqdan oldin "qayerdaman" deb eslatadi. Bundan tashqari, nom SSH kalitining nomiga kiradi (9-bo'lim).

**Display Name va hostname.** Packet Tracer'da qurilma rasmining ostidagi yozuv (Config → Display Name) — faqat Packet Tracer uchun, rasm yorlig'i. `hostname` — qurilmaning o'z nomi, uning sozlamasida turadi. Slaydlarda bu farq ataylab ko'rsatilgan: rasmda R1, CLI'da hali `Router#`. Uy vazifasida ikkalasiga ham familiya yoziladi.

Nom qoidasi: bo'sh joy bo'lmaydi (Packet Tracer `% Spaces are not allowed in hostname` deydi), harf bilan boshlanadi, harf, raqam va chiziqcha ishlatiladi: `Karimov-SW1`. Apostrof ham yozmang — To'xtayev emas, `Toxtayev`.

**Uchta eshik, uchta qulf.** Qurilmaga kirishning uchta yo'li bor va har biriga alohida qulf qo'yiladi:
1. **Konsol** (`line console 0`) — qurilmaning o'zidagi port. Unga kabel ulash uchun server xonasiga kirish kerak. Qulfi — konsol paroli.
2. **Masofaviy yo'llar** (`line vty`) — tarmoq orqali, Telnet yoki SSH bilan kirish. Qulfi — vty paroli yoki foydalanuvchi va parol (7–9-bo'limlar).
3. **`#` rejimi** — ichkariga kirgandan keyin o'zgartirish huquqi. Qulfi — `enable secret`.

Hayotiy misol: bino. Konsol — server xonasining eshigi, vty — bino darvozasi (masofadan keladiganlar uchun), `enable secret` — kabinetdagi seyf. Darvozadan kirgan mehmon koridorda yura oladi, lekin seyfni ocholmaydi.

Universitetda shunday holat oddiy: har qavatda switch shkafi bor, ba'zisi qulflanmaydi ham. Shkafni ochgan talaba noutbukini konsol kabeli bilan ulasa va switch'da parol bo'lmasa, ikki buyruqda (`enable`, `configure terminal`) sozlash rejimida bo'ladi. Sl. 7 dagi holat aynan shu.

**`password` va `login`.** Konsol ichida ikkita buyruq yoziladi:
- `password cisco` — parolni yozib qo'yadi;
- `login` — kirishda parolni so'ra, deydi.

Ikkalasi alohida. `login` siz parol yozilgan bo'ladi, lekin so'ralmaydi — eshikka qulf o'rnatildi-yu, kalit burab qo'yilmadi. So'rovnoma 1 (sl. 9) shu haqida, javob B. Teskarisi ham bor: `login` bor, parol yo'q — konsolda kirib bo'lmaydi, Telnet'da `Password required, but none set` chiqadi (8-bo'lim).

Uchinchi variant — `login local`: parolni qurilmaning foydalanuvchilar ro'yxatidan tekshir (`username … secret …`). SSH'da shu ishlatiladi.

**`enable secret` va `enable password`.** Ikkalasi `#` ga kirish paroli, farqi saqlanishida:
- `enable password class` — sozlamada ochiq turadi: `enable password class`.
- `enable secret class` — xesh ko'rinishida: `enable secret 5 $1$mERr$9cTjUIEqNGurQiFU.ZeCi1`. `5` — turi (MD5), `$1$` — MD5 belgisi, `mERr` — "tuz" (salt), qolgani — xeshning o'zi. Xeshdan parolni qaytarib olib bo'lmaydi: qurilma kiritilgan parolni ham xeshlab, natijalarni solishtiradi.

Ikkalasi ham yozilgan bo'lsa, `enable secret` ishlaydi, `enable password` e'tiborga olinmaydi. Bugun faqat `secret` ishlatiladi; `enable password` ni talaba eski qo'llanmalarda ko'radi, shuning uchun farqini bilsin.

Packet Tracer'ning bitta xususiyati: tuz doim bir xil — `mERr`. Shuning uchun `class` paroli hamma qurilmada va hamma talabada aynan bir xil xesh beradi. Haqiqiy IOS'da tuz tasodifiy, bir xil parol har qurilmada boshqacha ko'rinadi. Uy vazifasini tekshirganda bir xil xeshni ko'chirma deb o'ylamang (11-bo'lim).

**Ekranda.** Parol qo'yib, `end` → `exit` qilinsa: `SW1 con0 is now available`, `Press RETURN to get started.` Enter → `User Access Verification` → `Password:`. Parol yozilayotganda ekranda hech narsa chiqmaydi — yulduzcha ham. Talabalar "yozilmayapti" deb o'ylaydi, oldindan ayting. Uch marta xato yozilsa `% Bad passwords` (enable'da — `% Bad secrets`) chiqadi va yana boshidan.

**"Parolni unutsam-chi?"** Packet Tracer'da eng tez yo'li — qurilmani o'chirib (Delete), yangisini qo'yish va kabellarni qayta ulash. Haqiqiy qurilmada "password recovery" degan tartib bor: qurilma yuklanayotganda maxsus tugma bosilib, sozlamani o'qimasdan yuklanadi. Bu kursdan tashqari — "bunday yo'l bor, lekin u uchun qurilmaning yonida bo'lish kerak" deyish yetadi. Shuning uchun ham konsol xonasi qulflanadi.

---

## 4. Parollarni yashirish va banner (sl. 10–11)

**Muammo.** `show running-config` da `enable secret` tushunarsiz belgilar, konsol paroli esa ochiq: `password cisco`. Kim ko'radi? Ekranni ulashib dars o'tayotgan o'qituvchining talabalari (sl. 10 ataylab shunday — BBB'da hozir hamma ko'rib turibdi). Sozlamani chop etib stolda qoldirgan admin. Sozlamani Telegram'da hamkasbiga yuborgan yoki forumga "yordam bering" deb joylagan admin.

**`service password-encryption`.** Bitta buyruq sozlamadagi hamma ochiq parollarni (konsol, vty, `username … password`) 7-tur shifrga o'tkazadi: `password 7 0822455D0A16`. Keyin yoziladigan parollar ham avtomatik shifrlanadi.

Lekin 7-tur — **kuchsiz shifr**. U xesh emas, qaytariladigan shifr, kaliti esa hammaga ma'lum. Internetda "cisco type 7 decoder" deb qidirsangiz, `0822455D0A16` ni bir soniyada `cisco` ga aylantiradigan saytlar chiqadi. Demak, u faqat **yelkadan qarovchidan** himoya qiladi: ekranga qaragan odam parolni ko'rib eslab qololmaydi. Talabalarga shunday ayting: "7-tur — derazadagi parda. Ko'chadan qaraganga ko'rinmaydi, lekin uyga kirgan odam pardani surib qo'yadi."

Shundan xulosa: `#` paroli uchun doim `enable secret` (5-tur). Yangi IOS versiyalarida yana ham kuchliroq 8 va 9-turlar bor — talaba so'rasa, "ha, bor, Packet Tracer'da yo'q" deyish kifoya.

Qiziq fakt: `no service password-encryption` yozilsa, allaqachon shifrlangan parollar ochiq holga qaytmaydi — ular 7-tur bo'lib qoladi. Faqat yangi yoziladiganlar ochiq bo'ladi.

**Banner.** `banner motd #Faqat ruxsat etilganlar uchun!#` — kirishdan oldin chiqadigan ogohlantirish. MOTD — "message of the day", kun xabari. `#` — matnning boshi va oxiri; matnning o'zida `#` bo'lmasa, istalgan belgi ishlatsa bo'ladi.

Nega kerak? Ko'p mamlakatlarda ruxsatsiz kirgan odamni javobgarlikka tortishda "ogohlantirilgan edi" degan dalil muhim. Shuning uchun banner'ga "Xush kelibsiz!" yozilmaydi — bu begonani taklif qilgandek. Haqiqiy tashkilotlarda banner odatda "Faqat ruxsat etilgan xodimlar uchun. Barcha harakatlar yozib boriladi" mazmunida bo'ladi.

Ko'p qatorli banner ham bo'ladi: `banner motd #` deb Enter bosiladi, keyin qatorlar yoziladi, oxirida alohida qatorda `#`.

---

## 5. running-config va startup-config (sl. 12–14)

**Ikki joy.** Qurilmada sozlama ikki nusxada:
- **running-config** — hozir ishlab turgani, operativ xotirada (RAM). Har bir buyruq darhol shu yerga yoziladi va darhol ishlaydi.
- **startup-config** — qurilma yoqilganda o'qiladigani, NVRAM'da (tok o'chsa ham saqlanadigan xotira).

Eng yaxshi taqqoslash — **Word**. Hujjatga matn yozdingiz, u ekranda bor (running). Ctrl+S bosmasdan kompyuter o'chib qolsa — matn yo'q. Saqlangan fayl — startup. Yana bir misol: doskaga yozilgan reja va daftarga ko'chirilgani. Farrosh doskani o'chiradi, daftar qoladi.

**Saqlash.** `copy running-config startup-config` — "ishlab turganini boshlang'ichga nusxala". `copy` dan keyin avval QAYERDAN, keyin QAYERGA. Savol chiqadi: `Destination filename [startup-config]?` — Enter (qavs ichidagisi taklif qilingan javob). Keyin `Building configuration...` va `[OK]`.

Qisqa yo'li — `write memory` yoki `wr`: savolsiz saqlaydi. Bu eski buyruq, lekin hamma ishlatadi.

**Tekshirish:** `show startup-config` — saqlangani. Saqlanmagan bo'lsa, bo'sh bo'ladi yoki eski holat chiqadi.

**reload.** `reload` — qurilmani qayta yuklash. Saqlanmagan o'zgarish bo'lsa, so'raydi: `System configuration has been modified. Save? [yes/no]:`. `yes` desa — saqlab keyin yuklanadi. Darsda `reload` qilmang: switch bir daqiqacha yuklanadi, vaqt ketadi. Sl. 12 dagi holatni so'z bilan aytib bering.

**Packet Tracer faylini saqlash boshqa narsa.** File → Save — Packet Tracer faylini saqlash. `copy run start` — qurilmaning ichida saqlash. Qurilma o'chib-yonsa (`reload` yoki Physical yorlig'idagi quvvat tugmasi), faqat startup-config qoladi. Topshiriqda ikkalasi ham talab qilingan: tekshirganda `show startup-config` da sozlamalar bo'lishi kerak.

**Zavod holatiga qaytarish** (talaba so'rasa): `erase startup-config` + `reload`. Hammasi o'chadi — ehtiyot bo'lish kerak.

---

## 6. Router interfeyslari (sl. 15–16)

**Port nomlari.** `GigabitEthernet0/0` — turi (1 Gbit/s Ethernet) va raqami (0-modul, 0-port). 2911 routerda uchta shunday port bor: G0/0, G0/1, G0/2. 2960 switch'da 24 ta `FastEthernet0/1…0/24` (100 Mbit/s, kompyuterlar uchun) va ikkita `GigabitEthernet0/1, 0/2` (tezroq, routerga yoki boshqa switch'ga). Qisqartma: `g0/0`, `fa0/1`. Packet Tracer'da port nomlarini rasmda ko'rish uchun: Options → Preferences → **Always Show Port Labels in Logical Workspace**.

**Nega router porti o'chiq keladi, switch porti yoqiq?** Switch — "ulang va ishlating" qurilmasi: kompyuter ulandi, ishladi. Router esa tarmoqlarni ulaydi; noto'g'ri ulangan router porti butun tarmoqni buzishi mumkin. Shuning uchun router portini admin ongli ravishda yoqadi. 2-amaliydagi qizil uchlar shundan edi.

**`no` — bekor qilish.** IOS'da har qanday buyruqning oldiga `no` qo'yilsa, u bekor bo'ladi: `no ip domain-lookup`, `no service password-encryption`. `shutdown` — portni o'chirish; `no shutdown` — "o'chirishni bekor qil", ya'ni yoq. Talabalar shu mantiqni tushunsa, ko'p buyruq o'z-o'zidan tushunarli bo'ladi.

**`initial configuration dialog`.** Yangi router CLI'si ochilganda so'raydi: `Would you like to enter the initial configuration dialog? [yes/no]:`. Bu savol-javob bilan sozlash ustasi (setup). `no` deymiz — o'zimiz buyruq bilan sozlaymiz.

**`show ip interface brief`** — portlar holatining qisqa jadvali. Slaydda ikki ustun (OK? va Method) joy uchun olib tashlangan, ekranda ular bor. O'qish:

| Status | Protocol | Ma'nosi |
|---|---|---|
| up | up | Hammasi joyida |
| administratively down | down | `shutdown` holatida — `no shutdown` kerak |
| down | down | Port yoqiq, lekin kabel yo'q yoki narigi tomoni o'chiq |
| up | down | Kabel bor, lekin aloqa sozlanmagan (bugun uchramaydi) |

**Uchlar rangi.** Qizil — aloqa yo'q. To'q sariq — switch porti tayyorlanyapti: u yangi ulanishni taxminan 30 soniya tekshiradi (halqa bo'lmasin deb). Yashil — ishlayapti. Kutmaslik uchun Packet Tracer'ning pastidagi **Fast Forward Time** (Alt+D).

Ekranda `%LINK-5-CHANGED: Interface GigabitEthernet0/0, changed state to up` kabi xabarlar chiqadi. Ular yozayotgan buyruqni bo'lib yuborishi mumkin — chalg'imang, yozishda davom eting, Enter bosilgan qator to'liq yoziladi. Bu xabarlarni yozuvni buzmaydigan qilish mumkin: `line console 0` ichida `logging synchronous`. Vaqt bo'lsa ko'rsating.

---

## 7. Switch'ga IP: Vlan1 va default gateway (sl. 17–18, 21–23)

**Switch'ga IP nega kerak?** Switch IP'siz ham ishlaydi: kompyuterlarning kadrlarini MAC manzil bo'yicha uzatadi. PC0 dan PC1 ga ping bor — switch'da hali hech qanday IP yo'q. IP switch'ning **o'zini boshqarish** uchun kerak: Telnet, SSH, ping.

**Qayerga beriladi?** Switch'ning 24 ta porti — yo'laklar. Ularga IP berilmaydi. IP switch'ning ichidagi virtual interfeysga beriladi — **Vlan1** (SVI, switch virtual interface). Taqqoslash: ofis yo'laklarining telefon raqami yo'q, lekin qabulxonaning raqami bor. Qabulxona yo'laklarning birida emas — u butun ofisniki. Vlan1 ham shunday: switch'ning qaysi portidan kelsangiz ham, unga yetasiz.

Buyruqlar router portidagidek: `interface vlan 1`, `ip address 192.168.10.2 255.255.255.192`, `no shutdown`. Ekranda `%LINK-5-CHANGED: Interface Vlan1, changed state to up`.

"VLAN" so'zi ertangi darsning mavzusi (4-amaliy). Bugun "Vlan1 — switch'ning o'z eshigi" deyish yetadi. Haqiqiy tarmoqda boshqaruv uchun alohida VLAN ishlatiladi, bu ertaga gapiriladi.

**`ip default-gateway`.** PC0 dan switch'ga ping bor, PC2 dan yo'q. Sabab: PC2 boshqa tarmoqda. Switch PC2 ning so'roviga javob yozadi, lekin uni qaysi eshikdan chiqarishni bilmaydi — u router emas. `ip default-gateway 192.168.10.1` — "o'z tarmog'imda bo'lmagan manzillarga javobni routerga ber". Bu kompyuterdagi Default Gateway ning aynan o'zi, faqat switch'da.

Misol: mehmonxona qabulxonasi xonalarga to'g'ridan-to'g'ri qo'ng'iroq qiladi, shahar raqamiga esa avval "9" ni teradi. Default gateway — o'sha "9".

Muhim farq: bu buyruq faqat switch'ning **o'z** javoblari uchun. Kompyuterlarning paketlari bunga bog'liq emas — switch ularni baribir uzatadi. Talaba "gateway yo'q edi, lekin PC0 dan PC2 ga ping bor edi-ku" desa — shu javob.

**TTL.** Javobdagi `TTL` — paketning "umri", har router 1 ayiradi. Cisco qurilmalari javobni TTL=255 bilan yuboradi. PC0 o'z tarmog'idagi switch'dan 255 oladi, PC2 esa 254 — javob bitta routerdan o'tdi. 2-amaliyda kompyuterdan kompyuterga 127 edi: Windows 128 bilan yuboradi. Talaba so'rasa: "TTL — qurilma turini ham taxminan aytadi: 255 — tarmoq qurilmasi, 128 — Windows, 64 — Linux yoki telefon."

So'rovnoma 3 (sl. 23), javob D. Boshqa variantlar nega noto'g'ri: Vlan1 o'chiq bo'lsa (A), o'z tarmog'idan ham ping bo'lmasdi; vty paroli (B) va enable secret (C) — kirish qulflari, ping'ga aloqasi yo'q.

---

## 8. Telnet (sl. 19–20)

**Telnet** — eng eski masofaviy kirish usuli: 1969 yilda paydo bo'lgan, 1983 yilda standart bo'lgan (RFC 854). TCP 23-port. Hamma narsa — buyruqlar ham, parol ham — tarmoqda ochiq matn bo'lib ketadi.

**vty.** Masofadan kirish uchun qurilmada virtual liniyalar bor — vty (virtual teletype). 2960 switch'da 16 ta: `line vty 0 15`. Har biri — bitta bir vaqtdagi ulanish. Ofisdagi ichki telefon liniyalari kabi: 16 ta liniya — bir vaqtda 16 kishi gaplasha oladi. Routerda odatda `line vty 0 4` sozlanadi (ko'p routerlarda standart holatda 5 ta liniya).

**`Password required, but none set`.** Switch'da vty liniyalarida `login` allaqachon yozilgan, lekin parol yo'q. Demak "parol so'ra" deyilgan, so'raydigan narsa esa yo'q — switch hech kimni kiritmaydi va ulanishni yopadi: `[Connection to 192.168.10.2 closed by foreign host]`. Bu xavfsiz tanlov: parol qo'yilmaguncha masofadan kirib bo'lmaydi.

**`% No password set.`** Telnet bilan kirib `enable` yozilganda, `enable secret` bo'lmasa, shunday chiqadi. IOS qoidasi: masofadan kelgan odam `#` ga faqat parol bilan o'tadi. Konsolda esa parolsiz ham o'tadi (konsolga kelgan odam baribir qurilma yonida turibdi). Shuning uchun 2-qadamdagi `enable secret` Telnet uchun ham kerak.

**Hayotiy misol — Mirai.** 2016 yilda Mirai degan zararli dastur internetdagi kameralar, videoregistratorlar va uy routerlarini Telnet orqali egalladi: zavod parollari (`admin/admin`, `root/12345` kabi) ro'yxati bilan kirib chiqdi. Yuz minglab qurilmadan iborat bu "armiya" o'sha yilning oktabrida Dyn DNS xizmatiga hujum qildi va AQSh hamda Yevropaning ko'p joyida Twitter, Netflix, GitHub kabi saytlar bir necha soat ochilmay qoldi. Ikki xulosa: Telnet ochiq qoldirilmasin, zavod paroli albatta o'zgartirilsin.

---

## 9. SSH (sl. 24–27)

**Telnet va SSH — ochiq xat va yopiq konvert.** Telnet'da parol tarmoqdan `cisco` bo'lib o'tadi. Yo'ldagi har kim (bir Wi-Fi'dagi qo'shni, tarmoq kabeliga ulangan kompyuter) maxsus dastur bilan uni o'qiydi. SSH'da hamma narsa shifrlangan: yo'lda faqat tushunarsiz baytlar. Kafe Wi-Fi'ida Telnet bilan routerga kirgan admin — parolini yon stoldagi odamga aytib bergan admin.

**Tarix.** SSH'ni 1995 yilda finlyandiyalik Tatu Yloenen yaratgan: uning universiteti tarmog'ida parollarni o'g'irlaydigan "tinglash" hujumi bo'lgan edi. U 22-portni tanlagan — Telnet (23) va FTP (21) orasidagi bo'sh raqamni. Bugungi SSH 2-versiya 2006 yilda standart bo'lgan.

**Nega shuncha buyruq.** SSH'ga to'rt narsa kerak:

| Buyruq | Nima uchun |
|---|---|
| `hostname R1` | Kalitning nomi qurilma nomidan olinadi. Standart `Router` nomi bilan kalit yaratilmaydi: `% Please define a hostname other than Router.` |
| `ip domain-name fstu.uz` | Kalit nomining ikkinchi yarmi: `R1.fstu.uz`. Usiz: `% Please define a domain-name first.` |
| `crypto key generate rsa general-keys modulus 1024` | Shifrlash kalitlari jufti — qurilmaning "pasporti" va konvert qulfi. Yaratilishi bilan SSH yoqiladi: `%SSH-5-ENABLED: SSH 1.99 has been enabled` |
| `username admin secret cisco123` | Kim kira oladi — ro'yxat. SSH'da faqat parol emas, foydalanuvchi nomi ham so'raladi |
| `line vty 0 4` → `login local` | Kirishda shu ro'yxatdan tekshir |
| `line vty 0 4` → `transport input ssh` | Bu liniyalarga faqat SSH — Telnet yopiladi |
| `ip ssh version 2` | Eski, zaif 1-versiyani o'chirish |
| `enable secret class` | Masofadan `#` ga o'tish uchun (8-bo'lim) |

**Kalit hajmi.** `modulus 1024` — kalit uzunligi bitlarda. Oddiy `crypto key generate rsa` yozilsa, so'raydi: `How many bits in the modulus [512]:`. Qavs ichidagi 512 — taklif. Enter bosib yuborilsa 512 bitli kalit bo'ladi, SSH 2-versiya esa kamida 768 talab qiladi — `ip ssh version 2` xato beradi: `%Please create RSA keys (of atleast 768 bits size) to enable SSH v2.` Shuning uchun slaydda bitta qatorda `general-keys modulus 1024` yozilgan: savol bermaydi, nusxalab qo'yishga qulay. Bugun haqiqiy qurilmalarda kamida 2048 tavsiya qilinadi; Packet Tracer'da 1024 tezroq yaratiladi.

Kalitni qayta yaratmoqchi bo'lsa: `% You already have RSA keys defined named R1.fstu.uz` va `% Do you really want to replace them? [yes/no]:` — `yes`.

**`SSH 1.99`.** Xabardagi 1.99 — "1 va 2-versiya ikkalasi ham yoqiq" degani. `ip ssh version 2` dan keyin `show ip ssh` → `SSH Enabled - version 2.0`.

**Ulanish.** Packet Tracer'dagi kompyuterda: `ssh -l admin 192.168.10.1`. `-l` — kichik L harfi, "login", ya'ni foydalanuvchi nomi. Talabalar ko'pincha 1 (bir) yoki I yozadi — slaydda shuning uchun alohida yozilgan. Haqiqiy Windows'da (10 va 11) xuddi shunday `ssh admin@192.168.10.1` yoziladi yoki PuTTY ishlatiladi. Haqiqiy SSH birinchi ulanishda qurilma kalitining "barmoq izini" ko'rsatib, "ishonasizmi?" deb so'raydi — bu soxta qurilmadan himoya.

**Xatolar:**
- `% Connection refused by remote host` — qurilmada SSH yoqilmagan (kalit yo'q) yoki vty'da SSH'ga ruxsat yo'q.
- `% Login invalid` — foydalanuvchi nomi yoki paroli xato. Katta-kichik harf farq qiladi.
- `% Connection timed out; remote host not responding` — qurilmaga umuman yetib bormayapti: avval `ping`.

**Nega Telnet'ni darsda ko'rsatdik?** Ikki sabab: u dasturda bor (A15) va SSH'ning nega kerakligini Telnet bilan solishtirib tushuntirish oson. Darsda Telnet faqat switch'da, router esa darrov SSH bilan himoyalandi. Uy vazifasida uchala qurilmada faqat SSH.

---

## 10. Port security (sl. 28–31)

**Muammo.** Switch kim ulansa, uni qabul qiladi: kadr keldi — MAC manzilini eslab qoladi va uzatadi. Ofisdagi devor rozetkasiga begona noutbuk ulansa, u darhol tarmoqda. Hayotiy holatlar:
- Yotoqxonada talaba devordagi rozetkaga o'z Wi-Fi routerini ulaydi — endi butun qavat uning routeri orqali "tarqaladi", ba'zan butun tarmoq ishdan chiqadi (router o'z DHCP'si bilan boshqalarga noto'g'ri manzil bera boshlaydi).
- Majlislar zalidagi rozetkaga mehmon o'z noutbukini ulaydi — va buxgalteriya serveri bilan bir tarmoqda.
- Hujumchi switch'ni minglab soxta MAC manzil bilan to'ldiradi; switch ularni sig'dirolmay, kadrlarni hamma portga yubora boshlaydi — endi hujumchi boshqalarning trafigini ko'radi (MAC flooding).

Port security har portga "nechta va qaysi qurilma ulanishi mumkin"ligini belgilaydi.

**Buyruqlar va ularning ma'nosi:**
- `switchport mode access` — port oddiy, bitta tarmoqli port bo'lsin. 2960 portlari standart holatda "dynamic" — narigi tomoniga qarab o'zini sozlaydi. Bunday portda port security yoqilmaydi: `Command rejected: FastEthernet0/1 is a dynamic port.` Shuning uchun birinchi buyruq shu.
- `switchport port-security` — himoyani yoqish.
- `switchport port-security maximum 1` — portda bitta MAC manzil. 1 dan 132 gacha bo'ladi; masalan, kompyuter IP-telefon orqali ulangan bo'lsa — 2.
- `switchport port-security mac-address sticky` — birinchi kelgan MAC manzilni eslab qolish va sozlamaga yozib qo'yish.
- `switchport port-security violation shutdown` — qoida buzilsa, portni o'chirish.

`maximum 1` va `violation shutdown` aslida standart qiymatlar, ularsiz ham shunday bo'lardi. Lekin aniq yozilgani yaxshi: sozlamani o'qigan odam nima bo'lishini darrov ko'radi.

**MAC manzilni qanday o'rganadi.** Uch yo'l:
- **static** — admin qo'lda yozadi: `switchport port-security mac-address 0060.2F84.4AB6`. Ishonchli, lekin 200 ta kompyuter uchun charchatadi.
- **dynamic** — switch o'zi o'rganadi, lekin faqat xotirada; qayta yuklansa unutadi.
- **sticky** — switch o'zi o'rganadi va running-config'ga yozadi: `switchport port-security mac-address sticky 0060.2F84.4AB6`. `copy run start` qilinsa — qayta yuklangandan keyin ham eslaydi. Ikkala usulning yaxshi tomoni birga — shuning uchun darsda shu.

Muhim: switch MAC manzilni kadr kelganda o'rganadi. Port security yoqilgandan keyin PC0 dan **ping qilish kerak** — shunda PC0 ning manzili yozib qo'yiladi. Ping qilinmasa, birinchi bo'lib noutbuk "gapiradi" va switch noutbukni eslab qoladi. Namoyishda shu tartibni buzmang: avval PC0, keyin noutbuk.

**Buzilganda nima bo'ladi** (sl. 30 dagi jadval):

| Rejim | Begona kadr | Port | Log, hisoblagich |
|---|---|---|---|
| protect | jim tashlanadi | ishlayveradi | yo'q |
| restrict | tashlanadi | ishlayveradi | bor |
| shutdown (standart) | — | o'chadi (err-disabled) | bor |

`shutdown` eng qattiq: port butunlay o'chadi — begona noutbuk ham, keyin qaytib ulangan PC0 ham ishlamaydi. So'rovnoma 4 (sl. 31) shu haqida, javob C. D varianti — `protect` rejimining tavsifi.

Taqqoslash: bankomat kartasi. PIN uch marta xato kiritilsa, karta bloklanadi — va endi to'g'ri PIN ham yordam bermaydi, faqat bank ochadi. Port ham shunday: admin qayta yoqmaguncha o'chiq.

**Ekranda** (Packet Tracer'da xabar matni biroz boshqacha bo'lishi mumkin):
- `%PM-4-ERR_DISABLE: psecure-violation error detected on Fa0/1, putting Fa0/1 in err-disable state`
- `%PORT_SECURITY-2-PSECURE_VIOLATION: Security violation occurred, caused by MAC address … on port FastEthernet0/1.`
- `show port-security interface fa0/1` → `Port Status : Secure-shutdown`, `Security Violation Count : 1`, `Last Source Address:Vlan` — noutbukning MAC manzili.

**Qayta yoqish.** Tartibi muhim:
1. Avval begona qurilmani uzish va PC0 ni qayta ulash.
2. Keyin `interface fa0/1` → `shutdown` → `no shutdown`.

Noutbuk ulangan holda yoqilsa, port darrov yana o'chadi. Haqiqiy switch'larda avtomatik tiklash ham bor (`errdisable recovery`), Packet Tracer'ning 2960 sida bu buyruq yo'q — qo'lda.

**Cheklovi — talaba albatta so'raydi:** "Noutbukning MAC manzilini PC0 nikiga o'zgartirsa-chi?" To'g'ri savol: MAC manzilni dastur bilan o'zgartirish mumkin, port security buni ushlay olmaydi. Shuning uchun katta tarmoqlarda yana bir qatlam bor — 802.1X: rozetkaga ulangan qurilma login va parol (yoki sertifikat) bilan o'zini tanitmaguncha tarmoqqa kirmaydi. Universitetlardagi eduroam Wi-Fi'si shu usulda ishlaydi. Bu kursdan tashqari; "port security — eshikdagi qulf, 802.1X — qo'riqchi bilan propusk" deyish kifoya.

---

## 11. Uy vazifasini tekshirish

**Faylni qanday tez tekshirasiz** (bir ishga 3–4 daqiqa):
1. `.pkt` ni oching. Rasmda nomlar: `Familiya-R1`, `-SW1`, `-SW2`.
2. R1 → CLI → Enter → `Password:` `cisco` → `enable` → `class` → `show running-config`. Qidiring: `hostname`, `enable secret 5`, `password 7` (shifrlash yoqilgan), `banner motd` (ism bilan), `ip domain-name`, `username`, `line vty` ostida `login local` va `transport input ssh`, `ip ssh version 2`.
3. `show ip interface brief` — G0/0, G0/1 `up up`, manzillar `192.168.N.1` va `.65`.
4. SW1 → xuddi shunday kiring → `show port-security` (Fa0/1 va Fa0/2 ro'yxatda), `show running-config` dagi `sticky` qatorlari va `ip default-gateway`.
5. PC2 → Command Prompt → `ssh -l familiya 192.168.N.2` — kirsa, SSH ham, gateway ham ishlayapti.
6. Istalgan qurilmada `show startup-config` — bo'sh bo'lmasin (5 ball).

Parollar o'zgartirilgan bo'lsa va kira olmasangiz, talabadan so'rang — topshiriqda "o'zgartirmang" deb yozilgan.

**Ko'chirmani bilish.** Packet Tracer har yangi qurilmaga o'z MAC manzilini beradi. Kimdir boshqaning `.pkt` faylini olib nomlarni o'zgartirsa, MAC manzillar o'zgarmaydi. Eng oson solishtirish — SW1 dagi `switchport port-security mac-address sticky …` qatori: ikki ishda bir xil bo'lsa, bu bitta fayl. `enable secret 5 $1$mERr$9cTjUIEqNGurQiFU.ZeCi1` esa hammada bir xil bo'ladi (3-bo'lim) — bu ko'chirma belgisi emas.

**AI va "chizilgan" ish belgilari:**
- Skrinshot o'rniga matn: CLI natijasi Word'ga terilgan, taklifnomada familiya yo'q yoki `Familiya-R1` so'zma-so'z qolgan (shablon almashtirilmagan).
- "Soxta" MAC manzillar: `AAAA.BBBB.CCCC`, `0011.2233.4455` — Packet Tracer bunday bermaydi.
- Mantiqsiz natija: `Secure-up` va `Security Violation Count : 1` bitta skrinshotda; 512 bitli kalit bilan `SSH Enabled - version 2.0`.
- `.pkt` umuman yo'q, faqat hisobot — topshiriq bo'yicha baholanmaydi.

Xato bilan topshirilgan ishga darrov 0 qo'ymang: baholash jadvali qismlarga bo'lingan. Masalan, SSH ishlamasa, lekin bazaviy sozlash va port security bor — 60 ballga yaqin. Izohga nima yetishmasligini yozing (konspektdagi xatolar jadvalidan).

---

## Ilova A · Lug'at

| O'zbekcha | Inglizcha | Ruscha |
|---|---|---|
| buyruqlar qatori interfeysi | command line interface (CLI) | интерфейс командной строки |
| foydalanuvchi rejimi | user EXEC mode | пользовательский режим |
| imtiyozli rejim | privileged EXEC mode | привилегированный режим |
| global sozlash rejimi | global configuration mode | режим глобальной конфигурации |
| interfeysni sozlash rejimi | interface configuration mode | режим конфигурации интерфейса |
| taklifnoma | prompt | приглашение (командной строки) |
| qurilma nomi | hostname | имя устройства (хоста) |
| konsol porti | console port | консольный порт |
| virtual terminal liniyasi | virtual terminal line (vty) | виртуальная терминальная линия |
| ishlab turgan sozlama | running configuration | текущая конфигурация |
| boshlang'ich sozlama | startup configuration | загрузочная конфигурация |
| tok o'chganda saqlanadigan xotira | NVRAM | энергонезависимая память |
| parollarni shifrlash | password encryption | шифрование паролей |
| xesh | hash | хеш |
| ogohlantirish xabari | banner (message of the day) | баннер (сообщение дня) |
| switch'ning virtual interfeysi | switch virtual interface (SVI) | виртуальный интерфейс коммутатора |
| asosiy shlyuz | default gateway | шлюз по умолчанию |
| masofaviy kirish | remote access | удалённый доступ |
| shifrlash kalitlari jufti | RSA key pair | пара ключей RSA |
| lokal foydalanuvchilar bazasi | local user database | локальная база пользователей |
| port xavfsizligi | port security | безопасность портов |
| qoidabuzarlik | violation | нарушение |
| xato tufayli o'chirilgan holat | err-disabled state | состояние err-disabled |
| eslab qolinadigan MAC manzil | sticky MAC address | закреплённый (sticky) MAC-адрес |

## Ilova B · Yakuniy test uchun 15 fakt

1. Cisco IOS'ning asosiy rejimlari: foydalanuvchi (`>`), imtiyozli (`#`), global sozlash (`(config)#`).
2. `enable` — foydalanuvchi rejimidan imtiyozli rejimga o'tish; `configure terminal` — global sozlash rejimiga.
3. running-config operativ xotirada, startup-config NVRAM'da saqlanadi; saqlash buyrug'i — `copy running-config startup-config`.
4. `enable secret` parolni MD5 xesh (5-tur) ko'rinishida saqlaydi; `enable password` — ochiq matnda.
5. `service password-encryption` ochiq parollarni 7-turga o'tkazadi; 7-tur qaytariladigan, kuchsiz shifr.
6. `line console 0` — konsol porti; `line vty` — masofaviy (Telnet, SSH) ulanishlar.
7. `login` buyrug'isiz liniyada parol so'ralmaydi; `login local` — lokal foydalanuvchilar bazasidan tekshiradi.
8. Router interfeyslari standart holatda o'chiq (administratively down); `no shutdown` bilan yoqiladi.
9. Switch'ning boshqaruv IP manzili SVI'ga (`interface vlan 1`) beriladi; boshqa tarmoqlar bilan aloqa uchun `ip default-gateway` kerak.
10. Telnet TCP 23-portda ishlaydi va ma'lumotni, jumladan parolni, ochiq matnda uzatadi.
11. SSH TCP 22-portda ishlaydi va ma'lumotni shifrlaydi; SSH 2-versiya uchun RSA kalit kamida 768 bit.
12. SSH'ni sozlash uchun standartdan farqli hostname, `ip domain-name`, RSA kalit va foydalanuvchi kerak.
13. `transport input ssh` vty liniyalarida faqat SSH ulanishlariga ruxsat beradi.
14. Port security faqat access portida yoqiladi; sticky usuli o'rganilgan MAC manzilni running-config'ga yozadi.
15. Port security buzilish rejimlari: protect, restrict, shutdown (standart); shutdown'da port err-disabled holatiga o'tadi.

## Ilova C · Vaqt ortsa

Hammasi Packet Tracer ma'lumotnomasida bor (R1 — 2911, SW1 — 2960).

**Kim ulangan:** SW1 ga PC0 dan Telnet bilan kirib, konsolda `show users` — ro'yxatda konsol va vty ulanishi. "Admin hozir qurilmada kim borligini shunday ko'radi."

**Xabarlar yozuvni bo'lmasin:** `line console 0` → `logging synchronous`. Keyin portni o'chirib-yoqing — xabar chiqqandan keyin yozilayotgan qator qaytadan chiqadi.

**Avtomatik chiqish:** `line console 0` → `exec-timeout 1 0` — 1 daqiqa hech narsa yozilmasa, qurilma o'zi chiqaradi. "Kompyuterni qulflamay ketgan admin uchun." Ko'rsatib bo'lgach `exec-timeout 10 0` qiling, aks holda dars davomida chiqarib yuboraveradi.

**Parol uzunligi (R1):** `security passwords min-length 8`, keyin `enable secret abc` → `% Password too short - must be at least …`. "Endi qisqa parol qabul qilinmaydi."

**Parol terib ko'ruvchilarga qarshi (R1):** `login block-for 60 attempts 3 within 30` — 30 soniyada 3 marta xato kirish bo'lsa, 60 soniya hech kimni kiritmaydi. PC0 dan SSH bilan uch marta xato parol bering — R1 da `%SEC_LOGIN-1-QUIET_MODE_ON: …`. "Mirai'ga o'xshagan parol teruvchi dasturlar shunday to'xtatiladi."

**protect va restrict farqi:** SW1 Fa0/2 da `switchport port-security violation restrict`, PC1 o'rniga Laptop0 ni ulang va ping qiling. Port o'chmaydi, ping o'tmaydi, `show port-security interface fa0/2` da `Security Violation Count` o'sib boradi.

## Ilova D · Bilmagan savolga

- "Yaxshi savol. Keling, qurilmaning o'zidan so'raymiz" — `?` bilan buyruq va uning davomi topiladi. Masalan, "port security'da nechta MAC bo'ladi?" → `switchport port-security maximum ?` → `<1-132>`.
- "Keling, hozir Packet Tracer'da sinab ko'ramiz" — ko'p savolga javob ikki buyruqda chiqadi.
- "Keyingi darsda javob beraman" yoki "LMS forumiga yozing" — va haqiqatan javob bering.
- Taxmin qilib javob bermang: noto'g'ri javob keyin talabaning boshida qoladi.
