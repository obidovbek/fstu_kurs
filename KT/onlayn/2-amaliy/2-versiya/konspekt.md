# KT 2-amaliy, 2-versiya — IP manzil, mask va gateway: oddiydan murakkabga

**Qachon:** chorshanba, 16.12.2026 (kurs 22). Jadvalda shu kuni 13:00 da 4-amaliy turibdi (BBB https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23371). Shu vaqtda o'tsangiz, 4-amaliy keyingi darsga suriladi.
**Guruhlar:** D8-25 AX, D6-25 DI, D4-25 KI, D2-25 SI, D1-25 ATT, D1A-25 ATT, 2OTD2A-25 SI, 2OTD8A-25 AX, D4A-25 KI
**Materiallar (shu papkada):**
- `slaydlar.pdf` — 39 ta, BBB'ga yuklanadi;
- `slaydlar.pptx` — tahrirlash uchun;
- `yoriqnoma.pdf` — dars paytida yoningizda tursin; 2-betida topshiriq kaliti bor;
- `topshiriq.md` — uy vazifasi;
- `mask_animatsiya.html` — brauzerda ochiladi, ekranni ulashib ko'rsatasiz.

Nazariya kerak bo'lsa: `../tayyorgarlik.md` (1-versiya uchun yozilgan; qaysi bo'limi qaysi slaydga mos kelishi pastda ko'rsatilgan).

## 1-versiyadan farqi

1-versiya ikkilik sanoqdan boshlangan (32 bit, 11000000, 2ⁿ − 2) edi va talabalar tushunmadi. Bu versiyada esa:
- **Ikkilik sanoq umuman yo'q.** IP manzil — ko'cha va uy. Mask — trafaret: qaysi sonlar bir xil bo'lishi kerakligini ko'rsatadi. Oxirgi son uchun bitta qoida yetadi: **256 − son = quti hajmi**. Prefiks esa 128 + 64 + 32 + 16 kabi yig'indi orqali tushuntiriladi (/28 = 8 + 8 + 8 + 4).
- **6 ta daraja.** 1 router va /24 dan boshlanib, VLSM bilan tugaydi. Har bir daraja oldingisining ustiga quriladi, sakrash yo'q.
- **Har bir misol ikki slayddan iborat** (MB 3-amaliy 2-versiyasidagidek). A slaydda sxema va jadval bor, topilishi kerak bo'lgan joylar sariq rangda va **?** belgisi bilan. B slaydda xuddi shu narsa javoblari bilan, topilgan kataklar ham sariq.
- **Darsni talabalarning o'z kompyuteridan boshlaysiz:** ular `ipconfig` buyrug'ini bajaradi. Mask va gateway — ular uyida har kuni ishlatadigan narsa.
- **"Xatoni toping" slaydlari** (sl. 13–14, 36) — Packet Tracer'da eng ko'p uchraydigan to'rtta xato va VLSM xatosi.
- Packet Tracer'da faqat **1-misol** quriladi. Uni siz kecha o'zingiz qurgansiz.

Dars oxirida talaba uchta narsani qila olsin:
1. `ipconfig` dagi uch qatorni (IP, Subnet Mask, Default Gateway) o'qiy oladi. Ikki qurilma bitta tarmoqda yoki yo'qligini aniqlaydi.
2. Router va 2–3 ta tarmoqdan iborat sxemaga IP, mask va gateway beradi, Packet Tracer'da `ping` bilan tekshiradi.
3. Mask'dan quti hajmini topadi (256 − son), qutilarni yozadi, kompyuterlar soniga qarab mask tanlaydi.

Eng muhim joylar: 1-misol (sl. 8–9), gateway va xatolar (sl. 10–14), quti qoidasi (sl. 20–22), 5-misol (sl. 27–28), 6-misol (sl. 30–31).

---

## A va B slaydlar bilan qanday ishlanadi

