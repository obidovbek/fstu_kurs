# KT 1-amaliy — o'qituvchi uchun tayyorgarlik matni

Bu matn sizning o'zingiz uchun, talabalarga berilmaydi. Maqsad — ertangi amaliyotda nima qilayotganingizni va nega shunday ekanini tushunib turish, talabalar savol bersa bemalol javob berish.

Bugun kechqurun shunday qiling:
1. Packet Tracer'ni o'rnating (2-bo'lim) — 30 daqiqa.
2. Shu matnni o'qing — 30–40 daqiqa.
3. `konspekt.md` dagi 1–4-qadamlarni Packet Tracer'da bir marta bajaring va faylni saqlang — 30–40 daqiqa. Ertaga darsdan oldin faqat `yoriqnoma.pdf` ni ko'rib chiqasiz.

Xuddi shu dars soat 15:20 da D7, D5, D3 guruhlarga rus tilida takrorlanadi. Mazmuni bir xil, faqat slaydlar va yo'riqnoma ruscha (`KT/onlayn-ru/1-amaliy/`). Oxiridagi lug'atda ruscha atamalar ham bor.

---

## 1. Bugungi dars nima haqida

Chorshanbadagi ma'ruza tarmoqning "xaritasi" edi: qurilmalar, sathlar, manzillar. Bugungi amaliyotda talabalar birinchi marta shu narsalarni o'z qo'li bilan ko'radi. Butun dars uchta savolga javob beradi:

| Savol | Javob | Darsda qayerda |
|---|---|---|
| Kompyuterlar nima bilan ulanadi? | Switch va to'g'ri tanlangan kabel | 1-qadam |
| Bir-birini qanday topadi? | IP manzil (biz beramiz) va MAC manzil (zavodda yozilgan) | 2-qadam, ARP |
| Ma'lumot qayerga boradi? | Switch o'zi o'rganadi va faqat kerakli portga yuboradi | ping, MAC jadvali, Simulation |

Agar vaqtingiz juda kam bo'lsa, mana shu beshta narsani bilsangiz darsni o'ta olasiz:
1. Kompyuter switch'ga to'g'ri (Straight-Through) kabel bilan, switch switch'ga kross (Cross-Over) kabel bilan ulanadi.
2. Maska 255.255.255.0 bo'lsa, IP manzilning birinchi uchta soni bir xil bo'lgan kompyuterlar bitta tarmoqda va bir-biriga to'g'ridan-to'g'ri ping qila oladi.
3. `ping` — "u yerdamisan?" degan so'rov, javob kelsa aloqa bor.
4. Ping'dan oldin kompyuter ARP bilan hammadan so'raydi: "Shu IP kimniki? MAC manzilingni ayt." Faqat egasi javob beradi.
5. Switch kim qaysi portda o'tirganini o'zi eslab qoladi (MAC jadvali) va keyingi paketlarni faqat kerakli portga yuboradi.

---

## 2. Packet Tracer nima va qanday o'rnatiladi

Packet Tracer — Cisco kompaniyasining bepul dasturi. Unda haqiqiy jihozsiz tarmoq yig'ish mumkin: switch, router, kompyuter, server qo'yasiz, kabel bilan ulaysiz, sozlaysiz. Cisco uni o'z akademiyasi (NetAcad) uchun chiqargan, shuning uchun yuklab olish uchun akkaunt kerak.

Bu **simulyator**: dastur haqiqiy jihozlar o'zini qanday tutishini taqlid qiladi. GNS3 kabi **emulyatorlar** esa haqiqiy jihozlarning dasturiy ta'minotini ishga tushiradi — ular kuchliroq, lekin og'ir va o'rnatish qiyin. O'qish uchun Packet Tracer yetarli va qulay, eng katta afzalligi — Simulation rejimi: paketni sekinlashtirib, ichini ochib ko'rish mumkin. Haqiqiy tarmoqda buni ko'rib bo'lmaydi.

**O'rnatish:**
1. netacad.com saytiga kiring. Akkaunt bo'lmasa — Sign up (elektron pochta bilan, bepul).
2. Kirgandan keyin Resources bo'limida Packet Tracer sahifasini toping (yoki "Getting Started with Cisco Packet Tracer" bepul kursiga yoziling — havola kurs ichida bo'ladi). To'g'ridan-to'g'ri manzil: netacad.com/resources/lab-downloads.
3. Windows Desktop, 64-bit versiyasini yuklang (taxminan 300 MB) va o'rnating.
4. Birinchi ochganda dastur akkaunt bilan kirishni so'raydi — shu akkaunt bilan kiring. Bu bir marta, keyin internetsiz ham ishlaydi.

