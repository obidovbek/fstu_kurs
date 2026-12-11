# Onlayn darslar rejasi — dekabr 2026

**Vaziyat.** Semestr (21.09–03.01) LMS materiallari bilan onlayn o'tdi, talabalar yaxshi o'zlashtirmagan (ko'chirma, AI hisobotlar — `KT/baholar`, `MB/baholar`). 12–14-haftalarda har fandan 9 ta jonli dars bor (BigBlueButton, har biri 60 daqiqa): **3 ma'ruza + 6 amaliy**. Shu 9 soatga dasturning yadrosi sig'diriladi; tafsilotlar LMS'dagi haftalik materiallarda qoladi (mustaqil o'qish uchun, `KT/N-dars`, `MB/N-dars`).

## Qanday o'tamiz (ikkala fanga umumiy)

1. **Ma'ruza = xarita.** Har ma'ruza dasturning ~5 mavzusini qamraydi (har biriga ~10 daqiqa): faqat yakuniy testga kiradigan asosiy tushunchalar, har biriga bitta sxema yoki misol. Tafsilot uchun LMS'dagi haftalik ma'ruzaga havola beriladi.
2. **Amaliyot = qo'l bilan va o'zi yetarli.** Ma'ruzalarning ko'pi amaliyotlardan keyin keladi, shuning uchun har amaliyot o'ziga kerakli nazariyani o'zi 10 daqiqada beradi.
3. **60 daqiqaning tuzilishi:**

   | Vaqt | Ma'ruza | Amaliyot |
   | --- | --- | --- |
   | 0–5 | Kirish, BBB so'rovnoma (davomat + oldingi mavzudan 1 savol) | Xuddi shunday |
   | 5–50 | 4 blok × ~11 daqiqa, har blok oxirida 1 ta so'rovnoma | 5–15 nazariya · 15–40 jonli namoyish (ekran ulashiladi, talabalar parallel bajaradi) · 40–50 mustaqil mini-topshiriq (variant bilan) |
   | 50–60 | Xulosa, 3 ta test savoli, keyingi dars | Xulosa, uy vazifasi (LMS) |

4. **Har dars uchun to'plam** — `<FAN>/onlayn/<N-maruza | N-amaliy>/`:
   - `konspekt.md` — o'qituvchi uchun: daqiqalar bo'yicha nima deyiladi, buyruqlar, kutilgan natija, tipik xatolar va ularni tuzatish;
   - `tayyorgarlik.md` — o'qituvchining o'zi uchun kengaytirilgan matn: mavzuni tushuntirish, hayotiy misollar va tayyor hikoyalar, jonli namoyish, ehtimoliy savollarga javoblar (namuna: `KT/onlayn/1-maruza/`);
   - `yoriqnoma.pdf` (manbasi `yoriqnoma.html`) — dars paytida bir qarab eslash uchun: daqiqa/slayd bo'yicha oqim, so'rovnoma javoblari, shpargalka jadvallari;
   - `slaydlar.pptx` + `slaydlar.pdf` — oddiy uslubda (oq fon, Calibri, bitta ko'k rang, emoji yo'q), PowerPoint'da tahrirlanadi; PDF BBB'ga yuklanadi;
   - `topshiriq.md` — talaba uchun, jurnal raqami bo'yicha variantli;
   - `sorovnoma.md` — BBB so'rovnoma va test savollari.
5. **Yozib olish:** har dars BBB'da yoziladi — kela olmaganlar keyin ko'radi.
6. **Ko'chirmaga qarshi:** variant = jurnal raqami (KT: tarmoq manzili, VLAN raqamlari; MB: 30 ta predmet sohadan biri, `MB/2-dars/topshiriq.txt`). Skrinshotda o'z familiyasi bo'lishi shart (KT: `hostname` = familiya; MB: baza nomida familiya). Faqat `.pkt` / `.sql` fayl + skrinshot qabul qilinadi, AI yozgan matn-hisobot qabul qilinmaydi.
7. **Baholash bilan bog'lash:** har hafta bitta "N-amaliy mashg'ulot topshirig'i" (oraliqdan keyingi qoida) shu haftadagi amaliyotlardan yig'iladi → joriy nazorat (amaliyotdagi faollik, 20 ball). Haftalik testlar o'z vaqtida ochiladi: 12.12, 19.12, 26.12, 02.01. Ma'ruza oxiridagi savollar yakuniy test uslubida bo'ladi.

## KT — Kompyuter tarmoqlari (kurs 22)

| # | Sana | Dars | Mavzu | Dasturdan | LMS manba (`KT/`) |
| --- | --- | --- | --- | --- | --- |
| 1 | Cho 09.12 13:00 | 1-ma'ruza | Tarmoq xaritasi: tarix, qurilmalar, LAN/MAN/WAN va topologiyalar, standartlar (IEEE 802), OSI va TCP/IP, kabellar, Ethernet | M1–M5 | 1–5-dars ma'ruzalari |
| 2 | Ju 11.12 13:00 | 1-amaliy | Packet Tracer va birinchi LAN: interfeys, kabellar, IP berish, ping, Simulation rejimida ARP va ICMP | A1, A2, A3, A6 | 1-, 2-, 3-, 6-amaliy |
| 3 | Sha 12.12 13:00 | 2-amaliy | IPv4 manzillash va subnetting (klasslar, maska, CIDR, VLSM) + router bilan ikki tarmoqni ulash | A4 | 4-amaliy |
| 4 | Se 15.12 15:20 | 3-amaliy | Switch va router CLI: bazaviy sozlash, parollar, Telnet/SSH, port security | A5, A9, A13, A15, A16 | 5-, 11-, 12-, 13-, 19-amaliy |
| 5 | Cho 16.12 13:00 | 4-amaliy | VLAN, trunk va VLANlararo marshrutlash (router-on-a-stick) | A7, A8 | 7-amaliy |
| 6 | Ju 18.12 15:20 | 5-amaliy | WAN ulanishlar, statik va dinamik marshrutlash (RIPv2, OSPF) | A10, A11, A12 | 8-, 9-, 10-amaliy |
| 7 | Sha 19.12 13:00 | 6-amaliy | Xizmatlar va himoya: DHCP, DNS, Web, FTP, pochta, standart ACL; yakuniy mini-loyiha — korporativ tarmoq | A14, A17–A21 | 14-, 15-, 16-, 18-, 20-, 21-amaliy |
| 8 | Cho 23.12 15:20 | 2-ma'ruza | Paketning yo'li: simsiz va mobil tarmoqlar, tarmoq sathi va IPv4, marshrutlash algoritmlari (RIP, OSPF, BGP), ARP, TCP va UDP, oqim va tiqilinni boshqarish | M6–M10 | 5–9-dars ma'ruzalari |
| 9 | Ju 25.12 14:10 | 3-ma'ruza | Amaliy sath (HTTP, DNS, FTP, pochta), boshqaruv (SNMP, ICMP), xavfsizlik (kriptografiya, TLS, VPN, firewall/IDS), IPv6, SDN, sensor tarmoqlar + yakuniy nazoratga tayyorgarlik | M11–M15 | 10–15-dars ma'ruzalari |

**O'qituvchi tayyorgarligi (KT):** har amaliyotdan oldin namoyishni Packet Tracer'da o'zingiz bir marta to'liq bajarasiz (konspektdagi buyruqlar bilan, ~30–40 daqiqa). Ma'ruzadan oldin konspektni bir marta ovoz chiqarib o'qib chiqasiz.

## KT — D7, D5, D3 guruhlar (kurs 35 "Компьютерные сети", rus tilida)

5 ma'ruza + 7 amaliy, materiallar `KT/onlayn-ru/<N-maruza | N-amaliy>/` (mazmuni o'zbekcha darslar bilan bir xil, slaydlar va yo'riqnoma ruscha; o'qituvchi uchun matn — o'zbekcha `tayyorgarlik.md`).

| # | Sana | Dars | BBB cmid | Mavzu |
| --- | --- | --- | --- | --- |
| 1 | Ju 11.12 15:20 | 1-amaliy | 23633 | = KT 1-amaliy (Packet Tracer va birinchi LAN) |
| 2 | Ju 11.12 16:30 | 1-ma'ruza | 23634 | = KT 1-ma'ruza (tarmoq xaritasi, OSI va TCP/IP), amaliyotdan keyin |
| 3 | Sha 12.12 13:00 | 2-ma'ruza | 23635 | hali rejalanmagan |
| 4 | Sha 12.12 16:30 | 2-amaliy | 23636 | hali rejalanmagan |
| 5 | Pa 17.12 16:30 | 3-ma'ruza | 23637 | hali rejalanmagan |
| 6 | Ju 18.12 13:00 | 3-amaliy | 23638 | hali rejalanmagan |
| 7 | Ju 18.12 16:30 | 4-ma'ruza | 23639 | hali rejalanmagan |
| 8 | Sha 19.12 13:00 | 5-ma'ruza | 23640 | hali rejalanmagan |
| 9 | Sha 19.12 16:30 | 4-amaliy | 23641 | hali rejalanmagan |
| 10 | Se 22.12 14:10 | 5-amaliy | 23642 | hali rejalanmagan |
| 11 | Cho 23.12 13:00 | 6-amaliy | 23643 | hali rejalanmagan |
| 12 | Ju 25.12 16:30 | 7-amaliy | 23644 | hali rejalanmagan |

Ustma-ust: Sha 12.12 13:00 (kurs 22 2-amaliy) va Sha 19.12 13:00 (kurs 22 6-amaliy) — kurs 35 ma'ruzasi bilan bir vaqtda.

## MB — Ma'lumotlar bazasi (kurs 19; D7, D5, D3 — kurs 36)

| # | O'zbek guruh | D7, D5, D3 | Dars | Mavzu | Dasturdan | LMS manba (`MB/`) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Pa 10.12 15:20 (1-amaliy bilan birga) | vaqti yo'q | 1-ma'ruza | MB asoslari, arxitektura, ER-model, relyatsion model va kalitlar, normallashtirish (1NF–BCNF) | M1–M4 | 1–4-dars ma'ruzalari |
| 2 | Pa 10.12 15:20 | Du 14.12 15:20 | 1-amaliy | MBBT o'rnatish + o'z predmet sohasi bo'yicha ER-diagramma (draw.io) | A1, A2 | 1-, 2-amaliy |
| 3 | Sha 12.12 14:10 | Se 15.12 13:00 | 2-amaliy | Jadvallar: CREATE/ALTER, cheklovlar (PK, FK, UNIQUE, NOT NULL, CHECK), INSERT/UPDATE/DELETE | A3 | 3-amaliy |
| 4 | Du 14.12 14:10 | Cho 16.12 16:30 | 3-amaliy | SELECT: WHERE, AND/OR/NOT, IN, BETWEEN, LIKE, ORDER BY, agregat funksiyalar, GROUP BY / HAVING | A4 | 4-amaliy |
| 5 | Se 15.12 14:10 | Pa 17.12 14:10 | 4-amaliy | JOIN'lar, ichki so'rovlar, VIEW, indeks bilan va indekssiz so'rov (EXPLAIN) | A5, A6 | 5-, 6-amaliy |
| 6 | Sha 19.12 14:10 | Du 14.12 16:30 | 2-ma'ruza | SQL tili: DDL/DML/DQL/DCL/TCL, turlar va cheklovlar, SELECT bajarilish tartibi, JOIN, so'rov rejasi, indekslar (B-tree, hash), SI bilan optimallashtirish | M5–M9 | 5–7-dars ma'ruzalari |
| 7 | Du 21.12 13:00 | Du 21.12 14:10 | 3-ma'ruza | Tranzaksiyalar va ACID, xavfsizlik va SQL Injection, trigger va protseduralar, NoSQL, JSON, OLAP, SI va MB + yakuniy nazoratga tayyorgarlik | M10–M15 | 8–15-dars ma'ruzalari |
| 8 | Se 22.12 14:10 | Se 22.12 13:00 | 5-amaliy | Tranzaksiya (COMMIT, ROLLBACK, SAVEPOINT, deadlock), rollar va GRANT, funksiya va trigger, zaxira nusxa va tiklash | A7–A10 | 7–10-amaliy |
| 9 | Pa 24.12 15:20 | Se 22.12 16:30 | 6-amaliy | NoSQL (MongoDB), JSONB va to'liq matnli qidiruv, analitik so'rov va materialized view, Python bilan oddiy interfeys; mini-loyiha himoyasi | A11–A14 | 11–14-amaliy |

D-guruhlarda tartib boshqacha: 2-ma'ruza 14.12 da, 1-amaliydan keyinoq keladi.

**MBBT:** namoyish uchun PostgreSQL (kompyuterda Docker bor) + DBeaver tavsiya etiladi — 5–6-amaliyotdagi JSONB va materialized view shunda bor. Talabalar 1–4-amaliyotni istalgan MBBT'da (MySQL ham) bajarishi mumkin. O'rnata olmaganlar brauzerdagi muhitda ishlaydi (db-fiddle.com yoki onecompiler.com).

## Darslardan oldin (tashkiliy)

- Packet Tracer — kompyuterda yo'q; Cisco NetAcad (Skills for All) akkaunti bilan yuklanadi. 11.12 dagi 1-amaliydan oldin shart, iloji bo'lsa 09.12 dagi 1-ma'ruzada ko'rsatish uchun.
- MBBT muhiti (PostgreSQL yoki MySQL + DBeaver) — 10.12 dagi 1-amaliydan oldin.
- LMS e'lonlari (KT va MB): jadval, BBB havolalari, nima o'rnatish kerak — 09.12 gacha (talabalarga ko'rinadi, ruxsatingiz bilan joylanadi).
- Kurs 36 ("База данных", D-guruhlar) — 2026-12-08 da ochilmaydi: "Вы исключены из списка преподавателей этого курса". Birinchi dars 14.12 15:20; undan oldin kafedra yoki LMS administratori orqali tiklash kerak.

## Ochiq savollar

1. D7, D5, D3 guruhlarda dars rus tilidami? (Kurs 36 rus tilida.) Shunday bo'lsa MB materiallari ikki tilda tayyorlanadi.
2. ~~MB 1-ma'ruza qachon?~~ 2026-12-09: o'tmay qolgan, 10.12 da 1-amaliy bilan bir kunda; materiallar alohida (`MB/onlayn/1-maruza/`, `MB/onlayn/1-amaliy/`).
3. MB namoyishi: PostgreSQL yoki MySQL?
