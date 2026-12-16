# KT 3-amaliy, 2-versiya — Switch va router buyruqlar bilan: oddiydan murakkabga

**Qachon:** 2-amaliy 16.12 da qayta o'tilgani uchun darslar bittaga suriladi. Jadvaldagi eng yaqin KT darsi — payshanba, 18.12.2026, 15:20 (BBB, 5-amaliy uchun ochilgan xona: https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23372). Boshqa kun bo'lsa, shu qatorni o'zgartiring.
**Guruhlar:** D8-25 AX, D6-25 DI, D4-25 KI, D2-25 SI, D1-25 ATT, D1A-25 ATT, 2OTD2A-25 SI, 2OTD8A-25 AX, D4A-25 KI
**Materiallar (shu papkada):**
- `slaydlar.pdf` — 41 ta, BBB'ga yuklanadi;
- `slaydlar.pptx` — tahrirlash uchun;
- `buyruqlar.txt` — hamma misol buyruqlari bloklarda: nusxalab, CLI oynasi pastidagi **Paste** bilan qo'yasiz;
- `yoriqnoma.pdf` — dars paytida yoningizda tursin (2 bet: dars oqimi, javoblar, kutilmagan holatlar);
- `topshiriq.md` — uy vazifasi (LMS'dagi 13-amaliy topshirig'ining shu versiyaga moslangani).

Nazariya kerak bo'lsa: `../tayyorgarlik.md` (1-versiya uchun yozilgan; qaysi bo'limi qaysi slaydga mosligi pastda). Packet Tracer'dagi har bir qadam batafsil: `../packet-tracer.md` (u yerda manzillar 192.168.10.x/26, bu yerda 192.168.1.x va 192.168.2.x — buyruqlar bir xil).

## 1-versiyadan farqi

