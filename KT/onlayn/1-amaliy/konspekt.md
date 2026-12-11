# KT 1-amaliy — Packet Tracer va birinchi lokal tarmoq

**Qachon:** juma, 11.12.2026, 13:00–14:00 (Toshkent vaqti) · BBB: https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23368 (kurs 22)
**Guruhlar:** D8-25 AX, D6-25 DI, D4-25 KI, D2-25 SI, D1-25 ATT, D1A-25 ATT, 2OTD2A-25 SI, 2OTD8A-25 AX, D4A-25 KI
**Materiallar:** `slaydlar.pdf` (BBB'ga yuklanadi, 24 ta), `slaydlar.pptx` (tahrirlash uchun), `topshiriq.md`, `yoriqnoma.pdf` (dars paytida), `tayyorgarlik.md` (bugun kechqurun o'qish uchun).
**Dasturdan:** A1 simulyatorlar, A2 Packet Tracer o'rnatish, A3 interfeys va qurilmalar, A6 LAN loyihalash.

Dars oxirida talaba uchta narsani qila olsin:
1. Packet Tracer'da qurilma qo'yib, to'g'ri kabel bilan ulaydi.
2. Kompyuterlarga IP manzil berib, `ping` bilan tekshiradi.
3. Simulation rejimida ARP va ping paketining yo'lini ko'radi va switch nima qilishini tushuntiradi.

Eng muhim qism — 15–40-daqiqalardagi jonli namoyish. Vaqt yetmasa nazariyani (sl. 5–8) qisqartiring, namoyishni emas.

---

## Bugun kechqurun (darsdan oldin)

1. **Packet Tracer'ni o'rnating** (kompyuterda hali yo'q): netacad.com → Log in yoki Sign up → Resources → Packet Tracer → Windows 64-bit. O'rnatgach bir marta oching va akkaunt bilan kiring. Taxminan 30 daqiqa.
2. **Namoyishni bir marta o'zingiz bajaring** — quyidagi 1–4-qadamlar bo'yicha, taxminan 30–40 daqiqa. Tayyor bo'lgan faylni `namoyish_1-amaliy.pkt` deb saqlang. Darsda hammasini noldan qurasiz, lekin biror narsa ishlamay qolsa shu faylni ochasiz.
3. `tayyorgarlik.md` ni o'qing — har qadam nega shunday ekanini va talabalar beradigan savollarga javoblarni tushuntiradi.

## Darsdan 15 daqiqa oldin

- BBB'ga kiring, `slaydlar.pdf` ni yuklang (pastdagi "+" → Upload/Manage presentations).
- Yozib olishni yoqing (Start recording).
- Packet Tracer ochiq, ish maydoni bo'sh (File → New). Zaxira fayl ham qo'l ostida.
- Ekran ulashishni bir marta sinab ko'ring: pastdagi monitor belgisi → Packet Tracer oynasi. Slaydlarga qaytish — "Stop sharing".

---

## Vaqt rejasi (60 daqiqa)

| Vaqt | Slayd | Nima qilinadi |
|---|---|---|
| 0–5 | 1–4 | Salom, bugungi reja, so'rovnoma: Packet Tracer bormi? O'rnatish qisqacha |
| 5–13 | 5–9 | Nazariya: LAN, hub va switch, kabellar, IP va MAC. So'rovnoma 1 |
| 13–15 | 10 | Packet Tracer oynasi: sxema, keyin ekranni ulashib, haqiqiy oyna |
| 15–30 | 11–16 | Namoyish: qurish, IP berish, ping, ARP va MAC jadvallari. So'rovnoma 2 |
| 30–40 | 17–20 | Simulation: ARP va ping paketining yo'li, PDU oynasi. So'rovnoma 3 |
| 40–52 | 21 | Mustaqil ish: har kim o'z variantini boshlaydi |
| 52–60 | 22–24 | Topshiriq va baholash, test savoli, xulosa, keyingi dars |

So'rovnoma javoblari: sl. 3 — davomat (to'g'ri javob yo'q), sl. 9 — **B**, sl. 16 — **B**, sl. 20 — **C**, sl. 23 — **B**.
BBB'da A)–D) variantli slaydda pastda "Quick Poll" tugmasi chiqadi — bosing, 30–40 soniya kuting, natijani "Publish" qiling.

---

## 0–5 · Kirish (sl. 1–4)

Nima deyiladi:
- "Chorshanba kuni ma'ruzada tarmoq qanday tuzilganini gaplashdik. Bugun o'sha narsani o'z qo'limiz bilan quramiz: 4 ta kompyuter va bitta switch'dan tarmoq yig'amiz va paket qanday yurishini ko'ramiz."
- "Packet Tracer bo'lsa — men bilan birga bajaring. Bo'lmasa — kuzatib boring, dars yozib olinyapti, uyda takrorlaysiz."

So'rovnoma (sl. 3). "Yo'q" deganlar ko'p bo'lsa, sl. 4 dagi 4 qadamni o'qib bering va davom eting. O'rnatishga darsda vaqt sarflamang.