1. **A slayd.** Sarlavhani o'qing. Sxemaga ishora qiling: "Sariq va **?** — biz topadigan joylar." Pastdagi punktir ramkada "Qanday topamiz?" degan yo'l-yo'riq bor, uni ovoz chiqarib o'qing.
2. **Kuting.** Chatga yozdiriladigan joylar rejada "chatga" deb belgilangan, har biriga 30–40 soniya bering. Qolganlarida 10 soniya jim turing, keyin B slaydga o'ting.
3. **B slayd.** Sariq kataklarni bittalab o'qing va har birini *nega* shunday ekanini bitta gap bilan ayting (pastki ramkada yozilgan). Chatdagi birinchi to'g'ri javob egasini ismi bilan ayting.

**Packet Tracer'ga bir marta o'tasiz:** sl. 11–12 (1-misol, taxminan 7 daqiqa). **Brauzerga bir marta o'tasiz:** sl. 22–23 (`mask_animatsiya.html`, 2 daqiqa). Qolgan hamma narsa slaydda.

---

## Bugun kechqurun (darsdan oldin)

1. `slaydlar.pdf` ni bir marta varaqlab chiqing (20 daqiqa). Har bir A slaydda o'zingiz javob berib ko'ring, keyin B slaydda tekshiring. Bugun men bilan gaplashib o'tganimiz bilan bir xil: ko'cha va uy, trafaret, podyezd, quti, 128 + 64 + 32 + 16.
2. **Packet Tracer:** 1-misolni yana bir marta quring (siz buni allaqachon qilgansiz) va `namoyish_2v.pkt` deb saqlang. Darsda uni noldan qurasiz; biror narsa ishlamay qolsa, shu faylni ochasiz.
3. Saqlangan faylda PC1 ning **Default Gateway** maydonini o'chirib, `ping 192.168.2.10` bering. **Request timed out** chiqadi. Keyin gateway'ni qaytaring. Darsda shuni ataylab ko'rsatasiz (sl. 13, 1-holat).
4. `mask_animatsiya.html` ni brauzerda oching va pastdagi "mask 248" hamda "mask 254" misollarini **Keyingi qadam** tugmasi bilan bosib chiqing.
5. `yoriqnoma.pdf` ni chop eting yoki ikkinchi ekranda ochiq qoldiring.

## Darsdan 15 daqiqa oldin

- BBB'ga kiring, `slaydlar.pdf` ni yuklang (**2-versiyadagisini**). Yozib olishni yoqing.
- Packet Tracer ochiq, ish maydoni bo'sh (File → New). Zaxira `namoyish_2v.pkt` qo'l ostida bo'lsin.
- Brauzerda `mask_animatsiya.html` alohida tabda ochiq tursin.
- So'rovnomalar uchun **Polling → A/B/C/D** shabloni kerak bo'ladi (4 marta).

---

## Vaqt rejasi (60 daqiqa)

| Vaqt | Slayd | Nima qilinadi |
|---|---|---|
| 0–5 | 1–3 | Kirish. `ipconfig` (chatga), 6 ta daraja |
| 5–11 | 4–7 | IP = ko'cha + uy, mask = trafaret, router/switch/gateway, so'rovnoma 1 |
| 11–24 | 8–14 | 1-misol (chatga), paket yo'li, **Packet Tracer**, ping, xatoni toping |
| 24–29 | 15–19 | 2-misol, 3-misol (chatga), "193 bo'ladimi?" |
| 29–41 | 20–29 | 3-daraja: mask 248 (chatga), quti qoidasi, animatsiya, prefiks, so'rovnoma 2, 5-misol (chatga), /28 ga nechta kompyuter sig'adi |
| 41–47 | 30–31 | 6-misol: o'zlari to'ldiradi (chatga, 5 daqiqa) |
| 47–55 | 32–36 | Mask tanlash, so'rovnoma 3, 7-misol VLSM (chatga), VLSM xatosi |
| 55–60 | 37–39 | Uy vazifasi, test savoli, xulosa |

