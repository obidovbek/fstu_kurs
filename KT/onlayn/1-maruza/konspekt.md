# KT 1-ma'ruza — Tarmoq xaritasi: qurilmalar, OSI va TCP/IP

**Qachon:** chorshanba, 09.12.2026, 13:00–14:00 · BigBlueButton (kurs 22, BBB 23367)
**Dasturdan:** M1–M5 (tarix va tarkib · tasnif, topologiya, standartlar · OSI va TCP/IP · fizik muhit · LAN/WAN, Ethernet)
**Maqsad:** dars oxirida talaba 3 narsani bilsin:
1. Tarmoq nimalardan iborat (qurilmalar + muhit + qoidalar).
2. OSI 7 sathi va TCP/IP 4 sathi — har sath nima qiladi.
3. Ma'lumot tarmoqda qanday "o'raladi" (inkapsulyatsiya).

> **Sizga eslatma:** bu ma'ruza — "xarita". Har mavzuga chuqur kirmang, 1–2 misol yetadi. Eng muhim blok — 4-blok (OSI/TCP-IP), unga 20 daqiqa ajratilgan. Vaqt yetmasa 5-blokni qisqartiring, 4-blokni emas.

---

## Vaqt rejasi (60 daqiqa)

| Vaqt | Blok | Natija |
|---|---|---|
| 0–5 | Kirish va tashkiliy | Talabalar 9 darslik rejani biladi |
| 5–15 | 1. Tarmoq nima va qanday paydo bo'lgan | Qurilma turlari |
| 15–25 | 2. Tasnif, topologiya, standartlar | LAN/WAN, yulduz va boshqalar |
| 25–45 | 3. OSI va TCP/IP modellari | 7 sath, 4 sath, inkapsulyatsiya |
| 45–53 | 4. Fizik muhit va Ethernet | Kabellar, tezlik, MAC |
| 53–60 | Xulosa, test savollari, uy vazifasi | — |

Har blok oxirida bitta BBB so'rovnoma (Polling) — davomat ham bo'ladi.

---

## 0–5 daqiqa · Kirish

**Ekranda:** 1-slayd (mavzu), 2-slayd (9 ta dars jadvali).

**Nima deyiladi:**
- "Assalomu alaykum. Semestr davomida materiallar LMS'da bo'ldi. Endi 9 ta jonli darsda fanning eng asosiy qismini birga o'tamiz: 3 ta ma'ruza va 6 ta amaliyot."
- "Ma'ruzalarda — umumiy tushuncha, amaliyotlarda — Packet Tracer dasturida o'zingiz tarmoq qurasiz."
- "Juma kungi 1-amaliyotgacha **Cisco Packet Tracer** o'rnatgan bo'lishingiz kerak. Havola LMS'dagi e'londa."
- Baholash: joriy 30 ball (haftalik test + amaliy topshiriqlar), oraliq 20, yakuniy 50.
- "Dars yozib olinyapti, keyin LMS'da ko'rishingiz mumkin."

**So'rovnoma 0:** "Packet Tracer kompyuteringizda bormi?" — Ha / Yo'q / Bilmayman.

---

## 5–15 daqiqa · 1-blok: Tarmoq nima

**Ta'rif (slaydda):** *Kompyuter tarmog'i — ma'lumot almashish uchun aloqa kanallari bilan ulangan qurilmalar to'plami.*

**Tarmoqning 3 qismi:**
1. **Oxirgi qurilmalar (end devices):** kompyuter, telefon, printer, server — ma'lumot shu yerda paydo bo'ladi yoki shu yerga boradi.
2. **Oraliq qurilmalar:** ma'lumotni yetkazadi.
   - **Hub (konsentrator)** — kelgan signalni hammaga yuboradi ("baqiradi").
   - **Switch (kommutator)** — faqat kerakli kompyuterga yuboradi (MAC manzil bo'yicha).
   - **Router (marshrutizator)** — turli tarmoqlarni ulaydi, yo'l tanlaydi (IP manzil bo'yicha).
   - **Access point** — simsiz ulanish nuqtasi.
3. **Muhit:** kabel (mis, optik) yoki havo (Wi-Fi).

**Hayotiy misol:** "Uydagi Wi-Fi router — aslida 3 qurilma bitta qutida: router + switch + access point."

**Qisqa tarix (1 slayd, 2 daqiqa):**
- 1969 — ARPANET (AQSh), 4 ta kompyuter.
- 1973–1983 — TCP/IP protokollari; 1983 yildan ARPANET TCP/IP'ga o'tadi → Internet tug'iladi.
- 1980 — Ethernet standarti (lokal tarmoqlar).
- 1991 — World Wide Web (Tim Berners-Lee).
- 1997 — Wi-Fi (IEEE 802.11); keyin 3G, 4G, 5G.

**So'rovnoma 1:** "Qaysi qurilma turli tarmoqlarni ulaydi va yo'l tanlaydi?" — Hub / Switch / **Router** / Printer.

