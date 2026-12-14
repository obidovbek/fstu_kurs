# KT 3-amaliy — Switch va router CLI: parollar, Telnet va SSH, port security

**Qachon:** seshanba, 15.12.2026, 15:20–16:20 (Toshkent vaqti) · BBB: https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23370 (kurs 22)
**Guruhlar:** D8-25 AX, D6-25 DI, D4-25 KI, D2-25 SI, D1-25 ATT, D1A-25 ATT, 2OTD2A-25 SI, 2OTD8A-25 AX, D4A-25 KI
**Materiallar (shu papkada):** `slaydlar.pdf` (33 ta, BBB'ga yuklanadi), `slaydlar.pptx` (tahrirlash uchun), `packet-tracer.md` (namoyish qadam-baqadam: nimani bosasiz, nima yozasiz, ekranda nima chiqadi, shu payt nima deysiz), `buyruqlar.txt` (hamma buyruqlar bloklarda — nusxalab CLI'ga Paste qilish uchun), `yoriqnoma.pdf` (dars paytida yoningizda), `topshiriq.md` (uy vazifasi), `tayyorgarlik.md` (nazariya, o'zingiz uchun).
**Dasturdan:** A5 — kommutatorni dastlabki sozlash (CLI, hostname, banner, parollar); A13 — routerni dastlabki sozlash; A15 — Telnet; A16 — SSH; A9 — port security.

## 2-amaliydan davomi

- **Tarmoq o'sha:** 2911 router, ikkita 2960 switch, 192.168.10.0/26 va 192.168.10.64/26. 2-amaliyda routerni Config oynasida sichqoncha bilan sozlagan edik, bugun hammasi CLI'da, buyruqlar bilan. Kompyuter manzillari boshqa (.10, .11, .74), chunki .2 endi switch'niki.
- **Har muammo ikki slaydda (A va B)**, MB darslaridagidek:
  - A: 1) Holat — mini-sxema (gap qaysi qurilma haqida — sariq) va CLI yoki kompyuter ekrani; 2) Kerakli natija; 3) "Qanday yozamiz?" — bo'sh, ichida ishora.
  - B: xuddi shu slayd, buyruqlar va izoh bilan.
- **Har B slayddan keyin — Packet Tracer:** shu buyruqlarni yozasiz, ekranda slayddagi natija chiqadi. Slaydlardagi xabarlar Packet Tracer 9.0 dagi matnlar bilan solishtirilgan. MAC manzillar va `time<1ms` sizda boshqacha bo'lishi mumkin.

Dars oxirida talaba uchta narsani qila olsin:
1. CLI rejimlari orasida yuradi (`>`, `#`, `(config)#`, `(config-if)#`, `(config-line)#`). Qurilmaga nom, parollar va banner qo'yadi, sozlamani saqlaydi.
2. Router portiga IP berib yoqadi, switch'ga boshqaruv IP'si va gateway beradi. Kompyuterdan Telnet va SSH bilan kiradi.
3. Switch portiga port security qo'yadi, begona qurilma ulanganda port o'chishini ko'rsatadi va portni qayta yoqadi.

Eng muhim joylar:

| Mavzu | Slayd |
|---|---|
| Rejimlar | 3 |
| Parollar | 7–8 |
| Saqlash | 12–13 |
| Router porti | 15–16 |
| SSH | 25–27 |
| Port security | 28–30 |

Shu kuni 14:10 da MB 4-amaliy (kurs 19), oraliqda 10 daqiqa. Packet Tracer faylini MB darsidan **oldin** ochib qo'ying.

---

## A va B slaydlar bilan qanday ishlanadi

1. **A slayd.** Sarlavhadagi muammoni o'qing, holatga ishora qiling: "Mana hozir shunday." Keyin "Kerakli natija": "Mana shunday bo'lishi kerak. Qaysi rejimda, qanday buyruq yozamiz?"
2. **Kuting.**
   - Chatga yozdiriladigan joylar 6 ta (rejada "chatga"): sl. 5, 7, 12, 15, 21, 28. Ularda 30–40 soniya kuting.
   - Qolgan A slaydlarda 10 soniya jim turing va B'ga o'ting.