1-versiya darhol katta tarmoqdan boshlangan edi: router, ikkita switch, uchta kompyuter, /26 manzillar. Bu versiyada esa:
- **Tarmoq bittadan qurilmaga o'sadi (7 daraja).** Avval bitta switch: rejimlar, nom, parollar, saqlash. Keyin unga kompyuter qo'shiladi: switch'ga IP va Telnet. Keyin router: portlar va switch'ning darvozasi, SSH. Oxirida begona noutbuk: port security. Har bir slaydning chap tepasidagi kichik sxemada shu darajadagi tarmoq ko'rinadi, buyruq yoziladigan qurilma sariq.
- **Manzillar sodda — /24.** Bu 2-amaliy 2-versiyasidagi 1-misol, siz Packet Tracer'da o'zingiz qurgan tarmoq: R1 192.168.1.1 va 192.168.2.1, PC1 .1.10, PC2 .2.10. Switch'ga 192.168.1.2 qo'shiladi.
- **Har misol ikki slaydda** (2-amaliy v2 va MB'dagidek). A slaydda buyruqlar o'rnida sariq **?** turadi, lekin taklifnomalar (`Switch>`, `SW1(config-line)#` …) va natija ko'rinib turadi. Talaba buyruqni taklifnoma o'zgarishiga qarab topadi: `>` dan `#` ga o'tgan bo'lsa — `enable`, `Switch` dan `SW1` ga — `hostname SW1`. B slaydda xuddi shu oyna, buyruqlar sariq fonda, pastida izoh.
- **13 ta misol, 2 ta "Xatoni toping"** (sl. 8–9, 37–38), 3 ta so'rovnoma, oxirida bitta jadval: qaysi buyruq qaysi rejimda yoziladi (sl. 39).
- 1- va 2-misolni (nom, `enable secret`, konsol paroli) siz bugun Packet Tracer'da o'zingiz bajargansiz.

Dars oxirida talaba uchta narsani qila olsin:
1. Taklifnomaga qarab qayerda turganini aytadi va rejimlar orasida yuradi. Qurilmaga nom, uchta parol va banner qo'yadi, sozlamani saqlaydi.
2. Switch'ga boshqaruv IP'si va darvoza, router portlariga IP beradi. Kompyuterdan Telnet va SSH bilan kiradi.
3. Switch portiga port security qo'yadi, begona qurilma ulanganda port o'chishini ko'rsatadi va portni qayta yoqadi.

---

## A va B slaydlar bilan qanday ishlanadi

1. **A slayd.** Chapdan o'qing: "**Hozir** — mana shunday. **Kerak** — mana shunday bo'lsin." Keyin o'ngdagi oynaga ishora qiling: "Sariq **?** o'rniga nima yoziladi? Taklifnomaga qarang — u buyruqni aytib turibdi." Pastdagi punktir ramkani ("Qanday topamiz?") ovoz chiqarib o'qing.
2. **Kuting.** Chatga yozdiriladigan joylar: sl. 4, 6, 8, 10, 17, 22, 24, 30, 32. Ularda 30–40 soniya kuting. Qolgan A slaydlarda 10 soniya jim turing, keyin B ga o'ting.
3. **B slayd.** Sariq buyruqlarni qatorma-qator o'qing, har biriga pastdagi izohdan bitta gap qo'shing. Chatdagi birinchi to'g'ri javob egasini ismi bilan ayting.
4. **Packet Tracer.** Shu buyruqlarni yozing — ekranda slayddagi natija chiqadi.
   - 1–3-misolda qo'lda, sekin yozing: talabalar **Tab** va `?` ni ko'rsin.
   - Keyingilarida `buyruqlar.txt` dan blokni nusxalab, **Paste** qilsangiz bo'ladi. Faqat `Password:` so'ralganda parolni o'zingiz yozasiz.

---

## Bugun kechqurun (darsdan oldin)

1. **Slaydlar** (20 daqiqa): `slaydlar.pdf` ni varaqlab chiqing. Har A slaydda avval o'zingiz javob bering, keyin B da tekshiring.
2. **Boshlang'ich fayl** (10–15 daqiqa) — `3-amaliy_v2_boshlash.pkt`:
   1. File → New. Qo'ying: router **2911**, ikkita switch **2960**, ikkita **PC**, bitta **Laptop** (chetroqqa).
   2. Display Name (Config → Display Name): `R1`, `SW1`, `SW2`, `PC1`, `PC2`, `Mehmon`. Bu faqat rasm ostidagi yozuv — qurilmaning o'z nomini darsda CLI'da beramiz (1-misol shu haqida).
   3. **Copper Straight-Through:** R1 G0/0 → SW1 G0/1; R1 G0/1 → SW2 G0/1; PC1 → SW1 **Fa0/1**; PC2 → SW2 Fa0/1. Mehmon'ni ulamang.
   4. Desktop → IP Configuration: PC1 — 192.168.1.10, 255.255.255.0, gateway 192.168.1.1; PC2 — 192.168.2.10, 255.255.255.0, 192.168.2.1; Mehmon — 192.168.1.20, 255.255.255.0, 192.168.1.1.
   5. R1, SW1, SW2 ning CLI va Config oynasiga kirmang — toza qolsin. Router tomonidagi uchlar qizil bo'ladi, bu to'g'ri.
   6. Save As → `3-amaliy_v2_boshlash.pkt`.
3. **Bir marta to'liq bajaring** (25–30 daqiqa): `buyruqlar.txt` dagi 1–13-misol bloklarini ketma-ket. Oxirida Save As → `3-amaliy_v2_tayyor.pkt` — bu B reja. Boshlang'ich faylni ustidan saqlab yubormang.
4. Uchta narsaga alohida qarang — darsda kutilmagan bo'lmasin:
   - `shw` deb xato yozsangiz, `Translating "shw"...` qancha kuttiradi (sl. 8, 4-holat);
   - router portini yoqqanda uchlar qancha vaqtda yashil bo'ladi (8-misol). Sekin bo'lsa — pastdagi **Fast Forward Time**;
   - port security'da tartib: avval PC1 dan ping, keyin Mehmon (12-misol). Aks holda switch Mehmon'ni "o'ziniki" deb eslab qoladi va port o'chmaydi.
5. `yoriqnoma.pdf` ni chop eting yoki ikkinchi ekranda ochiq qoldiring.

## Darsdan 15 daqiqa oldin

- BBB'ga kiring, `slaydlar.pdf` ni yuklang (**2-versiyadagisini**). Yozib olishni yoqing.
- Packet Tracer'da `3-amaliy_v2_boshlash.pkt` ochiq. CLI shrifti katta bo'lsin: Options → Preferences → Font. Zaxira `3-amaliy_v2_tayyor.pkt` qo'l ostida.
- `buyruqlar.txt` Notepad'da ochiq.
- So'rovnomalar uchun **Polling → A/B/C/D** shabloni kerak bo'ladi (3 marta).

---

## Vaqt rejasi (60 daqiqa)

| Vaqt | Slayd | Nima qilinadi |
|---|---|---|
| 0–4 | 1–3 | Kirish, 7 ta daraja, rejimlar (PT: SW1 → CLI → Enter) |
| 4–13 | 4–9 | 1-daraja: 1-misol (chatga) + PT, 2-misol (chatga) + PT, xatoni toping (chatga) |
| 13–23 | 10–16 | 2-daraja: 3-misol (chatga) + PT, so'rovnoma 1, 4-misol + PT, 5-misol + PT |
| 23–31 | 17–20 | 3–4-daraja: 6-misol (chatga) + PT ping, 7-misol + PT Telnet |
| 31–40 | 21–26 | 5-daraja: tarmoq, 8-misol (chatga) + PT, 9-misol (chatga) + PT, so'rovnoma 2 |
| 40–48 | 27–31 | 6-daraja: Telnet va SSH, 10-misol + PT, 11-misol (chatga) + PT ssh |
| 48–56 | 32–38 | 7-daraja: 12-misol (chatga) + PT, 13-misol + PT, so'rovnoma 3, xatoni toping |
| 56–60 | 39–41 | Jadval, uy vazifasi, xulosa |

So'rovnoma javoblari: sl. 12 — **B**, sl. 26 — **D**, sl. 36 — **C**.

---

## 0–4 · Kirish (sl. 1–3)

- **sl. 1:** "Assalomu alaykum. Bugun switch va routerni sichqonchasiz, faqat buyruqlar bilan sozlaymiz. Dars oxirida switch sizdan o'zingiz qo'ygan parolni so'raydi. Dars yozib olinmoqda."
- **sl. 2:** "Yetti zina. Bitta switch'dan boshlaymiz, har zinada tarmoqqa bitta qurilma qo'shiladi. Har misolda buyruqlar o'rnida **?** turadi — nima yozilishini o'zingiz topasiz. Keyingi slaydda javob, keyin Packet Tracer'da birga yozamiz."
- **sl. 3 — rejimlar:** PT'da SW1 → **CLI** → Enter → `Switch>`. "Telefon kabi: `>` — qulflangan, ko'rasiz, lekin o'zgartira olmaysiz. `enable` — qulfni ochdik, `#`. `configure terminal` — «Sozlamalar» ilovasi. `interface` yoki `line` — bitta port yoki eshikning sozlamasi." O'ng tomondagi `SW1(config-if)#` ni ko'rsating: "Taklifnoma uch narsani aytadi: qurilma nomi, rejim va belgi. Bugun har buyruqdan keyin shu belgiga qaraymiz."

## 4–13 · 1-daraja (sl. 4–9)

- **sl. 4 (chatga):** "Rasmda SW1 deb yozilgan, CLI'da esa `Switch>`. O'nta switch bo'lsa — qaysi oynada turganingizni bilmaysiz. Uchta **?** — taklifnomaga qarang: `>` qachon `#` bo'ldi, `#` qachon `(config)#` bo'ldi, `Switch` qachon `SW1` bo'ldi?"
- **sl. 5:** "`enable` — `#` ga o'tdik, `configure terminal` — sozlash rejimi, `hostname SW1` — nom shu zahoti o'zgardi." **PT:** sekin yozing. `en` + **Tab** → `enable`. `conf t`. Keyin `no ip domain-lookup` ham yozing: "Bu — xato so'z yozsak, kutib qolmaslik uchun. 8-slaydda ko'rasiz."
- **sl. 6 (chatga):** "Kim `enable` yozsa — darrov `#`. Telefonning PIN-kodi yo'qdek. `#` ga parol qo'yamiz: `class`."
- **sl. 7:** "`enable secret class` — qulf. `end` — to'g'ri `#` ga. `#` da `exit` — konsoldan chiqish." **PT:** `enable secret class` → `end` → `exit` → Enter → `enable` → `Password:` → `class` (ekranda ko'rinmaydi — "bu normal") → `SW1#`.
- **sl. 8 (chatga, 1 daqiqa):** "To'rtta holat — har birida nima xato?" Taklifnomaga qarashni eslating.
- **sl. 9:** 1 — `>` da sozlash yo'q, avval `enable`. 2 — `hostname` `(config)#` da. 3 — `show` `#` da yoki `do show …`. 4 — xato so'zni kompyuter nomi deb izladi; `no ip domain-lookup`. Vaqt bo'lsa PT'da SW2 oynasida (u hali sozlanmagan) `enable` → `shw` deb yozib ko'rsating.

## 13–23 · 2-daraja (sl. 10–16)

- **sl. 10 (chatga):** "`#` ga qulf bor, lekin kirish eshigi — konsol — ochiq. Kabel ulagan har kim kiradi. Kirishning o'zida parol so'ralsin: `cisco`."
- **sl. 11:** "`line console 0` — konsol eshigi. `password cisco` — kalit. `login` — «eshikda kalitni so'ra». Endi ikki qulf: kirishga `cisco`, `#` ga `class`." **PT:** blok → `end` → `exit` → Enter → `Password:` `cisco` → `enable` → `class`.
- **sl. 12 — so'rovnoma 1:** javob **B**. "`login` bo'lmasa parol yozilgan, lekin tekshirilmaydi."
- **sl. 13:** "`show running-config` da `enable secret` shifrlangan, konsol paroli esa ochiq. BBB'da ekran ulashilgan — hammangiz o'qib turibsiz." Ramkani o'qing.
- **sl. 14:** "`service password-encryption` — ochiq parollar `7 …` bo'lib qoladi. `banner motd #…#` — kirishdan oldingi yozuv." **PT:** ikkala buyruq, keyin `do show running-config` → `password 7 …`. 7-tur kuchsiz shifr — faqat yelkadan qarovchidan himoya.
- **sl. 15:** "Elektr o'chib-yondi — nom ham, parollar ham yo'q. Word'da yozib, saqlamay yopgandek. Sozlama ikki joyda: **running** — hozir ishlayotgani, **startup** — yoqilganda o'qiladigani."
- **sl. 16:** "`copy running-config startup-config` — Ctrl+S. Qisqasi `write memory`, yoki `wr`." **PT:** yozing, savolga Enter. `reload` ni ko'rsatish shart emas (bir daqiqa kutiladi) — slayddagi natija yetadi.

## 23–31 · 3–4-daraja: kompyuter qo'shildi (sl. 17–20)

- **sl. 17 (chatga):** "PC1 switch orqali ishlaydi, lekin switch'ning **o'ziga** ping yo'q: unda IP yo'q. Raqami yo'q telefonga qo'ng'iroq qilib bo'lmaydi. Switch'ning o'z raqami — `interface vlan 1`."
- **sl. 18:** "Router portidagidek: IP va mask, keyin `no shutdown`. Kompyuterlar uchun hech narsa o'zgarmadi — switch ularni IP'siz ham ulaydi; IP faqat switch'ni boshqarish uchun." **PT:** blok, keyin PC1 → Desktop → Command Prompt → `ping 192.168.1.2`. Birinchi javob `Request timed out` bo'lishi mumkin (ARP) — yana bir marta.
- **sl. 19:** "Endi switch oldiga bormasdan, PC1 dan kiramiz. `telnet 192.168.1.2` — eshik ochildi-yu, darrov yopildi: masofadan kirish uchun parol yo'q."
- **sl. 20:** "`line vty 0 15` — 16 ta masofaviy eshik. Ichida — konsoldagi ikki buyruq." **PT:** blok → PC1: `telnet 192.168.1.2` → banner → `cisco` → `enable` → `class` → `SW1#`. "Admin har qavatdagi shkafga bormaydi — o'z stolidan boshqaradi." `exit` — chiqish.

## 31–40 · 5-daraja: router (sl. 21–26)

- **sl. 21:** "Faylda R1, SW2 va PC2 bor edi — 2-amaliydagi tarmoq. Router hali sozlanmagan: uchlari qizil. 2-amaliyda uni Config oynasida sozlagan edik, bugun — buyruqlar bilan."
- **sl. 22 (chatga):** "Router porti o'chiq keladi. 6-misolni eslang: portga kiring, IP va mask, yoqing."
- **sl. 23:** "Har port uchun uch qadam: `interface` → `ip address` → `no shutdown`. Router porti o'chiq keladi, switch porti — yoqiq; shuning uchun routerda `no shutdown` shart." **PT:** R1 → CLI → `[yes/no]` savoliga `no` → Enter → `enable` → `configure terminal` → blok. Uchlar avval to'q sariq, keyin yashil. `show ip interface brief` → ikkala port `up up`.
- **sl. 24 (chatga):** "PC2 boshqa tarmoqda. Routerga ping bor, SW1 ga yo'q. PC1 dan esa SW1 ga bor. Nega?" Ishora: "2-amaliyda kompyuterga uchinchi qatorda nima yozgan edik?"
- **sl. 25:** "So'rov SW1 ga yetib keldi, lekin javobni boshqa tarmoqqa qaysi eshikdan chiqarishni bilmadi. `ip default-gateway` — kompyuterdagi Default Gateway'ning switch'dagi nomi. TTL=254 — javob bitta routerdan o'tdi." **PT:** SW1 da yozing → PC2: `ping 192.168.1.2`.
- **sl. 26 — so'rovnoma 2:** javob **D**. "Vlan1 o'chiq bo'lsa, o'z tarmog'idan ham ping bo'lmasdi."

## 40–48 · 6-daraja: SSH (sl. 27–31)

- **sl. 27:** "Telnet — ochiq xat: parol ham yo'lda ochiq ketadi. SSH — yopiq konvert. Shuning uchun switch'da Telnet'ni o'rgandik, routerda faqat SSH. SSH uchun to'rt narsa kerak: nom (bor), domen, kalit, foydalanuvchi."
- **sl. 28:** "PC1 dan `ssh -l admin 192.168.1.1` — `Connection refused`. `-l` — kichik L harfi, login." O'ngdagi oynaga qarang: "Kalit nomi R1.fstu.uz — qurilma nomi va **domen**. Domen qaysi?" (Javob shu yerda yozilgan.)
- **sl. 29:** "`ip domain-name fstu.uz`, keyin kalit: `crypto key generate rsa … 1024`. Kalit tayyor bo'lishi bilan SSH o'zi yoqildi." **PT:** blok. Kalit 1–2 soniyada yaratiladi. Nom hali `Router` bo'lsa: `% Please define a hostname other than Router.`
- **sl. 30 (chatga):** "SSH yoqildi, lekin router kimni kiritishni bilmaydi. Uchta **?**: ro'yxatga odam, ro'yxatdan tekshirish, faqat SSH."
- **sl. 31:** "`username admin secret cisco123` — ro'yxat. `login local` — shu ro'yxatdan tekshir. `transport input ssh` — faqat SSH, Telnet yopiq." **PT:** blok → PC1: `ssh -l admin 192.168.1.1` → `cisco123` → `enable` → `class` → `R1#`. Vaqt bo'lsa: `telnet 192.168.1.1` — endi kirib bo'lmaydi.

## 48–56 · 7-daraja: port security (sl. 32–38)

- **sl. 32 (chatga):** Avval PT'da holatni ko'rsating: PC1 kabelini o'chiring, Mehmon'ni SW1 **Fa0/1** ga ulang (Copper Straight-Through, Mehmon'da FastEthernet0), uch yashil bo'lguncha kuting → Mehmon: `ping 192.168.1.1` — ishlaydi. "Kimdir PC1 kabelini sug'urib, o'z noutbukini uladi — switch hech narsa demadi." Keyin slayd: uchta **?**.
- **sl. 33:** "Turniket: `mode access` — bu port kompyuter uchun; `port-security` — turniketni yoqamiz; `maximum 1` — bitta propusk; `sticky` — birinchi kelganni eslab qol; `violation shutdown` — begona kelsa, portni o'chir."
  **PT, tartib muhim:**
  1. Mehmon'ni uzing, PC1 ni Fa0/1 ga qayta ulang.
  2. SW1 da blok.
  3. PC1: `ping 192.168.1.1` — switch PC1 ning MAC'ini eslab qoladi. `show port-security interface fa0/1` → `Secure-up`.
  4. PC1 ni uzing, Mehmon'ni Fa0/1 ga ulang, Mehmon: `ping 192.168.1.1` → `Request timed out`, SW1 oynasida `%PM-4-ERR_DISABLE …`, uch qizil.
- **sl. 34:** "Noutbukni olib, PC1 ni qaytardik — baribir ishlamaydi. Port o'chgan va o'zi yoqilmaydi."
- **sl. 35:** "`shutdown` → `no shutdown`. Bank kartasi bloklansa, uni faqat bank ochadi — bu yerda bank — admin." **PT:** Mehmon'ni uzing, PC1 ni ulang → blok → `Secure-up` → PC1 dan ping ishlaydi.
- **sl. 36 — so'rovnoma 3:** javob **C**. "D — boshqa rejim (protect), bugun ishlatmadik."
- **sl. 37–38 (chatga, 1 daqiqa):** 1 — avval domen; 2 — `Admin` ≠ `admin`; 3 — avval `switchport mode access`; 4 — saqlanmagan.

## 56–60 · Yakun (sl. 39–41)

- **sl. 39:** "Uyda shu jadvalga qarab ishlang. `% Invalid input` chiqsa — avval taklifnomaga qarang."
- **sl. 40:** "Uy vazifasi — bugungi tarmoq, o'z familiyangiz va jurnal raqamingiz bilan. Manzillar uyda boshqacha: 192.168.N.0/26 — 2-amaliydagi «quti 64». Jadval topshiriqda tayyor, hisoblamaysiz." Muddatni ayting.
- **sl. 41:** beshta qatorni o'qing. "Keyingi dars — VLAN: bitta switch'da bir nechta alohida tarmoq." Yozib olishni to'xtating.

**Darsdan keyin:** `3-amaliy_v2_tayyor.pkt` ni saqlang. Talabalar savol yozsa, LMS'dagi topshiriq matniga yo'naltiring.

---

## Vaqt yetmasa

PT'siz, faqat slayddan o'tiladiganlar (har biri ~1 daqiqa tejaydi): 4-misol (sl. 13–14), 5-misol (15–16), 13-misol (34–35), xatoni toping (8–9 va 37–38), jadval (39).
Qoldirilishi shart: sl. 3, 4–7, 10–11, 17–18, 22–25, 28–33, 40.

**30 daqiqalik variant:** sl. 2–7 → 10–11 → 17–18 → 22–25 → 28–33 → 40. PT'da faqat 1-, 3-, 6-, 8-, 9-, 11-, 12-misol.

## Tipik xatolar va tuzatish

| Talaba aytadi / ekranda | Sabab | Nima qilish kerak |
|---|---|---|
| `% Invalid input detected at '^' marker.` | Buyruq boshqa rejimda yoki xato yozilgan | Taklifnomaga qarang: `hostname`, `enable secret`, `banner` — `(config)#`; `ip address`, `switchport` — `(config-if)#`; `password`, `login` — `(config-line)#`; `show` — `#` yoki `do show …` |
| `Translating "..."...domain server` | Xato so'z, `no ip domain-lookup` yo'q | Kuting (5–10 soniya), keyin `no ip domain-lookup` |
| Parol so'ralmayapti | `login` yozilmagan | `line console 0` → `login` |
| Parol yozganda ekranda hech narsa chiqmayapti | Shunday bo'lishi kerak | Yozib, Enter |
| Router porti qizil, `administratively down` | `no shutdown` yo'q | `interface g0/0` → `no shutdown` |
| PC1 dan switch'ga ping yo'q | Vlan1 da IP yo'q yoki `no shutdown` yo'q | `interface vlan 1` → `ip address …` → `no shutdown` |
| `Password required, but none set` (Telnet) | vty paroli yo'q | `line vty 0 15` → `password` → `login` |
| `% No password set.` (Telnet'dan keyin `enable`) | `enable secret` yo'q | `enable secret class` |
| PC2 dan SW1 ga ping yo'q, PC1 dan bor | Darvoza yo'q | `ip default-gateway 192.168.1.1` |
| `% Please define a domain-name first.` | Domen yo'q | `ip domain-name fstu.uz` |
| `% Please define a hostname other than Router.` | Nom berilmagan | `hostname R1` |
| `% Connection refused by remote host` (SSH) | Kalit yo'q yoki manzil xato | 10-misolni qayta tekshiring |
| `% Login invalid` | Nom yoki parol xato (katta-kichik harf) | `admin` / `cisco123` |
| `Command rejected: FastEthernet0/1 is a dynamic port.` | `mode access` yo'q | Avval `switchport mode access` |
| Mehmon ulandi, port o'chmadi | Mehmon'dan ping qilinmagan yoki PC1 dan oldin ping qilinmagan — switch Mehmon'ni "o'ziniki" deb eslab qoldi | `show port-security interface fa0/1` ga qarang. Ikkinchi holda: "Mana shuning uchun tartib muhim" deng va natijani `3-amaliy_v2_tayyor.pkt` da ko'rsating |
| Port qayta yoqilgach yana o'chdi | Mehmon hali ulangan | Avval PC1 ni ulang, keyin `shutdown` / `no shutdown` |
| O'chib-yongach `Switch>` | Saqlanmagan | `copy running-config startup-config` |

**B reja:** chalkashib ketsangiz, `3-amaliy_v2_tayyor.pkt` ni oching va tayyor natijani ko'rsating. PT umuman ishlamasa, B slaydlardagi natijalar haqiqiy chiqishlar — slayddan tushuntiring.

## Manzillar va parollar (yoningizda tursin)

| Qurilma | Manzil | Gateway |
|---|---|---|
| R1 G0/0 → SW1 G0/1 | 192.168.1.1 | — |
| R1 G0/1 → SW2 G0/1 | 192.168.2.1 | — |
| SW1 Vlan1 | 192.168.1.2 | 192.168.1.1 |
| PC1 → SW1 Fa0/1 | 192.168.1.10 | 192.168.1.1 |
| PC2 → SW2 Fa0/1 | 192.168.2.10 | 192.168.2.1 |
| Mehmon (avval ulanmagan) | 192.168.1.20 | 192.168.1.1 |

Mask hammasida 255.255.255.0. Parollar: konsol va Telnet — `cisco`, `enable secret` — `class`, SSH — `admin` / `cisco123`, domen — `fstu.uz`.

## Nazariya: `../tayyorgarlik.md` qaysi slaydlarga to'g'ri keladi

| tayyorgarlik.md bo'limi | 2-versiya slaydlari |
|---|---|
| 1. Bugungi dars nima haqida | butun dars |
| 2. CLI va rejimlar | 3–5, 8–9 |
| 3. Nom, konsol paroli va enable secret | 4–7, 10–12 |
| 4. Parollarni yashirish va banner | 13–14 |
| 5. running-config va startup-config | 15–16 |
| 6. Router interfeyslari | 21–23 |
| 7. Switch'ga IP: Vlan1 va default gateway | 17–18, 24–26 |
| 8. Telnet | 19–20 |
| 9. SSH | 27–31 |
| 10. Port security | 32–36 |
| 11. Uy vazifasini tekshirish | 40 |

U yerdagi manzillar (192.168.10.x/26) bu versiyada 192.168.1.x va 192.168.2.x/24 ga almashgan, PC0 — PC1, Laptop0 — Mehmon. Buyruqlar bir xil.

## Uy vazifasi

LMS'da allaqachon ochiq: 13-hafta → "13-amaliy mashg'ulot topshirig'i" (cmid 23857, `13-Amaliy.pdf` biriktirilgan). Talablar va baholash o'zgarmaydi. Shu papkadagi `topshiriq.md` — uning shu versiyaga moslangani: slayd raqamlari 2-versiyadan, bo'limlar darajalar bo'yicha, muddat **seshanba, 22.12, 23:59**. LMS matnida hozir 1-versiya slayd raqamlari va muddat 17.12 turibdi — dars 18.12 da bo'lsa, LMS matnini ham almashtirish kerak.

## Manbalar

- 1-versiya: `../konspekt.md`, `../packet-tracer.md`, `../slaydlar.pdf` (dastur bo'yicha A5, A9, A13, A15, A16).
- Slaydlar va `buyruqlar.txt` bitta generatordan: `python KT/onlayn/make_slides_3amaliy_v2.py`. Taklifnomalar (`SW1(config-line)#` …) skript ichidagi kichik simulyator bilan hisoblanadi, manzillar `ipaddress` bilan tekshiriladi. Qurilma chiqishlari 1-versiyadagi, Packet Tracer bilan solishtirilgan matnlar.