Ehtiyot bo'ling: Packet Tracer'ni boshqa saytlardan ("bepul yuklab olish" saytlaridan) yuklamang — rasmiy yo'li faqat netacad.com. Ruscha guruhlarning LMS'idagi eski "Практика № 2" da boshqa saytga havola va "русификатор" bor — ularni tavsiya qilmang. Rus tilidagi tarjima kerak emas: darsdagi hamma nomlar inglizcha, ular slaydlarda ham inglizcha yozilgan.

Versiya: hozirgi versiyalar 8.x va undan yangi. Eski 7.x versiyada ba'zi tugmalar boshqa joyda (masalan, konvert belgisi o'ngdagi vertikal panelda), lekin hamma narsa bor.

---

## 3. Qurilmalar: 2960 switch va PC

**2960** — Cisco'ning haqiqiy, ofislarda eng ko'p ishlatilgan switch modeli. Unda 24 ta FastEthernet port (100 Mbit/s) va 2 ta GigabitEthernet port (1 Gbit/s) bor. Talabalar so'rasa: "Universitet yoki bank serverxonasiga kirsangiz, javonda xuddi shunday qutilar turadi."

Port nomi, masalan `FastEthernet0/1` (qisqasi `Fa0/1`): FastEthernet — port turi va tezligi, 0 — modul raqami, 1 — port raqami. Gigabit portlar `GigabitEthernet0/1` va `0/2` (`Gig0/1`). Gigabit portlar odatda switch'larni bir-biriga ulash uchun ishlatiladi — mustaqil ishda shunday qilamiz.

**PC** (aslida "PC-PT") — oddiy kompyuter, bitta tarmoq kartasi bor: `FastEthernet0`. Kompyuterni bosganda uchta yorliq chiqadi:
- **Physical** — kompyuterning rasmi (bugun kerak emas);
- **Config** — sozlamalar, shu yerda nomi (Display Name);
- **Desktop** — kompyuter "ish stoli": IP Configuration, Command Prompt va boshqalar. Darsning ko'p qismi shu yerda.

Switch'ni bosganda ham Physical, Config, **CLI** yorliqlari bor. CLI — buyruqlar oynasi (3-amaliyda switch'ni shu yerda sozlaymiz). Bugun CLI'da faqat bitta buyruq: `show mac address-table`. CLI ochilganda bo'sh tursa, Enter bosing — `Switch>` yozuvi chiqadi.

Bir nechta bir xil qurilmani qo'yish: qurilmani tanlab, Ctrl tugmasini bosib turib ish maydoniga bir necha marta bosish mumkin. Agar sizdagi versiyada ishlamasa, har birini alohida qo'ying — bu ham bir daqiqa.

---

## 4. Kabellar va kabel uchidagi rangli belgilar

Mis tarmoq kabeli ichida 8 ta sim bor. Ulardan bir juftida qurilma "gapiradi" (uzatadi), boshqa juftida "eshitadi" (qabul qiladi). Kompyuter va switch'da bu juftlar teskari joylashgan, shuning uchun ularni oddiy, **to'g'ri** kabel bilan ulasa bo'ladi: birining "og'zi" ikkinchisining "qulog'iga" tushadi. Ikkita bir xil qurilmani (switch va switch, kompyuter va kompyuter) ulasa, ikkalasi bir simda gapiradi — shuning uchun kabel ichida juftlar almashtirilgan bo'lishi kerak, bu **kross** kabel.