3. **B slayd.** Buyruqlarni qatorma-qator o'qing, taklifnomadagi belgiga e'tibor qarating: "Qarang, `(config-line)#` — konsol ichida turibmiz." Chatdagi birinchi to'g'ri javob egasini ismi bilan ayting.
4. **Packet Tracer.** Shu buyruqlarni yozing (`packet-tracer.md`, rejadagi qadam).
   - Birinchi 3–4 qadamda qo'lda, sekin yozing: talabalar Tab va `?` ni ko'rsin.
   - Keyingi qadamlarda `buyruqlar.txt` dan nusxalab CLI pastidagi **Paste** tugmasi bilan qo'yish mumkin.

---

## Bugun kechqurun (darsdan oldin)

1. **Boshlang'ich fayl** (15 daqiqa): `packet-tracer.md` → "Kechqurun: boshlang'ich fayl". Natija — `3-amaliy_boshlash.pkt`:
   - qurilmalar va kabellar bor, kompyuterlarga IP berilgan;
   - router va switch'lar toza, router bilan switch orasidagi uchlar qizil.
2. **Bir marta to'liq bajaring** (25–30 daqiqa): `packet-tracer.md` dagi 0–10-qadam.
   - Oxirida **Save As** → `3-amaliy_tayyor.pkt` (B reja shu).
   - Ekrandagi natijani slayddagi bilan solishtiring.
   - PC0 va Laptop0 ning MAC manzilini yozib qo'ying (sl. 30 dagi MAC'lar namuna).
3. Uchta narsaga alohida qarang — darsda kutilmagan bo'lmasin:
   - `shw` deb xato yozganda `Translating...` qancha kuttiradi (0-qadam);
   - router portini yoqqanda uchlar qancha vaqtda yashil bo'ladi (5-qadam);
   - Laptop0 ulangandan keyin port qancha vaqtda o'chadi (10-qadam).
4. **`3-amaliy_boshlash.pkt` ni qayta oching:** SW1 → CLI → Enter → `Switch>` chiqishi kerak. Agar `SW1>` yoki `Password:` chiqsa — fayl ustidan saqlab yuborilgan, 1-bandni qaytaring.
5. `slaydlar.pdf` ni bir marta varaqlang (15 daqiqa). `tayyorgarlik.md` dan kamida 2–5-bo'limlar (rejimlar, parollar, saqlash) — savollar ko'pincha shularga.

## MB darsidan oldin (14:00 gacha) va tanaffusda (15:10–15:20)

- **14:00 gacha:**
  - Packet Tracer'da `3-amaliy_boshlash.pkt` ni oching va oynani kichraytirib qo'ying (yuklanishi 20–30 soniya).
  - `buyruqlar.txt` Bloknotda ochiq bo'lsin.
  - `yoriqnoma.pdf` chop etilgan yoki ikkinchi ekranda tursin.
- **15:10 da** MB xonasidan chiqing → KT 3-amaliy xonasi (23370) → `slaydlar.pdf` (**KT 3-amaliy**, MB'niki emas) → yozib olishni yoqing.
- So'rovnomalar uchun **Polling → A/B/C/D** shabloni (4 marta kerak bo'ladi).
- Packet Tracer: **Options → Preferences → Font → CLI Font Size** ni kattalashtiring. Talabalar BBB'da kichik oynani o'qiy olishi kerak.
- **Ekran ulashish.** Bugun PT'ga 10 marta o'tasiz, har safar ulashib-to'xtatish (1-amaliydagidek) noqulay.
  - Butun ekranni (**Entire screen**) bir marta ulashing.
  - Slaydlarni o'zingizdagi `slaydlar.pdf` dan to'liq ekranda ko'rsating, PT'ga **Alt+Tab** bilan o'ting.
  - So'rovnomalarda (sl. 9, 14, 23, 31) ulashishni to'xtatib, BBB'dagi slaydni shu raqamga o'tkazing, so'rovnomadan keyin yana ulashing.
- Packet Tracer'da **Options → Preferences → Always Show Port Labels in Logical Workspace** ni yoqing: rasmda port nomlari (Gig0/0, Fa0/1) ko'rinadi.

