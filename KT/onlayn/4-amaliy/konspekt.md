# KT 4-amaliy — VLAN, trunk va VLAN'lar orasida marshrutlash

**Qachon:** chorshanba, 16.12.2026, 13:00–14:00 (Toshkent vaqti) · BBB: https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23371 (kurs 22)
**Guruhlar:** D8-25 AX, D6-25 DI, D4-25 KI, D2-25 SI, D1-25 ATT, D1A-25 ATT, 2OTD2A-25 SI, 2OTD8A-25 AX, D4A-25 KI
**Materiallar (shu papkada):** `slaydlar.pdf` (26 ta, BBB'ga yuklanadi), `slaydlar.pptx` (tahrirlash uchun), `packet-tracer.md` (namoyish qadam-baqadam: nimani bosasiz, nima yozasiz, ekranda nima chiqadi, shu payt nima deysiz), `buyruqlar.txt` (hamma buyruqlar bloklarda — nusxalab CLI'ga Paste qilish uchun), `yoriqnoma.pdf` (dars paytida yoningizda), `topshiriq.md` (uy vazifasi), `tayyorgarlik.md` (nazariya, o'zingiz uchun).
**Dasturdan:** A7 — VLAN'larni loyihalash va sozlash; A8 — VLAN'lar orasida marshrutlash (Inter-VLAN routing).

## 3-amaliydan davomi

- **Qurilmalar o'sha:** 2911 router, ikkita 2960 switch, to'rtta PC. Ikki farq bor:
  - router endi bitta kabel bilan ulangan (3-amaliyda ikkita edi);
  - switch'lar bir-biriga ulangan — **Copper Cross-Over** kabel bilan.
- **Tarmoqlar:** xodimlar — 192.168.10.0/24, talabalar — 192.168.20.0/24. Uchinchi raqam VLAN raqami bilan bir xil, shuning uchun eslab qolish oson.
- **Bugun parol yo'q.** 3-amaliydagi parollar bu darsda faqat vaqt oladi.
- **Har muammo ikki slaydda (A va B)**, 3-amaliydagidek. Har B slayddan keyin — Packet Tracer. Slaydlardagi xabarlar Packet Tracer 9.0 dagi matnlar bilan solishtirilgan. `time<1ms` va `0 ms` sizda boshqacha bo'lishi mumkin.

Dars oxirida talaba uchta narsani qila olsin:
1. Switch'da VLAN yaratadi, nom beradi, portlarni VLAN'ga biriktiradi va `show vlan brief` bilan tekshiradi. IP manzilni o'zgartirish VLAN'dan o'tkazmasligini tushuntira oladi.
2. Ikki switch orasida trunk sozlaydi va 802.1Q yorlig'i nima uchun kerakligini aytadi.
3. Routerda sub-interfeyslar ochadi (router-on-a-stick) va VLAN'lar orasidagi aloqani `ping` va `tracert` bilan tekshiradi.

Eng muhim joylar:

| Mavzu | Slayd |
|---|---|
| Talabaning hiylasi | 4 |
| VLAN yaratish | 6–7 |
| Portlarni biriktirish | 8–9 |
| Trunk va 802.1Q | 12–14 |
| Sub-interfeyslar | 17–18 |
| Routerga qaragan trunk | 19–20 |

Packet Tracer faylini darsdan 15 daqiqa oldin ochib qo'ying: u 20–30 soniyada yuklanadi.

---

## A va B slaydlar bilan qanday ishlanadi

1. **A slayd.** Sarlavhadagi muammoni o'qing, holatga ishora qiling: "Mana hozir shunday." Keyin "Kerakli natija": "Mana shunday bo'lishi kerak. Qanday buyruq yozamiz?"
2. **Kuting.** Chatga yozdiriladigan joylar 6 ta (rejada "chatga"): sl. 4, 6, 8, 12, 17, 19. Ularda 30–40 soniya kuting. Vaqt kam bo'lsa, 10 soniya jim turing va B'ga o'ting.
3. **B slayd.** Buyruqlarni qatorma-qator o'qing, taklifnomadagi belgiga e'tibor qarating: "Qarang, `(config-vlan)#` — VLAN ichida turibmiz." Chatdagi birinchi to'g'ri javob egasini ismi bilan ayting.
4. **Packet Tracer.** Shu buyruqlarni yozing (`packet-tracer.md`, rejadagi qadam).
   - SW1 da (2–3-qadam) qo'lda, sekin yozing: bugungi yangi buyruqlar shular.
   - SW2 da (4-qadam) `buyruqlar.txt` dan nusxalab, CLI oynasi pastidagi **Paste** tugmasi bilan qo'ying: buyruqlar SW1 dagi bilan bir xil.
   - Routerda (6-qadam) yana qo'lda: sub-interfeys — bugungi ikkinchi yangi narsa.

---

## Bugun kechqurun (darsdan oldin)

1. **Boshlang'ich fayl** (15 daqiqa): `packet-tracer.md` → "Kechqurun: boshlang'ich fayl". Natija — `4-amaliy_boshlash.pkt`:
   - qurilmalar va kabellar bor (switch'lar orasida Cross-Over), kompyuterlarga IP va gateway berilgan;
   - router va switch'lar toza, router bilan SW1 orasidagi uchlar qizil.
2. **Bir marta to'liq bajaring** (25–30 daqiqa): `packet-tracer.md` dagi 0–7-qadam.
   - Oxirida **Save As** → `4-amaliy_tayyor.pkt` (B reja shu).
   - Ekrandagi natijani slayddagi bilan solishtiring.
3. Uchta narsaga alohida qarang — darsda kutilmagan bo'lmasin:
   - trunk yoqilgandan keyin PC0 → PC2 ping qancha vaqtda ishlay boshlaydi (5-qadam);
   - router sozlangach, SW1 G0/1 trunk bo'lmaguncha gateway'ga ping yo'qligi (6-qadam oxiri). 19-slaydning savoli shunga qurilgan. Ping ishlab ketsa, G0/1 ni oldinroq trunk qilib qo'ygansiz;
   - `tracert` qatorlari qanday chiqishi (7-qadam).
4. **`4-amaliy_boshlash.pkt` ni qayta oching:** SW1 → CLI → Enter → `Switch>` chiqishi kerak. `SW1>` chiqsa — fayl ustidan saqlab yuborilgan, 1-bandni qaytaring.
5. `slaydlar.pdf` ni bir marta varaqlang (15 daqiqa). `tayyorgarlik.md` dan kamida 2–5-bo'limlarni o'qing (broadcast, VLAN, access port, trunk) — savollar ko'pincha shularga bo'ladi.

## Darsdan oldin (12:40–13:00)

- Packet Tracer'da `4-amaliy_boshlash.pkt` ni oching.
- `buyruqlar.txt` Bloknotda ochiq bo'lsin. `yoriqnoma.pdf` chop etilgan yoki ikkinchi ekranda tursin.
- **12:55 da** BBB xonasi (23371) → `slaydlar.pdf` (**KT 4-amaliy**) → yozib olishni yoqing.
- So'rovnomalar uchun **Polling → A/B/C/D** shabloni (4 marta kerak bo'ladi).
- Packet Tracer → **Options → Preferences**:
  - **Font → CLI Font Size** ni kattalashtiring: talabalar BBB'da kichik oynani o'qiy olishi kerak;
  - **Always Show Port Labels in Logical Workspace** ni yoqing: rasmda port nomlari (Gig0/1, Fa0/1) ko'rinadi.
- **Ekran ulashish** — 3-amaliydagidek:
  - butun ekranni (**Entire screen**) bir marta ulashing;
  - slaydlarni o'zingizdagi `slaydlar.pdf` dan to'liq ekranda ko'rsating, PT'ga **Alt+Tab** bilan o'ting;
  - so'rovnomalarda (sl. 10, 15, 22, 25) ulashishni to'xtatib, BBB'dagi slaydni shu raqamga o'tkazing, so'rovnomadan keyin yana ulashing.

---

## Vaqt rejasi (60 daqiqa)

| Vaqt | Slayd | Nima qilinadi | Packet Tracer |
|---|---|---|---|
| 0–4 | 1–2 | Kirish, bugungi tarmoq; talabalar topologiyani quradi | fayl ochiq |
| 4–12 | 3–5 | Broadcast (to'yxona), talabaning hiylasi (chatga), VLAN — Telegram guruhlari | 0–1-qadam |
| 12–22 | 6–10 | VLAN yaratish (chatga), portlarni biriktirish (chatga), so'rovnoma 1 | 2–3-qadam |
| 22–32 | 11–15 | SW2, trunk (chatga), 802.1Q yorlig'i, so'rovnoma 2 | 4–5-qadam |
| 32–41 | 16–18 | VLAN'lar orasida uch yo'l; routerda sub-interfeyslar (chatga) | 6-qadam |
| 41–50 | 19–22 | Routerga qaragan trunk (chatga), ping va tracert, paketning yo'li, so'rovnoma 3 | 7-qadam |
| 50–57 | 23–25 | Xatolar, buyruqlar bir sahifada, so'rovnoma 4 | 8-qadam — vaqt bo'lsa |
| 57–60 | 26 | Xulosa va uy vazifasi | — |

So'rovnoma javoblari: sl. 10 — **B**, sl. 15 — **C**, sl. 22 — **A**, sl. 25 — **D**.

---

## 0–4 · Kirish va tarmoq (sl. 1–2)

- **sl. 1:** "3-amaliyda switch va routerni buyruq bilan sozladik. Bugun bitta switch'ni ichidan bo'lamiz: xodimlar alohida, talabalar alohida. Dars oxirida ular baribir gaplasha oladi — lekin faqat router orqali." O'ngdagi CLI parchasini ko'rsating: "Mana shu natijaga chiqamiz."
- **sl. 2:** "Fakultet binosi, ikki qavat. Har qavatda bitta switch, har switch'da bitta dekanat xodimi va bitta talaba kompyuteri."
- Talabalarga topologiyani hozir qurishni ayting:
  - 2911, ikkita 2960, to'rtta PC — rasmdagidek; switch'lar orasida **Copper Cross-Over** (uzuq chiziq);
  - PC'larga IP va gateway — jadvaldan;
  - 3–5-slaydni gapirayotganimda ham davom eting;
  - router va switch'larning Config oynasiga kirmang.
- Ekraningizda `4-amaliy_boshlash.pkt`. "Router bilan SW1 orasidagi uchlar qizil. Bu to'g'ri: router porti o'chiq keladi, uni bugun yoqamiz."

## 4–12 · Bitta «zal», hiyla va VLAN g'oyasi (sl. 3–5) — PT 0–1-qadam

- **sl. 3 — to'yxona:**
  - "To'yda mikrofonda e'lon qilishadi: «Oq Malibu egasi, mashinangizni olib qo'ying!» Zaldagi 400 kishi eshitadi, kerakli odam bitta."
  - "Kompyuter ham shunday qiladi. PC0 PC2 ga birinchi marta yozishdan oldin butun zalga «192.168.10.12 kimda?» deb so'raydi — bu ARP. 1-amaliyda Simulation'da ko'rgan edik: konvert hamma kompyuterga borgan."
  - "Bir-biriga ulangan switch'lar — bitta zal. Unda talabaning kompyuteri ham, dekanat ham bor."
- **PT 0-qadam:** PC0 → `ping 192.168.10.12` → javob bor. Vaqt bo'lsa (2 daqiqa), Simulation'da ARP konverti PC1 va PC3 ga ham borishini ko'rsating.
- **sl. 4 → PT 1-qadam:**
  - PC1 → `ping 192.168.10.10` → `Request timed out.` "Talaba boshqa tarmoqda, yetolmaydi."
  - IP Configuration → `192.168.10.50` → yana ping → `Reply`. "IP manzil — kompyuterdagi yozuv, xolos. Talaba 10 soniyada dekanat tarmog'iga «ko'chib o'tdi»."
  - **Chatga:** "Talabani qanday to'xtatamiz?" Javoblar har xil bo'ladi: parol, IP'ni taqiqlash, alohida switch. "Alohida switch — to'g'ri fikr. Lekin har bo'limga alohida switch va alohida kabel — qimmat. Bitta switch'ni ichidan bo'lamiz."
  - PC1 ni **shu holatda qoldiring** — 9-slaydda yana sinaymiz.
- **sl. 5 — Telegram:**
  - "Telefon bitta — guruhlar ko'p. «Dekanat xodimlari» guruhidagi xabarni «Talabalar» guruhi ko'rmaydi. VLAN — switch ichidagi shunday guruhlar."
  - "Har VLAN — o'z tarmog'i: VLAN 10 — 192.168.10.0, VLAN 20 — 192.168.20.0. Raqamlarni bir xil qilib olsak, adashmaymiz."
  - "VLAN 1 — standart: hamma port dastlab shu yerda."

## 12–22 · VLAN yaratish va portlar (sl. 6–10) — PT 2–3-qadam

- **sl. 6 (A):** `show vlan brief` — hamma port VLAN 1 da. **Chatga:** "VLAN qaysi rejimda yaratiladi: `Switch#` dami yoki `Switch(config)#` da?" Javob: `(config)#` da, buyruq `vlan 10`.
- **sl. 7 (B) → PT 2-qadam**, qo'lda va sekin:
  - `vlan 10` dan keyin taklifnoma `(config-vlan)#` bo'ladi: "VLAN ichidamiz". `name XODIMLAR` — nomda bo'sh joy bo'lmasin.
  - `do show vlan brief`: "VLAN'lar bor, lekin bo'sh — portlar hali VLAN 1 da."
  - "1002–1005 — eski texnologiyalar (FDDI, Token Ring) uchun zaxira. Ularga tegmaymiz."
- **sl. 8 (A):** "VLAN'lar bor, talaba esa hali ham dekanatga yetyapti." **Chatga:** "3-amaliyda port security'dan oldin portga qaysi buyruqni yozgan edik?" Javob: `switchport mode access`. "Endi yoniga bitta qator qo'shamiz: qaysi VLAN."
- **sl. 9 (B) → PT 3-qadam:**
  - `interface fa0/1` → `switchport mode access` → `switchport access vlan 10`; `fa0/2` da — `vlan 20`; `end` → `show vlan brief`: Fa0/1 — VLAN 10, Fa0/2 — VLAN 20.
  - "`mode access` — port faqat bitta VLAN'niki. `access vlan 10` — qaysi biriniki."
  - Sinov: PC1 (hali `192.168.10.50`) → `ping 192.168.10.10` → `Request timed out.` "Xuddi o'sha hiyla — endi ishlamaydi. IP'ga nima yozmasin, port VLAN 20 da."
  - PC1 ga o'z manzilini qaytaring: `192.168.20.11`.
- **So'rovnoma 1 (sl. 10): javob B.**
  - "A — VLAN'siz shunday edi, 4-slaydda ko'rdik."
  - "C — port security bo'lardi (3-amaliy), bugun u yo'q."

## 22–32 · SW2 va trunk (sl. 11–15) — PT 4–5-qadam

- **sl. 11 → PT 4-qadam:** "VLAN'lar har switch'da alohida yaratiladi. SW1 dagilar SW2 ga o'zi o'tmaydi." SW2 blokini `buyruqlar.txt` dan nusxalab **Paste** qiling, oxirida `show vlan brief`.
  - PC0 → `ping 192.168.10.12` → `Request timed out.` "Ikkala switch'da VLAN 10 bor. PC0 ham, PC2 ham VLAN 10 da. Nega bir-birini ko'rmayapti?" Chatdan javob kuting — keyingi slayd.
- **sl. 12 (A):** **Chatga:** "Switch'lar orasidagi kabel qaysi VLAN'da?" Javob: VLAN 1 da, chunki G0/2 hech qayerga biriktirilmagan. "Access port faqat bitta VLAN'ni tashiydi. Ikki VLAN uchun ikki kabelmi? 20 VLAN — 20 kabel?"
- **sl. 13 (B) → PT 5-qadam:**
  - SW1 G0/2 va SW2 G0/1 da `switchport mode trunk`. Uchlar to'q sariq bo'lsa — **Fast Forward Time**.
  - PC0 → `ping 192.168.10.12` → javob bor. PC1 → `ping 192.168.20.13` → javob bor.
  - `show interfaces trunk`: `Gig0/2 on 802.1q trunking 1`, pastda `1,10,20`. "Bitta kabel — uchta VLAN."
  - "SW1 da yozishingiz bilan SW2 ning porti ham o'zi trunk bo'lib oladi — switch'lar o'zaro kelishadi (DTP). Biz baribir ikkala uchini yozamiz: router bunday kelishmaydi, 19-slaydda ko'ramiz."
  - Kimdir so'rasa: "Gig0/2 `show vlan brief` dan yo'qoldi — xato emas. Trunk port u yerda ko'rsatilmaydi."
- **sl. 14 — aeroport:**
  - "Bitta lentada har xil reys chamadonlari ketadi. Har biriga reys raqami yozilgan yorliq ilingan. Trunk — lenta, 802.1Q — yorliq."
  - "Kompyuter yorliqdan bexabar. Switch kadrni trunk'ga chiqarishda yorliq qo'shadi, access portga berishda olib tashlaydi."
  - Native VLAN — bitta jumla yetadi: "Yorliqsiz kelgan kadr VLAN 1 niki hisoblanadi. Ikkala uchida bir xil bo'lsin; bugun uni o'zgartirmaymiz."
- **So'rovnoma 2 (sl. 15): javob C.** "B — access portda shunday: port qaysi VLAN'da bo'lsa, kadr o'shaniki. Trunk portda esa VLAN bir nechta — yorliqqa qaraladi."

## 32–41 · VLAN'lar orasida: router (sl. 16–18) — PT 6-qadam

- **sl. 16:**
  - "Ajratdik. Endi xodim talabalar sinfidagi printerga chop eta olmaydi, talaba dekanat saytiga kira olmaydi. Kerakli aloqani router o'tkazadi. Kimni o'tkazishni ham u hal qiladi — 6-amaliyda ACL bilan."
  - Uch yo'l: har VLAN'ga alohida port (20 VLAN — 20 kabel); router-on-a-stick — bugun shuni qilamiz; L3 switch — katta tarmoqlarda.
  - "Ikki SIM-kartali telefon: telefon bitta, raqam ikkita. Router porti bitta — sub-interfeys ikkita."
- **sl. 17 (A):** PC0 → `ping 192.168.20.11` → `Request timed out.` **Chatga:** "Router portiga nechta IP manzil kerak?" Javob: ikkita — har VLAN'ning gateway'i, `.10.1` va `.20.1`. "Port esa bitta. Qanday qilamiz?"
- **sl. 18 (B) → PT 6-qadam**, qo'lda:
  - R1 → CLI → `[yes/no]` savoliga `no` → `enable` → `configure terminal` → blok.
  - `interface g0/0.10` → taklifnoma `(config-subif)#`. "Nuqtadan keyingi raqam — tartib raqami. Qulay bo'lishi uchun VLAN raqamini yozamiz."
  - "Tartib muhim: avval `encapsulation dot1Q 10` — «bu sub-interfeys VLAN 10 yorlig'ini oladi», keyin `ip address`." Vaqt bo'lsa, ataylab teskari yozib, xatoni ko'rsating (`packet-tracer.md`, 6-qadam oxiri).
  - `no shutdown` — faqat G0/0 ga. `show ip interface brief`: `G0/0.10` va `G0/0.20` — `up up`.
  - PC0 → `ping 192.168.10.1` (o'z gateway'i) → `Request timed out.` "Router tayyor, lekin ping yo'q. Nega?"

## 41–50 · Routerga qaragan trunk va paketning yo'li (sl. 19–22) — PT 7-qadam

- **sl. 19 (A):** **Chatga:** "Qaysi port hali tayyor emas?" Javob: SW1 G0/1 — u access, VLAN 1 da. "Router yorliqli kadr yuboryapti, switch'ning porti esa yorliqli kadrni qabul qilmaydi — tashlab yuboradi."
- **sl. 20 (B) → PT 7-qadam:**
  - SW1 G0/1 → `switchport mode trunk`. "Router DTP'ni bilmaydi. Switch tomonida trunk'ni albatta qo'lda yozamiz."
  - PC0 → `ping 192.168.10.1` → javob bor.
  - PC0 → `ping 192.168.20.11` → `TTL=127`. "Kompyuter paketni 128 bilan yuboradi, router bittasini ayirdi. Demak, paket bitta routerdan o'tdi."
  - `tracert 192.168.20.11`: "1-qadam — gateway, ya'ni R1. 2-qadam — PC1."
  - PC0 → `ping 192.168.20.13` (PC3, 2-qavat) — ikki trunk va router orqali.
- **sl. 21:** yo'lni raqamlar bo'yicha o'qing:
  1. PC0 dan SW1 ga — yorliqsiz;
  2. SW1 dan routerga — VLAN 10 yorlig'i bilan;
  3. router marshrut jadvaliga qaraydi;
  4. routerdan SW1 ga — VLAN 20 yorlig'i bilan;
  5. SW1 dan PC1 ga — yorliqsiz.

  "Kabel bitta, paket undan ikki marta o'tadi. Nomi shundan: tayoqdagi router." R1 → `show ip route`: ikkala tarmoq `C` bilan — "bevosita ulangan".
- **So'rovnoma 3 (sl. 22): javob A.** "Gateway faqat boshqa tarmoqqa chiqishda kerak. PC3 PC1 ga yozganda gateway'ga qaramaydi — ular bitta tarmoqda."

## 50–57 · Xatolar va buyruqlar (sl. 23–25)

- **sl. 23:** "Uyda xato chiqsa, avval shu jadvalga qarang." Uchta qatorni ovoz chiqarib o'qing: `encapsulation` va `ip address` tartibi; `no shutdown` G0/0 da; routerga qaragan port trunk emas.
- **sl. 24:** "Bu sahifani saqlab qo'ying — uy vazifasidagi hamma buyruq shu yerda." 10 soniya.
- **So'rovnoma 4 (sl. 25): javob D.** "Trunk'larga hech narsa qo'shish shart emas — ular hamma VLAN'ni o'tkazadi. Uy vazifasida aynan shu bor."
- Vaqt ortsa — **PT 8-qadam:** Simulation'da yorliqni ko'rsating (3 daqiqa).

## 57–60 · Xulosa (sl. 26)

- Beshta xulosani o'qing.
- Uy vazifasi: shu tarmoq + uchinchi VLAN (mehmonlar), o'z jurnal raqami (N) va familiyasi bilan. Muddat — **juma, 18.12, 23:59**. "VLAN raqamlari va manzillar — jurnal raqamingizdan. Familiya — qurilma nomida, har skrinshotda ko'rinadi."
- Keyingi dars: juma, 18.12, 15:20 — 5-amaliy (statik va dinamik marshrutlash).
- Yozib olishni to'xtating.

## Darsdan keyin (5 daqiqa)

- BBB → yozuv paydo bo'lganini tekshiring (10–20 daqiqadan keyin).
- LMS'da uy vazifasi talabalarga ochiq ekanini tekshiring. Batafsil variant va baholash — `topshiriq.md`.
- Chatdagi javob berilmagan savollarni yozib qo'ying — keyingi dars boshida 1 daqiqa.

---

## Vaqt yetmasa

Qisqartiriladi:
- sl. 3 — ARP Simulation'siz, faqat slayd (2 daqiqa);
- sl. 11 — SW2 faqat Paste bilan, `show vlan brief` siz (1 daqiqa);
- sl. 14 — native VLAN'siz, faqat bagaj lentasi (1 daqiqa);
- sl. 16 — faqat 2-yo'l (router-on-a-stick) va SIM-karta (1 daqiqa);
- sl. 21 — `show ip route` siz;
- sl. 23–24 — "uyda o'qing".

Chatga yozdirishni kamaytiring: A slaydda 10 soniya pauza, keyin B.

Qoldiriladi: sl. 4, 6–9, 12–13, 17–20, 26. Hiyla (sl. 4 va 9) — darsning eng ko'rgazmali joyi: VLAN nima uchun kerakligini talaba aynan shu yerda tushunadi.

30 daqiqalik variant: sl. 2 → 4 → 6–9 → 11 (Paste, izohsiz) → 12–13 → 17–20 → 26.

## Tipik xatolar va tuzatish

| Talaba aytadi | Sabab | Nima qilish kerak |
|---|---|---|
| "`% Invalid input detected`" | Buyruq boshqa rejimda yoki xato yozilgan | Taklifnomaga qarang: `vlan` — `(config)#` da; `switchport` — `(config-if)#` da; `encapsulation` — `(config-subif)#` da; `show` — `#` da (yoki `do show`) |
| "`vlan 10` yozdim — xato chiqdi" | `Switch#` da yozilgan, `configure terminal` yo'q | `conf t`, keyin `vlan 10` |
| "`% Access VLAN does not exist. Creating vlan 30`" | Yaratilmagan VLAN raqami yozilgan | Switch VLAN'ni o'zi (nomsiz) yaratdi. Raqam xato bo'lsa: `switchport access vlan 10`, keyin `no vlan 30` |
| "Port VLAN'ga o'tmadi" | Buyruq boshqa portda yozilgan | `show vlan brief`; kabel qaysi portda — Port Labels |
| "Switch'lar orasidagi uchlar qizil" | Straight-Through kabel ishlatilgan bo'lishi mumkin | Copper Cross-Over bilan almashtiring |
| "Bir switch ichida ping bor, ikkinchi qavatga yo'q" | Switch'lar orasida trunk yo'q yoki SW2 da VLAN yo'q | Ikkala switch'da `show interfaces trunk` va `show vlan brief` |
| "Trunk'dan keyin `show vlan brief` da Gig0/2 yo'q" | Trunk port u yerda ko'rsatilmaydi | Normal — `show interfaces trunk` |
| "`% Configuring IP routing on a LAN subinterface…`" | `ip address` `encapsulation` dan oldin yozilgan | Avval `encapsulation dot1Q 10`, keyin `ip address` |
| "`…same VID (10) is not permitted`" | Ikki sub-interfeysga bir xil VLAN berilgan | `.20` ichida `encapsulation dot1Q 20` |
| "Sub-interfeyslar `down`, R1 uchi qizil" | G0/0 da `no shutdown` yo'q | `interface g0/0` → `no shutdown` |
| "Routerda hammasi `up`, gateway'ga ping yo'q" | SW1 G0/1 trunk emas | SW1 → `interface g0/1` → `switchport mode trunk` |
| "O'z VLAN'iga ping bor, boshqasiga yo'q" | Kompyuterda gateway yo'q yoki xato | IP Configuration → gateway: `.10.1` yoki `.20.1` |
| "Birinchi ping `Request timed out`" | Kompyuter avval ARP bilan manzil so'raydi | Normal, yana bir marta ping |

**B reja.**
- Biror qadam ishlamasa va 1 daqiqada topilmasa, `4-amaliy_tayyor.pkt` ni oching: hammasi sozlangan, kerakli joyni `show` bilan ko'rsatasiz.
- Packet Tracer umuman ochilmasa, faqat slaydlar bilan o'ting: har B slaydda buyruq ham, natija ham bor.

## Manzillar (yoningizda tursin)

| Qurilma | Port | VLAN | Manzil | Gateway |
|---|---|---|---|---|
| R1 | G0/0 → SW1 G0/1 (trunk) | — | IP yo'q, faqat `no shutdown` | — |
| R1 | G0/0.10 | 10 | 192.168.10.1 | — |
| R1 | G0/0.20 | 20 | 192.168.20.1 | — |
| SW1 | G0/2 → SW2 G0/1 (trunk, Cross-Over) | — | — | — |
| PC0 | SW1 Fa0/1 | 10 XODIMLAR | 192.168.10.10 | 192.168.10.1 |
| PC1 | SW1 Fa0/2 | 20 TALABALAR | 192.168.20.11 | 192.168.20.1 |
| PC2 | SW2 Fa0/1 | 10 XODIMLAR | 192.168.10.12 | 192.168.10.1 |
| PC3 | SW2 Fa0/2 | 20 TALABALAR | 192.168.20.13 | 192.168.20.1 |

Maska — `255.255.255.0`. Parol yo'q. Hiyla uchun PC1 manzili — `192.168.10.50`.

## Nazariya: `tayyorgarlik.md` qaysi slaydlarga

| Bo'lim | Slaydlar |
|---|---|
| 1. Bugungi dars nima haqida | butun dars |
| 2. Broadcast domen: bitta «zal» | 3–4 |
| 3. VLAN nima | 5 |
| 4. VLAN yaratish va access portlar | 6–10 |
| 5. Trunk va 802.1Q | 11–15 |
| 6. VLAN'lar orasida: uch yo'l | 16 |
| 7. Router-on-a-stick: sub-interfeyslar | 17–18 |
| 8. Routerga qaragan trunk va paketning yo'li | 19–22 |
| 9. Ko'p uchraydigan xatolar | 23–25 |
| 10. Uy vazifasini tekshirish | darsdan keyin |

## Manbalar

- `KT/5-dars/7-amaliy mashgulot` — VLAN va trunk (eski topshiriq, skrinshotlari bilan).
- VLAN'lar orasida marshrutlash (A8) uchun LMS'da alohida fayl yo'q — router-on-a-stick qismi shu dars uchun yozildi.
- Packet Tracer 9.0.1 ma'lumotnomasi (CLI_switchIOS, CLI_routerIOS15) va dastur matnlari — slayddagi xabarlar shulardan olingan.