So'rovnoma javoblari: sl. 7 — **B**, sl. 26 — **C**, sl. 33 — **B**, sl. 38 — **B**.

---

## 0–5 · Kirish (sl. 1–3)

- **sl. 1:** "Assalomu alaykum. 2-amaliyni qaytadan, boshqacha o'tamiz: ikkilik sanoqsiz, misollar bilan, eng oddiyidan boshlab. Dars yozib olinmoqda."
- **sl. 2 (chatga):** "Kompyuteringizda Win + R bosing, `cmd` yozing, keyin `ipconfig`. **Subnet Mask** va **Default Gateway** qatorlarini chatga yozing." 1,5–2 daqiqa kuting.
  - Ko'pchilikda `255.255.255.0` va `192.168.x.1` chiqadi: "Hammangizda deyarli bir xil — nega? Darsning oxirida javob berasiz."
  - Telefondan kirganlar Wi-Fi sozlamalaridan qaraydi. Mobil internetda o'tirganlarda Wi-Fi bo'lmaydi; ular boshqalarnikiga qarab turishsin.
  - "Bugun shu uch qatorning ma'nosini bilib olamiz."
- **sl. 3:** "Olti zina. Har zinada avval savol: jadvalda **?** turgan joylarni o'zingiz topasiz. Keyingi slaydda — javob. Packet Tracer'da birinchi zinani quramiz."

## 5–11 · Uchta tushuncha (sl. 4–7)

- **sl. 4 — IP = ko'cha + uy:** "IP manzil — to'rtta son, har biri 0 dan 255 gacha. Uy manzili kabi o'qiladi: `192.168.1` — ko'cha, ya'ni tarmoq; `10` — uy, ya'ni qurilma. Pochtachi avval ko'chani topadi, keyin uyni. Kompyuter ham shunday ishlaydi."
  Jadvalni o'qing: ".10 va .11 — bitta ko'cha, qo'shnilar. .10 va .250 — ham qo'shni. `192.168.2.10` — boshqa ko'cha, unga router orqali boriladi."
- **sl. 5 — mask = trafaret:** "Mask IP manzilning ustiga qo'yiladigan trafaret. U hech qanday raqam tanlamaydi, faqat qoida beradi: **255** — bu son ikkala qurilmada bir xil bo'lsin; **0** — bu songa qaralmaydi."
  Pastki qatorni ko'rsating: "Bitta tarmoqda 256 ta manzil bor. Birinchisi (.0) — tarmoqning nomi, oxirgisi (.255) — hammaga xabar (broadcast). Bu ikkalasi qurilmaga berilmaydi. Qurilmalarga .1 dan .254 gacha qoladi."
- **sl. 6 — router, switch, gateway:** "Switch bitta tarmoq ichida ishlaydi, unga IP kerak emas. Router tarmoqlarni bir-biriga ulaydi, uning har bir porti alohida tarmoq. **Gateway** — routerning kompyuter bilan bitta tarmoqdagi porti, ya'ni mahalladan chiqish darvozasi."
- **sl. 7 — so'rovnoma 1:** javob **B**. "Birinchi uch son bir xil: 192.168.1. C javobda birinchi son 193 — boshqa ko'cha."

## 11–24 · 1-daraja: 1-misol va Packet Tracer (sl. 8–14)