---

## 15–25 daqiqa · 2-blok: Tasnif, topologiya, standartlar

**Hajm bo'yicha (jadval slaydda):**

| Tur | Hudud | Misol |
|---|---|---|
| PAN | 1–10 m | Bluetooth quloqchin |
| LAN | bino, kampus | Universitet kompyuter xonasi |
| MAN | shahar | Shahar provayderi tarmog'i |
| WAN | mamlakat, dunyo | Internet |

**Topologiyalar (rasm bilan):**
- **Shina (bus)** — hammasi bitta kabelda; kabel uzilsa — hamma uziladi.
- **Yulduz (star)** — hammasi markazdagi switch'ga; bugun eng ko'p ishlatiladi. Kamchiligi: switch buzilsa — tarmoq to'xtaydi.
- **Halqa (ring)** — doira bo'ylab; eski Token Ring, FDDI.
- **To'liq bog'langan (mesh)** — har biri har biriga; ishonchli, lekin qimmat (Internet magistrali).
- **Daraxt (tree) va gibrid** — yulduzlar ierarxiyasi; korxonalarda.

**Standartlar — nega kerak:** "Turli firmalar qurilmasi bir-birini tushunishi uchun."
- **IEEE 802** oilasi: 802.3 — Ethernet (simli), 802.11 — Wi-Fi, 802.15 — Bluetooth/ZigBee.
- **IETF** — Internet protokollari (RFC hujjatlari: IP, TCP, HTTP).
- **ISO** — OSI modeli; **ITU** — telekommunikatsiya.

**So'rovnoma 2:** "Bugungi ofis tarmoqlarida eng ko'p qaysi topologiya?" — Shina / **Yulduz** / Halqa / Mesh.

---

## 25–45 daqiqa · 3-blok: OSI va TCP/IP (ASOSIY BLOK)

**Kirish gapi:** "Tarmoqda ma'lumot yuborish — juda murakkab ish. Uni bo'laklarga bo'lishgan: har bir 'sath' faqat o'z ishini qiladi. Xuddi pochta kabi: siz xat yozasiz, konvertga solasiz, pochta uni yetkazadi — siz yuk mashinasini o'ylamaysiz."

**OSI modeli — 7 sath (yuqoridan pastga, slaydda jadval):**

| № | Sath | Nima qiladi (oddiy tilda) | Ma'lumot birligi | Misol |
|---|---|---|---|---|
| 7 | Amaliy (Application) | Dastur bilan foydalanuvchi o'rtasida | Ma'lumot | HTTP, DNS, SMTP |
| 6 | Taqdimot (Presentation) | Format, shifrlash, siqish | Ma'lumot | JPEG, TLS shifrlash |
| 5 | Seans (Session) | Aloqani ochish va yopish | Ma'lumot | Seans boshqaruvi |
| 4 | Transport | Ishonchli yetkazish, port | **Segment** | TCP, UDP |
| 3 | Tarmoq (Network) | Manzil va yo'l tanlash | **Paket** | IP, router |
| 2 | Kanal (Data Link) | Qo'shni qurilmaga yetkazish | **Kadr (frame)** | Ethernet, MAC, switch |
| 1 | Fizik (Physical) | Bitlarni signalga aylantirish | **Bit** | Kabel, hub, signal |

**Eslab qolish uchun (inglizcha, pastdan yuqoriga):** "**P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way" → Physical, Data link, Network, Transport, Session, Presentation, Application.

**Uchta manzil — eng muhim jadval:**
- **MAC manzil** (2-sath) — qurilmaning "pasporti", tarmoq kartasiga yozilgan: `00:1A:2B:3C:4D:5E`.
- **IP manzil** (3-sath) — "uy manzili", tarmoqqa qarab o'zgaradi: `192.168.1.10`.
- **Port** (4-sath) — "xonadon raqami", qaysi dasturga: HTTP=80, HTTPS=443.

**Qurilmalar qaysi sathda:** hub — 1, switch — 2, router — 3.

**TCP/IP modeli — 4 sath (OSI bilan yonma-yon rasm):**

| TCP/IP | OSI'dagi mos sathlar | Protokollar |
|---|---|---|
| Amaliy | 7, 6, 5 | HTTP, DNS, FTP, SMTP |
| Transport | 4 | TCP, UDP |
| Internet | 3 | IP, ICMP, ARP |
| Tarmoqqa kirish | 2, 1 | Ethernet, Wi-Fi |

"OSI — o'rganish uchun nazariy model. TCP/IP — Internet aslida shunda ishlaydi."

**Inkapsulyatsiya (rasm: matryoshka/konvert):**
1. Brauzer sahifa so'raydi → **ma'lumot** (HTTP).
2. Transport port qo'shadi → **segment**.
3. Tarmoq sathi IP manzillar qo'shadi → **paket**.
4. Kanal sathi MAC manzillar qo'shadi → **kadr**.
5. Fizik sath → **bitlar** kabelga ketadi.
Qabul qiluvchida teskarisi — har sath o'z "konvertini" ochadi (dekapsulyatsiya).

