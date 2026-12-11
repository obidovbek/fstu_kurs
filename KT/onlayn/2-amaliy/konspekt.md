# KT 2-amaliy — IP manzillash, subnetting va router bilan ikki tarmoq

**Qachon:** shanba, 12.12.2026, 13:00–14:00 (Toshkent vaqti) · BBB: https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23369 (kurs 22)
**Guruhlar:** D8-25 AX, D6-25 DI, D4-25 KI, D2-25 SI, D1-25 ATT, D1A-25 ATT, 2OTD2A-25 SI, 2OTD8A-25 AX, D4A-25 KI
**Materiallar:** `slaydlar.pdf` (BBB'ga yuklanadi, 24 ta), `slaydlar.pptx` (tahrirlash uchun), `topshiriq.md`, `yoriqnoma.pdf` (dars paytida), `tayyorgarlik.md` (bugun kechqurun o'qish uchun).
**Dasturdan:** A4 — manzillash prinsiplari, klassli manzillash, subnetting, VLSM.

Dars oxirida talaba uchta narsani qila olsin:
1. Prefiksdan maskani va hostlar sonini topadi: /26 → 255.255.255.192 → 62 ta host.
2. Tarmoqni teng va har xil (VLSM) qismlarga bo'ladi: har qismning tarmoq manzili, hostlar oralig'i va broadcast manzilini yozadi.
3. Packet Tracer'da ikki tarmoqni router bilan ulaydi, kompyuterlarga gateway beradi va `ping`, `tracert` bilan tekshiradi.

Darsning yuragi — sl. 9 dagi jadval (prefiks → maska → blok → hostlar). Hamma hisob shu jadvaldan qilinadi, kalkulyator kerak emas. Vaqt yetmasa klasslarni (sl. 6) qisqartiring, router namoyishini emas.

Diqqat: jadvalda shu soat 13:00 da kurs 35 (D7, D5, D3, rus) 2-ma'ruzasi ham turibdi — ikki dars ustma-ust. Qaysi birini ko'chirishni oldindan hal qiling.

---

## Bugun kechqurun (darsdan oldin)

1. **Packet Tracer** o'rnatilmagan bo'lsa — avval o'rnating (`KT/onlayn/1-amaliy/konspekt.md`, 1-band).
2. **Namoyishni bir marta o'zingiz bajaring** — quyidagi 1–4-qadamlar, taxminan 25 daqiqa. Tayyor faylni `namoyish_2-amaliy.pkt` deb saqlang. Darsda noldan qurasiz, biror narsa ishlamasa shu faylni ochasiz.
3. **Sl. 9 dagi jadvalni qog'ozga ko'chirib**, oldingizga qo'ying. Chatdagi javoblarni shu bilan tekshirasiz.
4. `tayyorgarlik.md` ni o'qing: ikkilik sanoq, maska, bo'lish va router — sodda tilda, talabalar beradigan savollar bilan.

## Darsdan 15 daqiqa oldin

- BBB'ga kiring, `slaydlar.pdf` ni yuklang, yozib olishni yoqing.
- Packet Tracer ochiq, ish maydoni bo'sh (File → New). Zaxira fayl qo'l ostida.
- `yoriqnoma.pdf` ochiq yoki chop etilgan: 2-betda variantlar kaliti bor.

---

## Vaqt rejasi (60 daqiqa)

| Vaqt | Slayd | Nima qilinadi |
|---|---|---|
| 0–5 | 1–3 | Salom, reja. So'rovnoma: 1-amaliydagi tarmoqqa boshqa tarmoq kompyuteri |
| 5–14 | 4–7 | IPv4 = 32 bit, ikkilik sanoq, maska va prefiks, klasslar. So'rovnoma 1 |
| 14–27 | 8–12 | Tarmoq, hostlar, broadcast. Jadval. 4 ga bo'lish, VLSM. So'rovnoma 2 |
| 27–45 | 13–20 | Packet Tracer: router bilan 2 tarmoq, gateway, ping, tracert. So'rovnoma 3 |
| 45–53 | 21 | Mustaqil ish: har kim o'z variantini hisoblaydi, chatga yozadi |
| 53–60 | 22–24 | Topshiriq, test savoli, xulosa |

So'rovnoma javoblari: sl. 3 — **B**, sl. 7 — **C**, sl. 12 — **C**, sl. 20 — **B**, sl. 23 — **B**.

---

## 0–5 · Kirish (sl. 1–3)