- **sl. 8 (chatga):** "Router bor, uning ikkita porti ikki tarmoqqa qaragan. PC1 va PC2 ga IP va gateway topamiz." Ramkani o'qing. Kuting.
- **sl. 9:** sariq kataklarni o'qing. "Routerning jadvaldagi IP'si kompyuterning gateway'iga yoziladi: PC1 → 192.168.1.1, PC2 → 192.168.2.1. Bitta tarmoqning kompyuterlari bitta gateway'ga ega."
- **sl. 10 — paket yo'li:** to'rt qadamni raqamlarga ishora qilib aytib bering. "Kompyuter avval solishtiradi: qabul qiluvchi mening tarmog'imdami? Yo'q — demak paketni gateway'ga beradi. Ha bo'lganda routerga umuman bormasdi."
- **sl. 11 — Packet Tracer.** Ekranni ulashing va noldan quring:
  1. Routers → **2911**, Switches → **2960** × 2, End Devices → **PC** × 2.
  2. Copper Straight-Through: Router G0/0 → SW1 G0/1, Router G0/1 → SW2 G0/1, PC1 → SW1 Fa0/1, PC2 → SW2 Fa0/1. "Router tomonidagi uchlar qizil — portlar o'chiq keladi. Ularni biz yoqamiz."
  3. Router → CLI → savol chiqsa `no` → slayddagi buyruqlar. "`no shutdown` — 'o'chirma', ya'ni portni yoq."
  4. PC1 → Desktop → IP Configuration: `192.168.1.10`, mask, **Gateway'ni hozircha bo'sh qoldiring** (ataylab). PC2: `192.168.2.10`, `255.255.255.0`, `192.168.2.1`.
  Har qadamdan keyin: "Kim bajardi — chatga +." 20–30 soniya kuting, ko'p kutmang.
- **sl. 12 — ping:** PC1 → Command Prompt:
  1. `ping 192.168.1.1` — Reply (o'z gateway'i).
  2. `ping 192.168.2.10` — **Request timed out**. Chatga: "Nega? Kabel bor, IP bor." Javob: "Gateway yo'q — kompyuter boshqa tarmoqqa qaysi eshikdan chiqishni bilmaydi."
  3. PC1 ga Gateway `192.168.1.1` yozing → yana `ping 192.168.2.10` → birinchi qator timeout bo'lishi mumkin, keyin **Reply … TTL=127**. "TTL=127 — paket bitta routerdan o'tdi."
- **sl. 13 (chatga):** "To'rtta talaba yordam so'radi — ping o'tmayapti. Har birida nima xato?" Bir daqiqa. 1-holatni hozirgina ko'rdik.
- **sl. 14:** javoblarni o'qing. 4-holat: "255.255.0.0 da faqat birinchi ikki son tarmoq bo'ladi, ya'ni 192.168. Demak 192.168.1.1 va 192.168.2.1 bitta tarmoq bo'lib qoldi. Router esa ikkala portiga bitta tarmoqni bermaydi."

## 24–29 · 2-daraja (sl. 15–19)

- **sl. 15–16:** "Har switch'da ikkitadan kompyuter." Javob: "Bitta tarmoqdagilarda faqat oxirgi son farq qiladi, gateway esa bir xil. PC1 → PC2: routerga bormaydi, faqat SW1 orqali. PC1 → PC4: router orqali."
- **sl. 17 (chatga) – 18:** "Routerning uchinchi porti — G0/2." Javobdan keyin: "PC4 ni SW3 ga ulasak? — 192.168.3.11, gateway 192.168.3.1." Agar so'rashsa: 2911 routerda uchta Gigabit port bor (G0/0, G0/1, G0/2).
- **sl. 19 — 193.168:** "Packet Tracer'da istalgan son ishlaydi: mask faqat solishtiradi. Haqiqiy tarmoqda esa faqat uchta oraliqdan foydalaniladi: 10.x, 172.16–31.x, 192.168.x. Ular xususiy manzillar: uyda, ofisda, universitetda. ipconfig'dagi 192.168.1.105 ham xususiy manzil."

## 29–41 · 3-daraja: boshqa mask (sl. 20–29)

Darsning eng qiyin joyi. Shoshmang, xuddi bugun biz gaplashgandek ketma-ket olib boring.