## 5–13 · Nazariya (sl. 5–9)

- **sl. 5 — LAN:** "Lokal tarmoq uch narsadan iborat: kompyuterlar, ularni bog'laydigan switch va kabellar. Universitetdagi kompyuter xonasi — xuddi shunday tarmoq."
- **sl. 6 — hub va switch:** "Hub kelgan ma'lumotni hamma kompyuterga yuboradi, kerakmi-kerakmasmi. Switch esa kim qaysi portda o'tirganini eslab qoladi va faqat kerakli kompyuterga yuboradi. Bugun buni Simulation rejimida ko'zimiz bilan ko'ramiz."
- **sl. 7 — kabellar:** "Kompyuterni switch'ga to'g'ri kabel bilan ulaymiz, switch'ni switch'ga — kross kabel bilan. Packet Tracer'da to'g'ri kabel tutash chiziq, kross kabel uzuq chiziq bo'lib ko'rinadi."
- **sl. 8 — IP va MAC:** "Har kompyuterning ikki manzili bor. MAC — tarmoq kartasining pasport raqami, zavodda yozilgan. IP — biz beradigan manzil. Maska 255.255.255.0 bo'lsa, birinchi uchta son bir xil bo'lgan kompyuterlar bitta tarmoqda bo'ladi."
- So'rovnoma 1 (sl. 9): javob **B**.

## 13–15 · Packet Tracer oynasi (sl. 10)

Sxemani ko'rsating, keyin ekranni ulashing va haqiqiy oynada o'sha joylarni sichqoncha bilan ko'rsating: pastda chapda qurilmalar, chaqmoq — kabellar, pastda o'ngda Realtime / Simulation, yuqorida konvert belgisi (Add Simple PDU).

## 15–30 · Namoyish (sl. 11–16)

Ekran ulashilgan. Har qadamdan keyin: "Kim bajardi, chatga '+' yozing." 20–30 soniya kuting, keyin davom eting.

**1-qadam. Qurilmalar va kabellar**
1. Network Devices → Switches → **2960** → ish maydoniga bosing. Nomi Switch0 bo'ladi.
2. End Devices → **PC** → 4 marta qo'ying: PC0, PC1, PC2, PC3.
3. Connections (chaqmoq) → **Copper Straight-Through** (qora tutash chiziq).
4. PC0 → FastEthernet0 → Switch0 → FastEthernet0/1. Xuddi shunday PC1 → Fa0/2, PC2 → Fa0/3, PC3 → Fa0/4.
5. Kabel uchlaridagi uchburchaklar: kompyuter tomoni darhol yashil, switch tomoni avval to'q sariq. Pastdagi **Fast Forward Time** ni 2–3 marta bosing — hammasi yashil bo'ladi.

Aytiladi: "Switch yangi ulangan portni taxminan 30 soniya tekshiradi, shuning uchun avval to'q sariq. Bu xato emas."

**2-qadam. IP manzillar**
1. PC0 → Desktop → IP Configuration → Static.
2. IPv4 Address: `192.168.1.1` → Subnet Mask katagini bosing → `255.255.255.0` o'zi chiqadi.
3. Default Gateway bo'sh. Oynani yoping.
4. PC1 — `192.168.1.2`, PC2 — `192.168.1.3`, PC3 — `192.168.1.4`.

Vaqt bo'lsa PC0 nomini o'zgartirib ko'rsating: Config → Display Name → `Obidov-PC0` (topshiriqda familiya kerakligini shu yerda eslating).

**3-qadam. Ping**
1. PC0 → Desktop → Command Prompt.
2. `ipconfig` — IP va maska to'g'ri yozilganini ko'rsating.
3. `ping 192.168.1.3` — 4 ta "Reply from 192.168.1.3" chiqadi.

Birinchi qator "Request timed out" bo'lsa: "Bu normal. Kompyuter avval qo'shnisining MAC manzilini so'radi, shuning uchun birinchi paket kechikdi. Yana bir marta ping qilamiz — to'rttasi ham keladi."

**Kim nimani eslab qoldi (sl. 15)**
1. PC0 da: `arp -a` — 192.168.1.3 ning MAC manzili chiqadi. "Kompyuter qo'shnisining MAC manzilini bilib oldi."
2. Switch0 → CLI → Enter → `show mac address-table` — ikki qator: Fa0/1 va Fa0/3 dagi MAC manzillar. "Biz switch'ga hech narsa o'rgatmadik, u o'zi o'rgandi: kim qaysi portda."

Buyruq xato bersa: `show mac-address-table` (chiziqcha bilan) yozing.

So'rovnoma 2 (sl. 16): javob **B** (192.168.1.25).

## 30–40 · Simulation (sl. 17–20)