"Juma kuni Packet Tracer'ning Simulation rejimida aynan shu konvertlarni ko'zingiz bilan ko'rasiz."

**So'rovnoma 3:** "Router qaysi OSI sathida ishlaydi?" — 1 / 2 / **3** / 7.
**So'rovnoma 4:** "Transport sathidagi ma'lumot birligi?" — Bit / Kadr / Paket / **Segment**.

---

## 45–53 daqiqa · 4-blok: Fizik muhit va Ethernet

**Kabellar (rasm bilan):**

| Kabel | Tezlik/masofa | Qayerda |
|---|---|---|
| O'ralgan juftlik UTP (Cat5e, Cat6) | 1–10 Gbit/s, 100 m gacha | Ofis, uy |
| Koaksial | eski tarmoqlar, kabel TV | Kam ishlatiladi |
| Optik tola | 10–100+ Gbit/s, km'lab | Provayder, binolar orasi |
| Simsiz (Wi-Fi) | yuzlab Mbit/s, ~50 m | Uy, kafe |

**Ikki tushuncha:**
- **O'tkazuvchanlik (bandwidth)** — sekundiga qancha bit (Mbit/s). "Quvurning kengligi."
- **Kechikish (latency)** — paket qancha vaqtda yetadi (ms). `ping` buyrug'i shuni ko'rsatadi.

**Ethernet (IEEE 802.3):** LAN'larning asosiy texnologiyasi. Ethernet → Fast Ethernet (100 Mbit/s) → Gigabit Ethernet (1 Gbit/s). Ma'lumot **kadr**larda yuboriladi, kadrda jo'natuvchi va qabul qiluvchi **MAC manzili** bor.

**Eski WAN texnologiyalari (bitta qator):** X.25, Frame Relay, ATM — o'tmishda shaharlar/mamlakatlararo tarmoqlar uchun; bugun ularning o'rnini optika va MPLS egallagan.

---

## 53–60 daqiqa · Xulosa va uy vazifasi

**3 ta asosiy fikr (slaydda):**
1. Tarmoq = oxirgi qurilmalar + oraliq qurilmalar + muhit + standartlar.
2. OSI — 7 sath, TCP/IP — 4 sath; har sathning o'z vazifasi, birligi, manzili bor.
3. Ma'lumot jo'natishda o'raladi (inkapsulyatsiya), qabul qilishda ochiladi.

**Yakuniy test uslubidagi 3 savol (so'rovnoma):**
1. Switch qaysi manzil bo'yicha ishlaydi? — IP / **MAC** / Port / DNS.
2. IEEE 802.11 qaysi texnologiya? — Ethernet / **Wi-Fi** / Bluetooth / ATM.
3. HTTP qaysi TCP/IP sathida? — **Amaliy** / Transport / Internet / Tarmoqqa kirish.

**Uy vazifasi:**
- Packet Tracer'ni o'rnatish va ishga tushirish (juma, 1-amaliyotgacha).
- Mustaqil o'qish: LMS'dagi 1–3-hafta ma'ruzalari (OSI va TCP/IP — 3-hafta).
- 12-hafta testi 12.12 da ochiladi.

**Yakunlovchi gap:** "Juma kuni 13:00 da 1-amaliyot — bugungi sathlarni Packet Tracer'da ko'ramiz."

---

## Tez-tez beriladigan savollar (javoblar tayyor)

- **"Switch va router farqi nima?"** — Switch bitta tarmoq ichida MAC bo'yicha uzatadi; router tarmoqlarni ulaydi va IP bo'yicha yo'l tanlaydi.
- **"Nega OSI'da 7, TCP/IP'da 4 sath?"** — TCP/IP yuqori 3 sathni (amaliy, taqdimot, seans) bittaga, pastki 2 sathni bittaga birlashtirgan; amalda shunday qulay.
- **"MAC o'zgaradimi?"** — Tarmoq kartasiga zavodda yoziladi (dasturiy almashtirish mumkin); IP esa tarmoqqa qarab beriladi.
- **"Wi-Fi qaysi sathda?"** — 1 va 2-sath (fizik va kanal).

## Manbalar (chuqurroq o'qish uchun)
- `KT/1-dars/1-Mavzu. Kompyuter tarmoqlari faniga kirish.pdf`, `KT/1-dars/KT_01_Tarmoqlar_tarixi.pdf`
- `KT/2-dars/2-Mavzu. Kompyuter tarmoqlari standartlari va topologiyalari.pdf`
- `KT/3-dars/3-Mavzu. OSI va TCP-IP modeli.pdf`
- `KT/4-dars/4-Mavzu. … X.25, Frame Relay va ATM tarmoqlari.pdf`
- `KT/5-dars/5-Mavzu. Simli va simsiz tarmoq texnologiyalari.pdf`