Eslab qolish uchun guruhlar:
- 1-guruh: kompyuter, router, server;
- 2-guruh: switch, hub.

Har xil guruh — to'g'ri kabel. Bir guruh — kross kabel. Shuning uchun kompyuter–router ham kross bo'ladi (bu ko'p talabani hayron qoldiradi).

Hozirgi haqiqiy jihozlarda Auto-MDIX degan imkoniyat bor: qurilma kabel turini o'zi aniqlab moslashadi, amalda istalgan kabel ishlayveradi. Talaba "uyda istalgan kabel ishlaydi-ku" desa — to'g'ri, lekin imtihon va Packet Tracer qoidani so'raydi.

Packet Tracer'da kabellar ko'rinishi:
- Copper Straight-Through — qora tutash chiziq;
- Copper Cross-Over — qora uzuq chiziq;
- Console — havorang chiziq (3-amaliyda kerak);
- chaqmoq belgisi (Automatically Choose Connection Type) — dastur kabelni o'zi tanlaydi. Talabalar uni yaxshi ko'radi, lekin darsda qo'lda tanlashni so'rang, aks holda qoidani o'rganmaydi.

**Kabel uchidagi uchburchaklar:**
- yashil — port ishlayapti;
- to'q sariq — port yoqilgan, lekin switch hali tekshiryapti;
- qizil — ulanish yo'q (kabel noto'g'ri yoki port o'chiq).

Nega to'q sariq? Switch yangi ulangan portni taxminan 30 soniya kuzatadi: tarmoqda halqa (aylana yo'l) paydo bo'lmadimi? Halqa bo'lsa, paketlar abadiy aylanib, tarmoqni to'xtatib qo'yadi. Bu tekshiruv STP (Spanning Tree Protocol) deyiladi. Bugun nomini aytish shart emas, "switch portni tekshiryapti" deyish yetarli. Kutmaslik uchun pastdagi **Fast Forward Time** tugmasini bosing — dastur vaqtni tezlashtiradi.

---

## 5. IP manzil va maska — faqat bugun kerakli qismi

IPv4 manzil — nuqta bilan ajratilgan to'rtta son, har biri 0 dan 255 gacha: `192.168.1.10`.

Maska manzilning qaysi qismi tarmoq raqami, qaysi qismi kompyuter raqami ekanini aytadi. `255.255.255.0` bo'lsa: birinchi uchta son — tarmoq, oxirgisi — kompyuter. Hayotiy o'xshatish: `192.168.1` — mahalla nomi, oxirgi son — uy raqami. Bir mahalladagilar bir-birinikiga to'g'ridan-to'g'ri boradi. Boshqa mahallaga borish uchun darvozadan chiqish kerak — tarmoqda bu darvoza **router**, uning manzili kompyuterda "Default Gateway" deb yoziladi. Bizda router yo'q, shuning uchun Gateway bo'sh qoladi. Router va boshqa tarmoqlar — ertangi 2-amaliyning mavzusi.

Bitta tarmoqda oxirgi son 1 dan 254 gacha bo'ladi. 0 — tarmoqning o'z nomi (`192.168.1.0`), 255 — "hammaga" degan manzil, ularni kompyuterga berib bo'lmaydi. Talaba `192.168.1.255` yozsa, Packet Tracer xato beradi.

Nega aynan `192.168.x.x`? Bu **xususiy** manzillar — uylar va ofislar ichida ishlatish uchun ajratilgan, Internetda ular yo'q. Uydagi Wi-Fi routeringiz ham telefoningizga `192.168.0.x` yoki `192.168.1.x` beradi. Talabalarga aytsangiz bo'ladi: "Uyda telefoningiz sozlamalarida Wi-Fi'ni bosib qarang, xuddi shunday manzil ko'rasiz."