- "Kecha bitta switch'ga ulangan kompyuterlar bir-biri bilan gaplashdi. Bugun ikkita savolga javob beramiz: katta tarmoqni qanday qilib kichik bo'laklarga bo'lamiz va bir tarmoqdagi kompyuter boshqa tarmoqdagisiga qanday yetib boradi."
- "Birinchi yarmida qog'oz-qalam bilan hisoblaymiz, ikkinchi yarmida Packet Tracer'da router qo'yamiz."

So'rovnoma (sl. 3): javob **B**. "To'g'ri — 192.168.2.5 boshqa tarmoqda, switch uni bog'lay olmaydi. Uni bog'laydigan qurilma — router. Darsning oxirida shuni quramiz."

## 5–14 · IPv4 va maska (sl. 4–7)

- **sl. 4 — 32 bit:** "IP manzil — to'rtta son. Kompyuter uchun esa bu 32 ta nol va bir. Har bir son — 8 bit, shuning uchun 0 dan 255 gacha."
  Ikkilikni sekin ko'rsating: 8 ta katak 128, 64, 32, 16, 8, 4, 2, 1. "Bir turgan kataklarni qo'shamiz: 10101000 = 128 + 32 + 8 = 168."
  Chatga savol: "11100000 nechaga teng?" (javob: 128 + 64 + 32 = 224 — maskalarda uchraydi). Keyin: "200 ni ikkilikda yozing" (javob: 11001000 = 128 + 64 + 8).
- **sl. 5 — maska va prefiks:** "Maska manzilning qaysi qismi tarmoq, qaysi qismi kompyuter ekanini ko'rsatadi. Maskadagi birlar — tarmoq qismi. 255.255.255.0 da 24 ta bir bor, shuning uchun qisqacha /24 deb yoziladi. /26 — 26 ta bir: 255.255.255.192."
  Pastdagi qator: maskaning oxirgi soni faqat shulardan biri bo'ladi: 0, 128, 192, 224, 240, 248, 252, 255.
- **sl. 6 — klasslar:** tez o'ting. "Ilgari tarmoq hajmi birinchi songa qarab qat'iy edi: A, B, C klasslar. Hozir prefiks ishlatiladi, lekin testda klasslar so'raladi." Xususiy manzillarni alohida ayting: 10.x, 172.16–31.x, 192.168.x — "uy va ofis ichida, Internetda yo'q".
- So'rovnoma 1 (sl. 7): javob **C** (/26).

## 14–27 · Tarmoqni bo'lish (sl. 8–12)

- **sl. 8 — uch xil manzil:** "Har tarmoqda birinchi manzil — tarmoqning nomi, oxirgisi — broadcast, ya'ni 'hammaga'. Ikkalasini kompyuterga berib bo'lmaydi. Orasidagilar — kompyuterlar uchun." Formula: hostlar = 2ⁿ − 2, n = 32 − prefiks. /24: 2⁸ − 2 = 254.
- **sl. 9 — jadval:** "Shu jadvalni daftaringizga yozib oling — bugungi va topshiriqdagi hamma hisob shundan." Blok = 256 − maskaning oxirgi soni.
- **sl. 10 — 4 ga bo'lish:** 192.168.10.0/24 ni 4 ga bo'lamiz. "4 ta qism — har biri 256 / 4 = 64 ta manzil. Jadvalda 64 — /26." Keyin qatorlarni birga to'ldiring: 0, 64, 128, 192 — har biri oldingisidan 64 ga katta. Broadcast — keyingi qismning boshidan bitta kam.
  Pastdagi savol: "192.168.10.100 qaysi qismda?" — "100 soni 64 va 128 orasida, demak 2-qism: tarmoq .64, broadcast .127." Bu yakuniy testda ko'p uchraydigan savol.
- **sl. 11 — VLSM:** "Hayotda bo'limlar har xil: birida 50 kishi, birida 10. Hammasiga 64 tadan bersak, isrof bo'ladi. VLSM — har bo'limga o'ziga yetadigan blok." Uch qoida: kattasidan boshlang · jadvaldan blok tanlang (kompyuterlar + 1 router sig'sin) · ketma-ket bering.
  Misolni birga yeching: 50 → 64 (/26) → .0–.63; 25 → 32 (/27) → .64–.95; 10 → 16 (/28) → .96–.111. "Qolgani — kelajak uchun zaxira."
- So'rovnoma 2 (sl. 12): javob **C** (/27: 30 ta host, 25 + 1 sig'adi; /28 da 14 ta — yetmaydi).

## 27–45 · Packet Tracer: router bilan ikki tarmoq (sl. 13–20)