---

## Vaqt rejasi (60 daqiqa)

| Vaqt | Slayd | Nima qilinadi | Packet Tracer |
|---|---|---|---|
| 0–5 | 1–2 | Kirish, bugungi tarmoq; talabalar topologiyani quradi | fayl ochiq |
| 5–10 | 3–4 | CLI rejimlari, `?`, Tab, qisqartmalar, xato xabarlari | 0-qadam |
| 10–20 | 5–9 | Hostname (chatga), konsol paroli va enable secret (chatga), so'rovnoma 1 | 1–2-qadam |
| 20–27 | 10–14 | Parollarni yashirish, banner, saqlash (chatga), so'rovnoma 2 | 3–4-qadam |
| 27–36 | 15–18 | Router porti (chatga), switch'ga IP — Vlan1 | 5–6-qadam |
| 36–44 | 19–23 | Telnet, boshqa tarmoqdan — default gateway (chatga), so'rovnoma 3 | 7–8-qadam |
| 44–51 | 24–27 | Telnet va SSH farqi, routerda SSH | 9-qadam |
| 51–58 | 28–31 | Port security: begona noutbuk (chatga), tekshirish va tiklash, so'rovnoma 4 | 10-qadam |
| 58–60 | 32–33 | Xatolar jadvali, xulosa va uy vazifasi | — |

So'rovnoma javoblari: sl. 9 — **B**, sl. 14 — **A**, sl. 23 — **D**, sl. 31 — **C**.

---

## 0–5 · Kirish va tarmoq (sl. 1–2)

- **sl. 1:** "2-amaliyda routerni sichqoncha bilan sozladik: Config oynasi, katakchalar. Haqiqiy routerda bunday oyna yo'q — qora ekran va buyruqlar, xolos. Bugun hammasini buyruq bilan qilamiz. Dars oxirida switch sizdan parol so'raydi — o'zingiz qo'ygan parolni." Slayddagi CLI parchasini ko'rsating.
- **sl. 2:** "Tarmoq tanish, 2-amaliydagi. Farqi: kompyuter manzillari boshqa va switch ham manzil oladi (.2)."
- Talabalarga topologiyani hozir qurishni ayting:
  - qurilmalar va kabellar 2-amaliydagidek, PC'larga IP — jadvaldan;
  - 3–4-slaydni gapirayotganimda ham davom eting;
  - 2-amaliy faylini ishlatmang, u yerda router allaqachon sozlangan;
  - router va switch'larning Config oynasiga kirmang.
- Ekraningizda `3-amaliy_boshlash.pkt`. "Router bilan switch orasidagi uchlar qizil. Bu to'g'ri: router porti o'chiq keladi, uni bugun buyruq bilan yoqamiz."

## 5–10 · CLI rejimlari (sl. 3–4) — PT 0-qadam

- **sl. 3 — telefon:**
  - "`>` — qulflangan telefon: soatni ko'rasiz, hech narsani o'zgartira olmaysiz.
  - `enable` — qulfni ochish, belgi `#` bo'ladi.
  - `configure terminal` — Sozlamalar ilovasi: `(config)#`.
  - Uning ichida bo'limlar, masalan Wi-Fi: `interface …` yoki `line …`.
  - `exit` — «Orqaga» tugmasi, `end` — «Bosh ekran»."
- "Qayerda ekaningizni doim taklifnomadagi belgi aytadi. Bugungi xatolarning ko'pi — buyruq boshqa rejimda yozilgani."
- **sl. 4:** jadvalni tez o'qing, keyin Packet Tracer (0-qadam):
  1. SW1 → CLI → Enter;
  2. `?`;
  3. `enable`;
  4. `co?`;
  5. ataylab `shw`. "Kutyapmiz... Switch xato so'zni kompyuter nomi deb o'yladi va izlayapti. Shu kutishga qarshi birinchi buyruqda `no ip domain-lookup` yozamiz."
- Qisqartmalar: "`conf t`, `sh ip int br` — admin'lar shunday yozadi. Lekin birinchi marta to'liq yozing, keyin qisqartirasiz."

## 10–20 · Nom va parollar (sl. 5–9) — PT 1–2-qadam