Subnet Mask katagini bosganda `255.255.255.0` o'zi chiqadi — Packet Tracer `192.168...` manzili uchun odatiy maskani qo'yadi.

Ko'p uchraydigan xato: talaba bir kompyuterga `192.168.1.1`, ikkinchisiga `192.168.2.1` yozadi. Ular har xil "mahallada", router yo'q — ping ishlamaydi. Yana biri: ikki kompyuterga bir xil IP yozish. Ikkalasi ham IP'ni oladi, lekin tarmoq chalkashadi.

---

## 6. MAC manzil

MAC manzil — tarmoq kartasining zavodda yozilgan raqami, 12 ta o'n oltilik raqam (0–9 va A–F). Packet Tracer uni Cisco uslubida, uchta to'rtlik bilan ko'rsatadi: `0001.C7A3.5B01`. Windows'da xuddi shu manzil `00-01-C7-A3-5B-01`, ma'ruza slaydida `00:1A:2B:...` ko'rinishida edi. Yozilishi har xil, ma'nosi bir xil. Birinchi yarmi — ishlab chiqaruvchi kodi.

Nega ikkita manzil kerak? O'xshatish: kuryer xatni shaharning boshqa chekkasiga **uy manzili** (IP) bo'yicha olib boradi. Lekin binoga kirib, xatni qo'lga topshirganda u **odamning o'zini** taniydi (MAC). IP — "qayerga", MAC — "aynan kimga, shu xonaning ichida". Bitta xona (bitta LAN) ichida kadr MAC manzil bo'yicha yetkaziladi.

Har kompyuter Packet Tracer'da tasodifiy MAC oladi. Shuning uchun slayddagi MAC raqamlar sizdagidan farq qiladi — talabalarga ham shuni ayting. Bu topshiriqlarni tekshirishda ham asqotadi (11-bo'limga qarang).

---

## 7. ping

`ping` boshqa kompyuterga "u yerdamisan?" degan kichik xabar yuboradi (ICMP Echo Request) va "shu yerdaman" javobini (Echo Reply) kutadi. ICMP — tarmoqning xizmat xabarlari protokoli. Ping odatda 4 ta so'rov yuboradi.

Natijani o'qish:

```
Reply from 192.168.1.3: bytes=32 time<1ms TTL=128
```

- `Reply from` — javob keldi, aloqa bor.
- `bytes=32` — har so'rovda 32 bayt ma'lumot.
- `time<1ms` — javob 1 millisekunddan tez keldi. Haqiqiy Internetda, masalan, `ping google.com` 20–60 ms ko'rsatadi.
- `TTL=128` — paketning "umri". Har bir routerdan o'tganda bittaga kamayadi, 0 bo'lsa paket yo'q qilinadi — adashgan paket abadiy aylanib yurmasligi uchun. Windows kompyuterlar 128 dan boshlaydi. Bizda router yo'q, shuning uchun 128 o'zgarmaydi. Batafsil — 2-ma'ruzada.

Boshqa natijalar:
- `Request timed out` — javob kelmadi. Faqat birinchi qatorda bo'lsa — normal (8-bo'limda nega ekanini tushuntiraman). Hammasi shunday bo'lsa — IP, maska yoki kabelni tekshiring.
- `Destination host unreachable` — kompyuter yo'lni umuman topa olmadi (ko'pincha boshqa tarmoqqa gateway'siz ping qilinganda).
- `Invalid Command` — buyruq xato yozilgan.

Talabalarga uy vazifasi sifatida taklif qilsa bo'ladi: Windows'da Pusk → `cmd` → `ping google.com`, `ipconfig`, `arp -a`. Packet Tracer'dagi buyruqlar haqiqiy Windows'dagi bilan bir xil.