- **sl. 20 (chatga):** "IP manzillar o'sha-o'sha, faqat mask 255.255.255.**248**. PC1 o'z gateway'iga yeta oladimi? Ha yoki yo'q?" Javobni aytmang.
- **sl. 21 — qoida:** "Oxirgi son 0 dan 255 gacha. Buni 256 xonadonli uy deb tasavvur qiling. Mask aytadi: har podyezdda nechta xonadon bor. Hisoblash oson: **256 − mask'ning oxirgi soni**. 248 bo'lsa — 8. Xonadonlar 0 dan boshlab sakkiztadan podyezdlarga bo'linadi: 0–7, 8–15, 16–23… Bir podyezddagilar qo'shni, ya'ni bitta tarmoqda. Boshqa podyezdga faqat router orqali o'tiladi."
- **sl. 22 — javob:** "Router .1 — 1-qutida, PC1 .10 — 2-qutida. Ular qo'shni emas, PC1 o'z gateway'iga yeta olmaydi. Tuzatish — PC1 ga 1-qutidan manzil berish (.2 … .6)."
  Chatga: ".5? .8? .7?" (javoblar slayd izohida: .5 — ha; .8 — yo'q; .7 — broadcast).
- **Brauzer (2 daqiqa):** `mask_animatsiya.html` ni ulashing, pastdan "mask 248, ping o'tmagan" misolini tanlang → **Keyingi qadam** bilan bosib boring: IP → mask tushadi → ustunlar bittalab solishtiriladi → oxirgi son qutilarga bo'linadi → xulosa. Keyin "mask 248, .5" misolini ko'rsating — u yerda ping o'tadi.
- **sl. 23:** "Mask raqam tanlamaydi: 193 bilan ham ishlaydi. IP — 'men qayerdaman', mask — 'qo'shnimni qanday aniqlayman'." 254 da qutilar ikkitadan bo'ladi: [0 1] [2 3] …
- **sl. 24:** "Mask'ning oxirgi soni faqat shu to'qqiz sondan biri bo'ladi. Har qadamda quti 2 marta kattalashadi. Qurilmalarga quti − 2 qoladi, router ham shulardan bittasini oladi."
- **sl. 25 — prefiks:** "/28 — mask'ning qisqa yozilishi. Har bir 255 — 8. 240 ni 128, 64, 32, 16 … qatoridan yig'amiz: 128 + 64 + 32 + 16 — to'rtta son. Demak 8 + 8 + 8 + 4 = /28." (Agar kimdir "aslida bu bitlar-ku" desa: "Ha, 240 ikkilikda 11110000 — to'rtta bir. Sanash usuli ham xuddi shu javobni beradi.")
- **sl. 26 — so'rovnoma 2:** javob **C** (/29): 128 + 64 + 32 + 16 + 8 — beshta son.
- **sl. 27 (chatga):** "Mask 240. Quti necha? 1-quti qayerdan qayergacha, 2-quti-chi?" Javob: 16; 0…15 va 16…31.
- **sl. 28:** "Hammasida 192.168.1 — lekin tarmoq ikkita! Ularni to'rtinchi son ajratadi. G0/1 — 2-qutining birinchi bo'sh manzili: .17 (.16 — tarmoq nomi)."
- **sl. 29 (chatga):** "16 − 2 − 1 = 13 ta kompyuter." "14-kompyuterga .15 bersak?" — broadcast, berilmaydi. ".32?" — 3-quti, boshqa tarmoq.

## 41–47 · 4-daraja: o'zlari to'ldiradi (sl. 30–31)

- **sl. 30 (chatga, 5 daqiqa):** "Endi butun jadval sizda. Mask 224. Router — qutining birinchi bo'sh manzili, PC — qutining oxirgi bo'sh manzili." Chatda birinchi bo'lib 256 − 224 = 32 ni yozganni ismi bilan ayting.
  Chatga yozganlarni yo'riqnomadagi kalit bilan solishtiring. Xato bo'lsa, ovoz chiqarib birga tuzating: "Quti necha? Birinchi quti qayerda tugaydi? Keyingisi qayerdan boshlanadi?"
- **sl. 31:** "Qutilar: 0–31, 32–63, 64–95. Har birining birinchisi — tarmoq nomi, oxirgisi — broadcast. Router .1, .33, .65; PC .30, .62, .94. To'rtinchi quti zaxirada qoladi."

## 47–55 · 5–6-daraja (sl. 32–36)

- **sl. 32:** "Endi teskari savol: kompyuterlar soni berilgan, mask'ni topamiz. Kerak = kompyuterlar + 3: router, tarmoq nomi va broadcast. Shuning uchun eng kichik mos qutini olamiz." Tuzoqqa ishora qiling: "6 ta kompyuter: 6 + 3 = 9, 8 lik quti yetmaydi."
- **sl. 33 — so'rovnoma 3:** javob **B** (/27). "A ni belgilaganlar: 14 ta joy bor, lekin router-chi? 14 + 3 = 17 > 16."
- **sl. 34 (chatga):** "Fakultet binosi: kompyuter sinfi 50, kafedra 25, dekanat 10. Uch qoida pastda." Avval faqat "Quti" ustunini so'rang (64, 32, 16), keyin tarmoq manzillarini.
- **sl. 35:** "Sinf .0 – .63, kafedra .64 – .95, dekanat .96 – .111. Routerning portlari: .1, .65, .97. Yarmi bo'sh qoldi — kelajak uchun zaxira."
- **sl. 36 — xatoni toping:** "Bir talaba kichigidan boshladi. Dekanat .0/28, kafedra .16/27. Router xato berdi. Nega?" Javob: "/27 qutilari faqat 0, 32, 64… dan boshlanadi. .17 [0…31] qutisiga tushadi, u yerda esa dekanat bor. Kattasidan boshlasangiz, bu xato hech qachon chiqmaydi."

## 55–60 · Topshiriq va xulosa (sl. 37–39)

- **sl. 37:** "Uy vazifasi uch qismdan iborat — har biri bugungi darajalardan biri: 1-qism — Packet Tracer'da xuddi 1-misol, manzillar 10.N; 2-qism — variant bo'yicha mask; 3-qism — faqat jadval. Muddat — dushanba, 21-dekabr." (Kerak bo'lsa muddatni o'zgartiring: `topshiriq.md` va sl. 37.)
- **sl. 38 — test savoli:** javob **B** (30 = 32 − 2).
- **sl. 39:** to'rt qoidani o'qing. "ipconfig'ni yana bir marta oching: 255.255.255.0 — 256 lik bitta quti, gateway — uyingizdagi Wi-Fi router. Endi uchala qatorni o'qiy olasiz."
- Yozib olishni to'xtating.

---

## Vaqt yetmasa

Qisqartiriladigan slaydlar (har biri ~1 daqiqa): sl. 13–14 (faqat 1-holat), 19, 24, 29, 36. Animatsiyani ham o'tkazib yuborsa bo'ladi.
Qoldirilishi shart: sl. 2, 4–6, 8–12, 20–22, 25, 27–28, 30–32, 34–35, 37.

**30 daqiqalik variant:** sl. 2 → 4–6 → 8–9 → 11–12 → 20–22 → 25 → 27–28 → 30–31 → 32 → 37.

## Tipik xatolar va tuzatish

| Talaba aytadi | Sabab | Nima qilish kerak |
|---|---|---|
| "Router porti qizil" | Port o'chiq | `interface g0/0` → `no shutdown` (yoki Config → Port Status: On) |
| "O'z tarmog'iga ping bor, boshqasiga yo'q" | Gateway bo'sh yoki boshqa tarmoqniki | Gateway = routerning **shu** tarmoqdagi manzili |
| "Hech qayerga ping yo'q" | Mask noto'g'ri (ko'pincha 255.255.255.0 qolgan) yoki IP boshqa qutidan | IP Configuration'ni jadval bilan solishtirish |
| "Router: % … overlaps with GigabitEthernet0/0" | Ikki portga bitta tarmoqdan (bitta qutidan) manzil berilgan | Har bir portga boshqa quti |
| "Kompyuterga manzil bermayapti" | Qutining birinchi yoki oxirgi manzili berilgan (.0, .15, .16 …) | Qutining ichidagi manzil |
| "Birinchi ping Request timed out" | Avval MAC manzil so'raladi (ARP) | Normal holat, ping'ni yana bir marta bering |
| "CLI'da [yes/no] so'rayapti" | Routerning birinchi ishga tushishi | `no`, Enter |
| "`ip address` yozsam % Invalid input" | `configure terminal` va `interface` ga kirilmagan | Prompt `Router(config-if)#` bo'lishi kerak |
| "Mask'ni yozdim, yana 255.255.255.0 bo'lib qoldi" | Packet Tracer IP yozilganda mask'ni o'zi to'ldiradi | Avval IP, keyin mask'ni qo'lda o'zgartirish |
| "VLSM'da ustma-ust tushdi" | Kichigidan boshlangan | Kattasidan, ketma-ket |

**B reja:** Packet Tracer'da chalkashib ketsangiz, `namoyish_2v.pkt` ni oching va o'sha yerdan davom eting. PT umuman ishlamasa, sl. 11–12 ni slayddan tushuntiring — u yerdagi buyruq va ping natijasi haqiqiy.

## Raqamlar (yoningizda tursin)

- 256 − son = quti: 0 → 256, 128 → 128, 192 → 64, 224 → 32, 240 → 16, 248 → 8, 252 → 4, 254 → 2.
- Prefiks: /24 = 255.255.255.0 · /25 = 128 · /26 = 192 · /27 = 224 · /28 = 240 · /29 = 248 · /30 = 252.
- Qurilmalarga = quti − 2. Kompyuterlarga (router bilan) = quti − 3. /28 → 13 ta kompyuter, /27 → 29 ta, /26 → 61 ta.
- 1-misol: R 192.168.1.1 / 192.168.2.1; PC1 .1.10 → gw .1.1; PC2 .2.10 → gw .2.1.
- 5-misol (/28): qutilar 0–15, 16–31; R .1 va .17; PC1 .10 (gw .1), PC2 .20 (gw .17).
- 6-misol (/27): qutilar 0–31, 32–63, 64–95; R .1, .33, .65; PC .30, .62, .94.
- 7-misol: 50 → 64 (.0/26, R .1, bc .63); 25 → 32 (.64/27, R .65, bc .95); 10 → 16 (.96/28, R .97, bc .111).
- So'rovnomalar: B, C, B, B.

## Nazariya: `../tayyorgarlik.md` qaysi slaydlarga to'g'ri keladi

| tayyorgarlik.md bo'limi | 2-versiya slaydlari |
|---|---|
| 1. Bugungi dars nima haqida | butun dars |
| 2. Ikkilik sanoq | darsda yo'q; agar so'rashsa — sl. 25 dagi izoh |
| 3. Maska va prefiks | 5, 24–26 |
| 4. Jadval va hisoblash usuli | 21–25 |
| 5. Teng qismlarga bo'lish | 27–31 |
| 6. VLSM | 32–36 |
| 7. Klasslar va xususiy manzillar | 19 (klasslar darsda yo'q) |
| 8. Router va default gateway | 6, 8–12 |
| 9. Namoyish — har qadam nega shunday | 11–12 (u yerda /26, bu yerda /24 — qadamlar bir xil) |
| 11. Talabalar beradigan savollar | butun dars |
| 12. Biror narsa ishlamay qolsa | 13–14, yuqoridagi jadval |

## Manbalar

- 1-versiya: `../konspekt.md`, `../slaydlar.pdf` (dastur bo'yicha A4: manzillash, subnetting, VLSM).
- Slaydlar bitta generatordan olinadi: `python KT/onlayn/make_slides_2amaliy_v2.py`. Hamma manzillar Python `ipaddress` moduli bilan tekshiriladi: xato bo'lsa, skript to'xtaydi. Topshiriq kaliti: `--kalit`.
- `mask_animatsiya.html` — bitta mustaqil fayl, internetsiz ham ochiladi (shrift bo'lmasa Calibri ishlatiladi).