- **sl. 5 (A):** "Uchta CLI oynasi ochiq, ikkitasida `Switch#`. Qaysi biri SW1?" **Chatga:** "Nom qaysi buyruq bilan beriladi va qaysi rejimda?" Javob: `hostname SW1`, `(config)#` da.
- **sl. 6 (B) → PT 1-qadam.** "Enter bosildi — taklifnoma darhol `SW1(config)#`. Rasm ostidagi SW1 — Display Name, u faqat Packet Tracer uchun. Endi switch o'zini ham SW1 deydi."
- **sl. 7 (A):** "Server xonasiga kirgan begona odam konsol kabelini ulaydi — ikki buyruqda sozlash rejimida." **Chatga:** "Qanday to'xtatamiz?" Kutiladigan javob: parol. Keyin: "Ikkita qulf kerak: biri kirishga, biri `#` ga."
- **sl. 8 (B) → PT 2-qadam:**
  - `line console 0` → `password cisco` → `login` → `exit` → `enable secret class` → `end` → `exit` → Enter.
  - Ekranda: `User Access Verification`, `Password:`.
  - "Parol yozilayotganda ekranda hech narsa chiqmaydi — yulduzcha ham. Bu normal."
  - Kirib bo'lgach: `enable` → `class` → `configure terminal`.
- **So'rovnoma 1 (sl. 9): javob B.** "`login` — «kirishda parol so'ra» degani. Usiz parol yozilgan bo'ladi, lekin so'ralmaydi. Eshikka qulf o'rnatdik-u, kalitni burab qo'ymadik."

## 20–27 · Yashirish va saqlash (sl. 10–14) — PT 3–4-qadam

- **sl. 10 (A):** PT'da `do show running-config` ni ko'rsating.
  - "enable secret — tushunarsiz belgilar. Konsol paroli esa ochiq: `cisco`."
  - "Men hozir BBB'da ekranni ulashib turibman — hammangiz parolimni ko'rdingiz."
  - 10 soniya pauza.
- **sl. 11 (B) → PT 3-qadam:** `service password-encryption`, `banner motd`. Yana `do show running-config`.
  - "Endi `password 7 0822455D0A16`. Bu kuchsiz shifr, internetda bir soniyada ochiladi — faqat yelkadan qarovchidan himoya."
  - "Shuning uchun `#` ga `enable secret` qo'ydik, `enable password` emas."
  - Banner'dagi `#` — matnning boshi va oxiri.
- **sl. 12 (A):** "Tok o'chdi, switch qayta yondi — `Switch>`: nom ham, parollar ham yo'q." **Chatga:** "Sozlamani qayerdan qayerga nusxalash kerak?" Kutiladigan javob: running → startup.
- **sl. 13 (B) → PT 4-qadam:** `copy running-config startup-config` → Enter → `[OK]`. "Word'dagi Ctrl+S. Qisqasi — `write memory` yoki `wr`."
  - `reload` ni ko'rsatmang — switch qayta yuklanishi bir daqiqacha oladi. Slayddagi holatni so'z bilan aytib bering.
- **So'rovnoma 2 (sl. 14): javob A.**
  - "`do` — sozlash rejimidan chiqmasdan `#` dagi buyruqni bajaradi."
  - "Ikkinchi yo'l ham bor: `end`, keyin `show running-config`."
  - "`enable` esa `(config)#` da ishlamaydi."

## 27–36 · Router porti va switch'ga IP (sl. 15–18) — PT 5–6-qadam

- **sl. 15 (A):** `show ip interface brief` → `administratively down`. "2-amaliyda Config oynasida Port Status: On ni bosgan edik. Pastda IOS buyruqlari yozilib borardi." **Chatga:** "Qaysi buyruq portni yoqadi?" Javob: `no shutdown` (avval `ip address`).
- **sl. 16 (B) → PT 5-qadam:**
  - R1 birinchi marta ochilganda `[yes/no]` savoliga — `no`.
  - "`shutdown` — portni o'chirish. `no` har qanday buyruqni bekor qiladi. `no shutdown` — «o'chirishni bekor qil», ya'ni yoq."
  - Oxirida `show ip interface brief` → `up up`, PC0 dan `ping 192.168.10.1`.