---

## 8. ARP — bugungi eng muhim tushuncha

Muammo: biz PC0 ga "192.168.1.3 ga ping qil" dedik. PC0 IP manzilni biladi, lekin xona ichida kadr MAC manzil bo'yicha yetkaziladi. PC0 esa 192.168.1.3 ning MAC manzilini bilmaydi.

Yechim — **ARP** (Address Resolution Protocol). PC0 butun tarmoqqa baqiradi: "192.168.1.3 kimda? MAC manzilingni 192.168.1.1 ga ayt." Bu xabar **hammaga** boradi (broadcast), qabul qiluvchi MAC sifatida maxsus manzil yoziladi: `FFFF.FFFF.FFFF` — "hammaga". Hamma eshitadi, lekin faqat 192.168.1.3 egasi javob beradi — faqat PC0 ning o'ziga. PC0 javobni **ARP jadvali**ga yozib qo'yadi va keyingi safar so'ramaydi.

Talabalarga shunday aytib bering: "Sinfga kirib 'Alisher kim?' deb so'rasangiz, hamma eshitadi, lekin qo'lini faqat Alisher ko'taradi. Endi u qayerda o'tirishini bilasiz, keyingi safar to'g'ridan-to'g'ri uning yoniga borasiz."

Mana shuning uchun ping'ning birinchi qatori ba'zan `Request timed out` bo'ladi: birinchi so'rov ARP javobini kutib qolib ketadi. Ikkinchi marta ping qilsangiz, ARP jadvalda manzil bor — 4 tadan 4 ta javob keladi.

`arp -a` — ARP jadvalini ko'rsatadi: IP manzil, unga mos MAC manzil va `dynamic` (o'zi o'rgangan). Simulation'da ARP'ni qayta ko'rsatmoqchi bo'lsangiz, jadvalni `arp -d` buyrug'i bilan tozalang yoki hali bir-biriga ping qilmagan kompyuterlarni tanlang (shuning uchun konspektda Simulation PC1 dan PC3 ga).

---

## 9. Switch qanday o'rganadi — MAC jadvali

Switch har bir kelgan kadrga qaraydi va **jo'natuvchining** MAC manzilini eslab qoladi: "bu MAC manzil Fa0/1 portda". Keyin **qabul qiluvchining** manzilini o'z jadvalidan qidiradi:
- topsa — kadrni faqat o'sha portga yuboradi;
- topmasa yoki kadr "hammaga" (ARP so'rovi kabi) bo'lsa — kirgan portdan boshqa hamma portlarga yuboradi.

O'xshatish: yangi ishga kelgan pochtachi birinchi kuni kimning qaysi xonada o'tirishini bilmaydi va xatni har bir xonaga olib kirib so'raydi. Bir-ikki kundan keyin hammani taniydi va xatni to'g'ridan-to'g'ri egasiga beradi. Hub esa hech qachon o'rganmaydigan pochtachi — har bir xatni har doim hamma xonaga olib kiradi.

`show mac address-table` natijasi:

```
Vlan    Mac Address       Type        Ports
   1    0001.c7a3.5b01    DYNAMIC     Fa0/1
   1    00d0.ba8e.4c21    DYNAMIC     Fa0/3
```

Vlan 1 — hamma portlar odatda 1-VLAN'da (VLAN — 4-amaliy mavzusi, hozir e'tibor bermang). DYNAMIC — switch o'zi o'rgangan. Ports — qaysi portda.

Jadval faqat trafik bo'lganda to'ladi: ping'dan oldin u bo'sh. Ping PC0 va PC2 orasida bo'lgani uchun jadvalda ikkita yozuv bo'ladi — talabalar "nega to'rtta emas?" deb so'rashi mumkin. Javob: "Qolgan ikki kompyuter hali hech narsa jo'natmadi, switch ularni ko'rmadi." Yozuv 5 daqiqa jimlikdan keyin o'chadi.