1. Pastda o'ngda **Simulation** ni bosing. O'ngda Simulation Panel ochiladi.
2. **Edit Filters** → faqat **ARP** va **ICMP** belgilangan bo'lsin, qolganini olib tashlang. Aks holda switch'ning xizmat paketlari (STP, CDP) aralashib ketadi.
3. **Add Simple PDU** (yopiq konvert) → **PC1** ni bosing → **PC3** ni bosing. PC1 yonida konvert paydo bo'ladi.
4. **Capture / Forward** (▶| tugma) ni bir martadan bosib boring va har qadamni aytib bering:
   - PC1 → switch: ARP so'rovi. "PC1 so'rayapti: 192.168.1.4 kimda?"
   - switch → PC0, PC2, PC3: "Switch so'rovni hamma portga tarqatdi — bu broadcast."
   - PC0 va PC2 so'rovni tashlab yuboradi, PC3 javob beradi.
   - Keyin ICMP: PC1 → switch → faqat PC3. "Endi switch PC3 qaysi portda ekanini biladi — faqat o'sha portga yubordi."
   - PC3 javobi PC1 ga qaytadi. Pastda o'ngdagi ro'yxatda **Successful**.
5. Bitta ICMP konvertni bosing → **OSI Model** yorlig'i: Layer 3 — IP manzillar, Layer 2 — MAC manzillar, Layer 1 — port. ARP konvertida Layer 2 da qabul qiluvchi `FFFF.FFFF.FFFF` — "hammaga" degani.
6. Qaytadan ko'rsatish kerak bo'lsa: **Reset Simulation**.

Aytiladi: "Ma'ruzadagi inkapsulyatsiya mana shu: ma'lumot IP konvertga, u esa Ethernet konvertga solingan. Switch faqat tashqi konvertni — MAC manzilni o'qiydi."

So'rovnoma 3 (sl. 20): javob **C** (ARP).

Vaqt ortsa: switch o'rniga hub (Network Devices → Hubs → PT-Hub) qo'yib, xuddi shu tajribani qiling — ping paketi ham hammaga borganini ko'rasiz.

## 40–52 · Mustaqil ish (sl. 21)

- Realtime rejimiga qayting.
- "N — jurnaldagi raqamingiz. 2 ta switch, 6 ta kompyuter, tarmoq 192.168.N.0. Nomlar familiyangiz bilan."
- 7–10 daqiqa bering. Chatdagi savollarga javob bering.
- 1–2 talabaga taqdimotchi huquqini bering (ism ustiga bosing → Make presenter), ekranini ko'rsatsin. Xatosi bo'lsa — birga tuzating, bu eng foydali daqiqalar.

## 52–60 · Topshiriq va xulosa (sl. 22–24)

- sl. 22: nima topshiriladi va muddat (yakshanba, 13.12, 23:59). "Ko'chirilgan va AI yozgan hisobotlar baholanmaydi — faqat .pkt va skrinshot."
- Test savoli (sl. 23): javob **B** (MAC).
- sl. 24: uchta xulosa va keyingi dars: shanba, 12.12, 13:00 — 2-amaliy (IP manzillash, subnetting, router).
- Yozib olishni to'xtating.

---

## Tipik xatolar va tuzatish

| Talaba aytadi | Sabab | Nima qilish kerak |
|---|---|---|
| "Kabel qizil" | Kabel turi noto'g'ri (masalan, kompyuter–switch kross bilan) yoki port tanlanmagan | Kabelni o'chirib (Delete), Straight-Through bilan qayta ulash |
| "To'q sariq bo'lib turibdi" | Switch portni tekshiryapti | Fast Forward Time ni bosish yoki 30 soniya kutish |
| "Hamma qator Request timed out" | IP xato (masalan, 192.168.1.1 va 192.168.2.3) yoki maska bo'sh | IP Configuration'ni qayta tekshirish |
| "Invalid Command" | Buyruq xato yozilgan: `ping192.168.1.3`, `pnig` | Bo'sh joy va harflarni tekshirish |
| "IP Configuration oynasi yo'q" | Config yorlig'i ochilgan | **Desktop** yorlig'iga o'tish |
| "Bir nechta PC qo'ya olmayapman" | — | Har birini alohida bosib qo'yish |
| "Simulation'da hech narsa yurmayapti" | Capture/Forward bosilmagan yoki ICMP filtrda yo'q | Edit Filters'ni tekshirish, Capture/Forward bosish |
| "Simulation'da juda ko'p konvert" | Filtrda STP, CDP ham bor | Edit Filters → faqat ARP va ICMP |
| "Packet Tracer login so'rayapti" | Birinchi ishga tushirish | netacad akkaunti bilan kirish, internet kerak |

## Manbalar
- `KT/1-dars/1-amaliy mashgulot.docx` — tarmoq simulyatorlari (GNS3, Packet Tracer va boshqalar).
- `KT/2-dars/2-amaliy mashgulot.pdf` — Packet Tracer o'rnatish; `3-amaliy mashgulot.pdf` — interfeys.
- `KT/4-dars/6-amaliy mashgulot.pdf` — Packet Tracer'da LAN loyihalash (switch va hub bilan).