- **sl. 17 (A):** PC0 → `ping 192.168.10.2` → `Request timed out`.
  - "Switch ishlayapti: kompyuterlar bir-biriga ping qiladi. Lekin switch'ning o'ziga ulanib bo'lmaydi — unda IP yo'q."
  - "24 ta portdan qaysi biriga IP beramiz?" 10 soniya.
- **sl. 18 (B) → PT 6-qadam:** `interface vlan 1` → `ip address` → `no shutdown`.
  - "Switch portlari — yo'laklar, ularga IP berilmaydi. Vlan1 — switch'ning o'z ofisi eshigi, IP shunga beriladi."
  - PC0 dan yana ping — javob bor (birinchisi timeout bo'lishi mumkin).

## 36–44 · Telnet va default gateway (sl. 19–23) — PT 7–8-qadam

- **sl. 19 (A):** PC0 → `telnet 192.168.10.2` → `Password required, but none set`. "Eshik ochildi-yu, darrov yopildi: masofadan kirish uchun parol qo'yilmagan." 10 soniya.
- **sl. 20 (B) → PT 7-qadam:** `line vty 0 15` → `password cisco` → `login`.
  - PC0 dan Telnet: parol `cisco` → `SW1>` → `enable` → `class` → `SW1#`.
  - "Switch oldiga bormasdan PC0 dan boshqaryapmiz. Katta binoda admin shunday ishlaydi."
- **sl. 21 (A):** PC2 dan `ping 192.168.10.1` bor, `.2` ga yo'q. **Chatga:** "2-amaliyda kompyuterlarga nima yozgan edik — usiz boshqa tarmoqqa chiqib bo'lmasdi?" Javob: Default Gateway.
- **sl. 22 (B) → PT 8-qadam:** `ip default-gateway 192.168.10.1`. PC2 → ping → `TTL=254`. "Javob bitta routerdan o'tdi: 255 dan 1 ayirildi."
- **So'rovnoma 3 (sl. 23): javob D.**
  - "A bo'lsa, o'z tarmog'idan ham ping bo'lmasdi."
  - "B va C — kirish paroli, ping'ga aloqasi yo'q."

## 44–51 · SSH (sl. 24–27) — PT 9-qadam

- **sl. 24:**
  - "Telnet — ochiq xat: parol ham ochiq ketadi. SSH — yopiq konvert."
  - Kafe Wi-Fi misolini ayting.
  - "Shuning uchun bugun Telnet'ni faqat switch'da ko'rdik, routerga — faqat SSH."
- **sl. 25 (A):** PC0 → `ssh -l admin 192.168.10.1` → `% Connection refused by remote host`.
  - "SSH uchun to'rt narsa kerak: nom (bor), domen, shifrlash kaliti, foydalanuvchi."
  - "`-l` — kichik L harfi, login."
  - 10 soniya.
- **sl. 26 (B) → PT 9-qadam.**
  - Kalit yaratilganda nomiga e'tibor qarating: `R1.fstu.uz`. "Shuning uchun nom kerak edi."
  - PC0 dan SSH bilan kiring: `admin` / `cisco123` → `R1>` → `enable` → `class`.
- **sl. 27:** jadvalni tez o'qing. Pastdagi uchta xato — "agar kimdadir chiqsa".

## 51–58 · Port security (sl. 28–31) — PT 10-qadam

- **sl. 28 (A) → PT 10-qadam, 1–2-bandlar:**
  - PC0 kabelini sug'urib, Laptop0 ni Fa0/1 ga ulang. Laptop0 dan ping — javob bor.
  - "Yotoqxonada devordagi rozetkaga o'z routerini ulagan talaba ham shunday."
  - **Chatga:** "Qaysi portga kiramiz va qaysi buyruq bilan boshlaymiz?" Javob: `interface fa0/1` → `switchport mode access` → `switchport port-security`.
  - Laptop0 ni uzib, PC0 ni joyiga qaytaring.
- **sl. 29 (B) → PT 10-qadam, 3–7-bandlar:**
  - buyruqlar;
  - PC0 dan ping — switch MAC manzilni eslab qoladi;
  - `show port-security interface fa0/1` → `Secure-up`;
  - Laptop0 ni ulang va ping qiling → port o'chadi, uch qizil → `Secure-shutdown`.
- **sl. 30:**
  - `show running-config` dagi sticky MAC — "PC0 ning manzili sozlamaga yozib qo'yildi".
  - protect / restrict / shutdown jadvali.
  - Portni qayta yoqish: PC0 ni qayta ulash → `shutdown` → `no shutdown`.
  - "Bankomat kartasi kabi: PIN uch marta xato — karta bloklanadi, faqat bank ochadi."
- **So'rovnoma 4 (sl. 31): javob C.**
  - "D — `protect` rejimi bo'lardi, bizda `shutdown`."
  - "Port o'chsa, PC0 ham ishlamaydi — admin qayta yoqmaguncha."

## 58–60 · Xulosa (sl. 32–33)

- **sl. 32:** "Bu jadval — uy vazifasi uchun. Xato chiqsa, avval shu yerga qarang." 20 soniya.
- **sl. 33:** beshta xulosani o'qing.
- Uy vazifasi: shu tarmoq — o'z jurnal raqami (N) va familiyasi bilan, muddat **payshanba, 17.12, 23:59**. "Familiya — qurilma nomida (`hostname`), skrinshotlarda ko'rinadi."
- Keyingi dars: chorshanba, 16.12, 13:00 — 4-amaliy (VLAN).
- Yozib olishni to'xtating.

## Darsdan keyin (5 daqiqa)

- BBB → yozuv paydo bo'lganini tekshiring (10–20 daqiqadan keyin).
- LMS'da 13-hafta → "13-amaliy mashg'ulot topshirig'i" (cmid 23857) talabalarga ochiq ekanini tekshiring. Matni — `KT/13-dars/topshiriq.txt`, qo'llanma — `KT/13-dars/13-Amaliy.pdf`, batafsil variant va baholash — `topshiriq.md`.
- Chatdagi savollardan javob berilmaganlarini yozib qo'ying — keyingi dars boshida 1 daqiqa.

---

## Vaqt yetmasa

Qisqartiriladi:
- sl. 4 — faqat jadval, PT'da `?` va `shw` siz (1 daqiqa yutasiz);
- sl. 10–11 — PT'siz, faqat slayd (2 daqiqa);
- sl. 19–20 — Telnet faqat slayddan; sl. 21–22 dagi gateway'ni PT'da PC2 dan ping bilan ko'rsating (2 daqiqa);
- sl. 27 — faqat pastdagi xatolar;
- sl. 32 — "uyda o'qing".

Chatga yozdirishni kamaytiring: A slaydda 10 soniya pauza, keyin B.

Qoldiriladi: sl. 3, 7–8, 12–13, 15–16, 25–26, 28–30, 33. Port security (sl. 28–30) — darsning eng ko'rgazmali joyi, uni qisqartirmang: kerak bo'lsa SSH'ni (sl. 24, 27) qisqartiring.

30 daqiqalik variant: sl. 1–3 → 5–8 → 12–13 → 15–18 → 25–26 → 28–29 → 33.

## Tipik xatolar va tuzatish

| Talaba aytadi | Sabab | Nima qilish kerak |
|---|---|---|
| "`% Invalid input detected`" | Buyruq boshqa rejimda yoki xato yozilgan | Taklifnomaga qarang: `hostname`, `enable secret` — `(config)#` da; `ip address` — `(config-if)#` da; `show` — `#` da (yoki `do show`) |
| "Hostname yozdim — xato" | `Switch#` da yozilgan, `configure terminal` yo'q | `conf t`, keyin `hostname` |
| "Parol so'ramayapti" | `login` yozilmagan yoki hali tizimdan chiqilmagan | `line console 0` → `login`; tekshirish: `end` → `exit` → Enter |
| "Parolni unutdim, kira olmayapman" | Parol boshqa yozilgan (katta-kichik harf farq qiladi) | Eng tez yo'li: qurilmani o'chirib (Delete), yangisini qo'yish va kabellarni qayta ulash |
| "`show running-config` ishlamayapti" | `(config)#` da yozilgan | `do show running-config` yoki `end` |
| "Router porti qizil" | `no shutdown` yo'q yoki sozlangan port kabel ulangan port emas | `show ip interface brief`; kabel qaysi portda — Options → Preferences → Always Show Port Labels |
| "Switch'ga ping yo'q" | `interface vlan 1` da IP yo'q yoki `no shutdown` yo'q | `show ip interface brief` → Vlan1 qatori |
| "Telnet: `Password required, but none set`" | `line vty` da parol yo'q | `line vty 0 15` → `password` → `login` |
| "Telnet'dan kirdim, `enable` da `% No password set.`" | `enable secret` yo'q | `enable secret class` |
| "PC2 dan switch'ga ping yo'q, PC0 dan bor" | `ip default-gateway` yo'q | `ip default-gateway 192.168.10.1` |
| "SSH: `% Connection refused`" | domen, kalit yoki `transport input ssh` yo'q, yoki boshqa manzilga | `show ip ssh` → `SSH Enabled - version 2.0` chiqishi kerak |
| "SSH: `% Login invalid`" | foydalanuvchi nomi yoki parol xato | `ssh -l admin …`, parol `cisco123` |
| "`Command rejected: … dynamic port`" | `switchport mode access` yo'q | avval `switchport mode access` |
| "Noutbuk ulandi, port o'chmadi" | PC0 dan ping qilinmagan (MAC eslab qolinmagan) yoki noutbuk hali ping qilmagan | `show port-security interface fa0/1` → `Sticky MAC Addresses : 1` bo'lishi kerak; noutbukdan ping |
| "Port qayta yoqilmayapti" | Noutbuk hali ulangan | Avval noutbukni uzing, PC0 ni ulang, keyin `shutdown` → `no shutdown` |

**B reja.**
- Biror qadam ishlamasa va 1 daqiqada topilmasa, `3-amaliy_tayyor.pkt` ni oching: hammasi sozlangan, kerakli joyni `show` bilan ko'rsatasiz.
- Packet Tracer umuman ochilmasa, faqat slaydlar bilan o'ting: har B slaydda buyruq ham, natija ham bor.

## Manzillar va parollar (yoningizda tursin)

| Qurilma | Manzil | Gateway | Kirish |
|---|---|---|---|
| R1 G0/0 | 192.168.10.1 /26 | — | konsol `cisco` · enable `class` · SSH `admin` / `cisco123` |
| R1 G0/1 | 192.168.10.65 /26 | — | |
| SW1 Vlan1 | 192.168.10.2 /26 | 192.168.10.1 | konsol va Telnet `cisco` · enable `class` |
| PC0 · PC1 | .10 · .11 | 192.168.10.1 | |
| PC2 | .74 | 192.168.10.65 | |
| Laptop0 (begona) | .20 | 192.168.10.1 | |

Maska — `255.255.255.192`. Domen — `fstu.uz`.

## Nazariya: `tayyorgarlik.md` qaysi slaydlarga

| Bo'lim | Slaydlar |
|---|---|
| 1. Bugungi dars nima haqida | butun dars |
| 2. CLI va rejimlar | 3–4 |
| 3. Nom, konsol paroli va enable secret | 5–9 |
| 4. Parollarni yashirish va banner | 10–11 |
| 5. running-config va startup-config | 12–14 |
| 6. Router interfeyslari | 15–16 |
| 7. Switch'ga IP: Vlan1 va default gateway | 17–18, 21–23 |
| 8. Telnet | 19–20 |
| 9. SSH | 24–27 |
| 10. Port security | 28–31 |
| 11. Uy vazifasini tekshirish | darsdan keyin |

## Manbalar

- `KT/4-dars/5-amaliy mashgulot` — switch CLI va dastlabki sozlash (eski topshiriq).
- `KT/8-dars/11-amaliy mashgulot` — router CLI, interfeyslar.
- `KT/9-dars/12-amaliy mashgulot` va `13-amaliy mashgulot` — Telnet va SSH.
- `KT/13-dars/19-amaliy mashgulot` — port security.