Packet Tracer'da buyruq xato bersa, eski yozilishini sinang: `show mac-address-table`.

---

## 10. Simulation rejimi

Realtime rejimida hamma narsa bir zumda bo'ladi. Simulation rejimida vaqt to'xtaydi: paket faqat siz tugmani bosganingizda bir qadam yuradi va har qadamda uni ochib ko'rish mumkin. Darsning eng ta'sirli qismi shu.

Simulation Panel'da (o'ng tomonda):
- **Event List** — sodir bo'lgan voqealar: vaqt, qaysi qurilmadan, qaysi qurilmaga, turi (ARP, ICMP). Har turning o'z rangi bor, konvertlar ham shu rangda.
- **Play Controls**: orqaga, Play (avtomatik yuradi), **Capture / Forward** (bir qadam). Bir qadamdan bosish yaxshiroq — har qadamni tushuntirishga ulgurasiz.
- **Edit Filters** / **Show All/None** — qaysi protokollarni ko'rsatish. Switch o'zi ham vaqti-vaqti bilan xizmat paketlari yuboradi (STP, CDP), ular chalg'itadi. Avval hammasini o'chiring, keyin faqat ARP va ICMP ni belgilang.
- **Reset Simulation** — hammasini boshidan.

Add Simple PDU — yopiq konvert belgisi (yangi versiyada yuqoridagi asboblar qatorida). Uni tanlab, avval jo'natuvchini, keyin qabul qiluvchini bosasiz. Bu bitta ping so'rovi. Natija pastki o'ng burchakdagi ro'yxatda: Last Status — **Successful** yoki **Failed**.

Darsda ko'riladigan ketma-ketlik (PC1 dan PC3 ga):
1. PC1 da ikkita voqea: ICMP (ping) va ARP. Ping kutib turadi, chunki MAC manzil noma'lum.
2. ARP so'rovi PC1 → switch.
3. Switch → PC0, PC2, PC3 (hammaga).
4. PC0 va PC2 so'rovni tashlab yuboradi (konvert yo'qoladi yoki ustida belgi chiqadi), PC3 ARP javobini yuboradi.
5. Javob switch orqali PC1 ga keladi.
6. Endi ICMP so'rov: PC1 → switch → faqat PC3.
7. ICMP javob: PC3 → switch → PC1. Ro'yxatda Successful.

Talabalarga 3-qadamda "hammaga" va 6-qadamda "faqat PC3 ga" degan farqni alohida ko'rsating — bu darsning asosiy xulosasi.