- **sl. 13 — router:** "Kompyuter paket jo'natishdan oldin tekshiradi: qabul qiluvchi o'z tarmog'imdami? Ha bo'lsa — switch orqali to'g'ridan-to'g'ri. Yo'q bo'lsa — paketni routerga beradi. Routerning manzili kompyuterda **Default Gateway** deb yoziladi. Mahalladan chiqish darvozasi."
- **sl. 14 — topologiya:** 192.168.10.0/24 ning birinchi ikki qismi: chapda .0/26, o'ngda .64/26. Router har tarmoqda birinchi host manzilini oladi: .1 va .65.

Ekranni ulashing. Har qadamdan keyin: "Kim bajardi — chatga '+'." 20–30 soniya kuting.

**1-qadam. Qurilmalar va kabellar** (sl. 15)
1. Network Devices → Routers → **2911** → ish maydoniga (o'rtaga). Nomi Router0.
2. Switches → **2960** → ikkita: Switch0 chapda, Switch1 o'ngda.
3. End Devices → **PC** → 4 ta: PC0, PC1 chapda, PC2, PC3 o'ngda.
4. Connections → **Copper Straight-Through**:
   - Router0 **GigabitEthernet0/0** → Switch0 **GigabitEthernet0/1**;
   - Router0 **GigabitEthernet0/1** → Switch1 **GigabitEthernet0/1**;
   - PC0 → Switch0 Fa0/1, PC1 → Switch0 Fa0/2, PC2 → Switch1 Fa0/1, PC3 → Switch1 Fa0/2.
5. Router tomonidagi uchlar **qizil** qoladi.

Aytiladi: "Qizil — xato emas. Switch portlari o'zi yonadi, router portlari esa o'chiq holda keladi. Routerni biz o'zimiz yoqamiz."

**2-qadam. Router interfeyslari** (sl. 16)
1. Router0 → **Config** → chapda INTERFACE → **GigabitEthernet0/0**.
2. **Port Status: On** ga belgi qo'ying.
3. IPv4 Address: `192.168.10.1`. Subnet Mask katagini bosing — `255.255.255.0` chiqadi, uni o'chirib `255.255.255.192` yozing.
4. Pastdagi **Equivalent IOS Commands** oynasini ko'rsating: "Biz bosgan narsalarni router o'z tilida yozib boryapti. 3-amaliyda shu buyruqlarni o'zimiz yozamiz."
5. **GigabitEthernet0/1**: On, `192.168.10.65`, `255.255.255.192`.
6. Uchlar yashil bo'ladi (switch tomoni avval to'q sariq — Fast Forward Time).