**PDU oynasi.** Konvertni (yoki Event List'dagi rangli kvadratchani) bosganda "PDU Information at Device: ..." oynasi ochiladi. **OSI Model** yorlig'ida ikki ustun: In Layers (qurilmaga kirgan paket) va Out Layers (chiqayotgan paket). Qatorlar:
- Layer 3: `IP Header Src. IP: 192.168.1.2, Dest. IP: 192.168.1.4` — jo'natuvchi va qabul qiluvchi IP; `ICMP Message Type: 8` — 8 bu so'rov, 0 bu javob.
- Layer 2: `Ethernet II Header 0001.xxxx >> 00D0.xxxx` — jo'natuvchi va qabul qiluvchi MAC.
- Layer 1: `Port(s): FastEthernet0`.

Switch'dagi konvertni ochsangiz, faqat Layer 1 va Layer 2 to'lgan bo'ladi — switch IP'ni o'qimaydi. Bu ma'ruzadagi "switch 2-sathda ishlaydi" degan gapning isboti. Shu joyni albatta ko'rsating.

Oynaning pastida 1, 2, 3 raqamli inglizcha izohlar bor — qurilma nima qilganini aytadi. Ko'p uchraydiganlari:
- "The device receives a frame..." — qurilma kadrni qabul qildi;
- "The frame's destination MAC address does not match..." / "...drops the frame" — kadr bu qurilmaga emas, tashlab yuborildi;
- "The ARP request's target IP address does not match the receiving port's IP address" — ARP so'rovi boshqa IP haqida, javob berilmaydi;
- "The switch floods the frame out of all ports except the receiving port" — switch kadrni hamma portga tarqatdi.

**Outbound PDU Details** yorlig'ida kadrning o'zi: Ethernet II maydonlari (DEST ADDR, SRC ADDR, TYPE), IP maydonlari (TTL 128, SRC IP, DST IP), ICMP (TYPE 8). Bu qiziqqan talabalar uchun, darsda bir ko'rsatib o'tish kifoya.

---

## 11. Mustaqil ish va topshiriq bo'yicha

Nega ikkita switch? Ikki sabab:
1. ARP so'rovi ikkinchi switch orqali ham hamma kompyuterlarga yetib borishini ko'rishadi.
2. SW1 ning MAC jadvalida Familiya-6 ning manzili `Gig0/1` portda chiqadi: switch uchun "uzoqdagi" kompyuter ikkinchi switch'ga olib boradigan port orqasida turadi. Bu VLAN va marshrutlashga ko'prik bo'ladi.

Familiya-1 dan Familiya-6 ga ping qilgandan keyin SW1 da kutiladigan natija: ikki qator — Familiya-1 ning MAC'i `Fa0/1` da, Familiya-6 ning MAC'i `Gig0/1` da.

**Topshiriqlarni tekshirishda ko'chirmani qanday sezish mumkin:**
- Har bir qurilmaning MAC manzili tasodifiy. Ikki talabaning skrinshotida bir xil MAC manzillar bo'lsa — bitta fayldan ko'chirilgan.
- IP manzillardagi N jurnal raqamiga mos kelmasa — boshqanikini olgan.
- Nomlarda familiya yo'q yoki boshqa familiya — 0.
- Skrinshot o'rniga AI yozgan "hisobot" va chizilgan sxema — baholanmaydi.

LMS'ga topshiriq hali joylanmagan. Siz ruxsat bersangiz, 12-hafta bo'limiga "12-amaliy mashg'ulot topshirig'i" sifatida joylanadi (matni — `topshiriq.md`).

---

## 12. Talabalar beradigan savollar va javoblar

**"Packet Tracer pullikmi?"** — Yo'q, bepul. Faqat netacad.com akkaunti kerak.

**"Telefonda ishlaydimi?"** — Yo'q, kompyuter yoki noutbuk kerak (Windows, macOS, Linux).

**"Haqiqiy tarmoqda ham shundaymi?"** — Ha. `ping`, `ipconfig`, `arp -a` Windows'da xuddi shunday ishlaydi, switch'lar ham xuddi shunday o'rganadi. Uyda o'z kompyuteringizda sinab ko'ring.

**"Switch va router farqi nima?"** — Switch bitta tarmoq ichida MAC manzil bo'yicha ishlaydi. Router tarmoqlarni bir-biriga ulaydi va IP manzil bo'yicha yo'l tanlaydi. Bugungi tarmoqda router kerak emas, chunki hamma bitta tarmoqda. Ertaga ikkita tarmoqni router bilan ulaymiz.

**"Uydagi Wi-Fi router nima — switchmi?"** — Bitta qutida uchta qurilma: router (Internet bilan uy tarmog'i orasida), switch (orqadagi 4 ta port) va Wi-Fi nuqtasi.

**"Nega birinchi ping javob bermadi?"** — Kompyuter avval ARP bilan MAC manzilni so'radi, birinchi so'rov shu payt kutib qoldi. Ikkinchi marta hammasi keladi.

**"Hub bugun ham ishlatiladimi?"** — Deyarli yo'q. U ma'lumotni hammaga yuborgani uchun sekin va xavfsiz emas.

**"MAC manzilni o'zgartirsa bo'ladimi?"** — Dastur orqali bo'ladi. Packet Tracer'da: Config → FastEthernet0 → MAC Address. Lekin odatda tegilmaydi.

**"Nega 192.168?"** — Bu ichki (xususiy) tarmoqlar uchun ajratilgan manzillar, uy va ofislarda shunday ishlatiladi.

**"Gateway nima, nega bo'sh?"** — Boshqa tarmoqqa chiqish eshigi, ya'ni router manzili. Bizda router yo'q. Ertaga to'ldiramiz.

**"Kompyuterlarga IP'ni avtomatik berib bo'lmaydimi?"** — Bo'ladi, buni DHCP qiladi (6-amaliyda). Bugun qo'lda beramiz, nima bo'layotganini tushunish uchun.

**"Kross kabel o'rniga to'g'risini ulasam nima bo'ladi?"** — Packet Tracer'da port qizil bo'lib qoladi. Haqiqiy zamonaviy jihozlarda ko'pincha ishlaydi, chunki ular kabel turini o'zi aniqlaydi.

Javobini bilmagan savolga: "Yaxshi savol. Hozir Packet Tracer'da sinab ko'ramiz" (sinab ko'rsa bo'ladigan bo'lsa) yoki "Aniq javobni keyingi darsda aytaman, eslatib qo'ying." Bu mutlaqo normal.

---

## 13. Biror narsa ishlamay qolsa

- **Packet Tracer qotib qolsa yoki yopilib ketsa** — qayta oching va bugun kechqurun saqlagan zaxira faylni oching (File → Open). Davom etasiz.
- **Ekran ulashish ishlamasa** — slaydlar bilan davom eting (sl. 11–19 da hamma qadamlar va kutilgan natijalar bor). Packet Tracer'i ishlayotgan bir talabaga taqdimotchi huquqini bering va u ekranini ko'rsatsin.
- **Talabalarning ko'pida Packet Tracer yo'q bo'lsa** — namoyishni sekinroq olib boring, mustaqil ishni qisqartiring, topshiriq muddatini eslating.
- **Internet uzilsa** — BBB qayta ulanadi, yozuv davom etadi. Qaytgach: "Qayerda to'xtagan edik?" deb so'rang.
- **Vaqt yetmasa** — Simulation (sl. 17–20) ni qisqartirmang, uning o'rniga nazariyani (sl. 5–8) tezroq o'ting va mustaqil ishni uyga qoldiring.

---

## Lug'at: o'zbekcha — inglizcha — ruscha

| O'zbekcha | Inglizcha (Packet Tracer'da) | Ruscha |
|---|---|---|
| lokal tarmoq | LAN | локальная сеть |
| switch, kommutator | switch | коммутатор |
| hub, konsentrator | hub | концентратор |
| router, marshrutizator | router | маршрутизатор |
| oxirgi qurilma | end device | конечное устройство |
| port | port, interface | порт, интерфейс |
| to'g'ri kabel | Copper Straight-Through | прямой кабель |
| kross kabel | Copper Cross-Over | перекрёстный кабель |
| IP manzil | IP address | IP-адрес |
| maska | subnet mask | маска подсети |
| asosiy shlyuz | default gateway | основной шлюз |
| MAC manzil | MAC address | MAC-адрес |
| hammaga yuborish | broadcast | широковещательная рассылка |
| kadr | frame | кадр |
| paket | packet | пакет |
| ARP jadvali | ARP table | ARP-таблица |
| MAC jadvali | MAC address table | таблица MAC-адресов |
| so'rov / javob | request / reply | запрос / ответ |
| javob kelmadi | request timed out | превышен интервал ожидания |
| sath | layer | уровень |
| inkapsulyatsiya | encapsulation | инкапсуляция |
| ish maydoni | workspace | рабочая область |
| voqealar ro'yxati | event list | список событий |