**3-qadam. Kompyuterlar** (sl. 17)
1. PC0 → Desktop → IP Configuration → Static: `192.168.10.2`, maska `255.255.255.192` (qo'lda!). **Default Gateway'ni hozircha bo'sh qoldiring** — bu ataylab.
2. PC2: `192.168.10.66`, `255.255.255.192`, Gateway `192.168.10.65`.
3. PC1 (`.3`, gateway `.1`) va PC3 (`.67`, gateway `.65`) — vaqt bo'lsa to'ldiring, bo'lmasa "o'zingiz to'ldirasiz" deng.

Aytiladi: "Packet Tracer maskani eski klass qoidasi bilan qo'yadi: 192 bilan boshlansa — /24. Biz esa bo'ldik, bizda /26. Shuning uchun har safar o'zingiz yozasiz."

**4-qadam. Tekshirish** (sl. 18)
1. PC0 → Command Prompt → `ping 192.168.10.3` (o'z tarmog'idagi PC1) — javob bor.
2. `ping 192.168.10.66` (PC2) — **Request timed out**. Chatga so'rang: "Nega? Kabel ham, IP ham bor." Javob: gateway yo'q, kompyuter boshqa tarmoqqa qaysi eshikdan chiqishni bilmaydi.
3. PC0 → IP Configuration → Default Gateway: `192.168.10.1`.
4. Yana `ping 192.168.10.66` — birinchi qator timeout bo'lishi mumkin (ARP), keyin `Reply ... TTL=127`. "Kecha TTL=128 edi, bugun 127 — paket bitta routerdan o'tdi va router 1 ni ayirdi."
5. `tracert 192.168.10.66` — 1-qator `192.168.10.1` (router), 2-qator `192.168.10.66`. "Paketning yo'li: avval darvoza, keyin manzil."

**Router nimani biladi** (sl. 19)
1. Router0 → **CLI**. "Would you like to enter the initial configuration dialog? [yes/no]" chiqsa — `no`, Enter.
2. `enable` → `show ip interface brief`: G0/0 va G0/1 da IP bor, `up up`. G0/2 — `administratively down` (ishlatmadik).
3. `show ip route`: ikki **C** qatori — `192.168.10.0/26` va `192.168.10.64/26`, "directly connected". "Router o'ziga ulangan tarmoqlarni o'zi biladi, biz hech narsa o'rgatmadik. Uzoqdagi tarmoqlarni o'rgatish — 5-amaliyda."

So'rovnoma 3 (sl. 20): javob **B** (gateway).

Vaqt ortsa — Simulation: PC0 dan PC2 ga Add Simple PDU. Router yonidagi konvertni ochib ko'rsating: Layer 3 da IP manzillar o'sha-o'sha, Layer 2 da MAC manzillar yangilangan. "Xat (IP) o'zgarmaydi, lekin har mahallada uni yangi pochtachi (MAC) olib boradi."

## 45–53 · Mustaqil ish (sl. 21)

- Realtime rejimiga qayting, ekran ulashishni to'xtating.
- "N — jurnaldagi raqamingiz, tarmog'ingiz 192.168.N.0/24. Kompyuterlar soni — N ning oxirgi raqami bo'yicha jadvaldan. 5 daqiqada uch LAN'ning prefiksi va tarmoq manzilini chatga yozing."
- Namuna: "N = 17: A — 192.168.17.0/25, B — 192.168.17.128/27, C — 192.168.17.160/28".
- Javoblarni `yoriqnoma.pdf` 2-betidagi kalit bilan tekshiring. Xato bo'lsa, ovoz chiqarib birga tuzating: "Nechta kompyuter? Jadvalda qaysi blokka sig'adi? Oldingi blok qayerda tugadi?"
- Vaqt qolsa 1 talabaga taqdimotchi huquqini bering — Packet Tracer'da router qo'yishni boshlasin.

## 53–60 · Topshiriq va xulosa (sl. 22–24)

- sl. 22: hisob jadvali + .pkt + 3 skrinshot. Muddat: dushanba, 14.12, 23:59. "Maska va gateway'ni tekshiring — ko'p xato shu ikkisida."
- Test savoli (sl. 23): javob **B** (62).
- sl. 24: uchta xulosa, keyingi dars: seshanba, 15.12, 15:20 — 3-amaliy (switch va router CLI, parollar, SSH).
- Yozib olishni to'xtating.

---

## Tipik xatolar va tuzatish

| Talaba aytadi | Sabab | Nima qilish kerak |
|---|---|---|
| "Router porti qizil" | Port o'chiq | Config → interfeys → Port Status: On (yoki CLI'da `no shutdown`) |
| "O'z tarmog'iga ping bor, boshqasiga yo'q" | Gateway bo'sh yoki boshqa tarmoqniki | Gateway = routerning **shu** tarmoqdagi manzili (.1 yoki .65) |
| "Hech qayerga ping yo'q" | Maska 255.255.255.0 qolgan yoki IP boshqa qismdan | IP Configuration'ni jadval bilan solishtirish |
| "IP manzilni qabul qilmayapti" (xato oynasi) | Kompyuterga tarmoq manzili yoki broadcast berilgan (.0, .63, .64, .127) | Hostlar oralig'idan manzil berish |
| "Router: % ... overlaps with GigabitEthernet0/0" | Ikki interfeysga bir qismdan manzil berilgan | Har interfeys — boshqa qism |
| "Birinchi ping Request timed out" | ARP: avval MAC manzil so'raladi | Normal, yana bir marta ping |
| "CLI'da [yes/no] so'rayapti" | Routerning birinchi ishga tushishi | `no`, Enter |
| "show buyrug'i ishlamayapti" | Xato yozilgan yoki `Router>` emas | `enable`, keyin `show ip interface brief` |
| "VLSM'da manzillar ustma-ust tushdi" | Kichik blokdan boshlangan | Kattasidan boshlash, har blok oldingisi tugagan joydan |
| "/27 ni .40 dan boshladim" | Blok faqat o'z hajmiga karrali sondan boshlanadi | /27 — 0, 32, 64, 96 ...; /26 — 0, 64, 128, 192 |

## Manbalar
- `KT/3-dars/4-amaliy mashgulot.pdf` — manzillash prinsiplari, klasslar, 192.168.1.0/24 ni 4 ga bo'lish (eski topshiriq).
- `KT/6-dars/Tarmoq protokollari. Tarmoq sathi...pdf` — tarmoq sathi va IPv4 nazariyasi (mustaqil o'qish uchun).
