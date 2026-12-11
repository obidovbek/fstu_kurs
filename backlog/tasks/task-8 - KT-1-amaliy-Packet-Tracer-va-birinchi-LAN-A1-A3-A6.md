---
id: TASK-8
title: 'KT 1-amaliy: Packet Tracer va birinchi LAN (A1-A3, A6)'
status: To Do
assignee:
  - '@bekzod'
  - '@claude'
created_date: '2026-12-08T14:53:00Z'
updated_date: '2026-12-11T21:12:00Z'
due_date: '2026-12-11'
labels:
  - amaliy
milestone: m-0
dependencies: []
references:
  - https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23368
priority: medium
ordinal: 70
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
**Dars:** juma 11.12, 13:00–14:00 — BBB https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23368

**Dasturdan:** A1 simulyatorlar, A2 Packet Tracer o'rnatish, A3 interfeys va qurilmalar, A6 LAN loyihalash.

**Namoyish:** 1 switch (2960) + 4 PC, 192.168.1.0/24, ping; Simulation rejimida ARP va ICMP paketlari, PDU ichida OSI sathlari.

**Variant:** 2 switch + 6 PC, tarmoq 192.168.<jurnal №>.0/24, PC nomlarida familiya; .pkt + skrinshot.

**Manba:** KT/1-dars/1-amaliy, KT/2-dars/2- va 3-amaliy, KT/4-dars/6-amaliy.

**Materiallar:** KT/onlayn/1-amaliy/
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 @claude Konspekt: 60 daqiqalik reja, qadam-baqadam namoyish, kutilgan natija va tipik xatolar (konspekt.md)
- [x] #2 @claude Talaba topshirig'i (jurnal raqami bo'yicha variant) va qisqa slaydlar PDF
- [x] #3 @claude O'qituvchi uchun tayyorgarlik matni — hayotiy misollar bilan (tayyorgarlik.md) va dars paytida qarash uchun yo'riqnoma (yoriqnoma.pdf)
- [ ] #4 @bekzod Namoyishni Packet Tracer'da o'zingiz bajarib ko'rish
- [ ] #5 @bekzod @claude LMS'ga topshiriq yoki e'lon joylash (ruxsat bilan)
- [ ] #6 @bekzod Darsni BBB'da o'tish, yozib olish yoqilgan (11.12 13:00)
- [ ] #7 @claude Dars xulosasi va topshiriqlarni tekshirish
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 Materiallar dars oldidan tekshirildi
- [ ] #2 Dars xulosasi yozildi
<!-- DOD:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-10 · #1–#3 boshlandi (@bekzod so'rovi: ertangi darslar uchun hamma kerakli narsa, AI yozgandek emas — oddiy, kerakli, tushunarli). Konspekt, slaydlar (PPTX + PDF), topshiriq, tayyorgarlik.md, yoriqnoma.pdf — KT/onlayn/1-amaliy/. Packet Tracer kompyuterda hali yo'q (TASK-1).

2026-12-10 · #1 tayyor: KT/onlayn/1-amaliy/konspekt.md (60 daq reja sl. bo'yicha, namoyish 1–4-qadam, kutilgan natijalar, so'rovnoma javoblari B/B/C/B, tipik xatolar jadvali). #2 tayyor: topshiriq.md (variant N = jurnal №, 192.168.N.0/24, 2 switch + 6 PC, .pkt + 4 skrinshot, 100 ball, muddat 13.12 23:59) va slaydlar.pptx/.pdf (24 ta, oddiy uslub: oq fon, emoji yo'q, PowerPoint'da tahrirlanadi). PDF rasmga aylantirib tekshirildi. Generator: KT/onlayn/make_slides_1amaliy.py + pptx_kit.py.

2026-12-10 · #3 tayyor: tayyorgarlik.md (~3000 so'z, oddiy tilda: katta rasm va 5 asosiy fakt, PT o'rnatish (faqat netacad.com), kabellar va chiroq ranglari, IP va niqob, MAC, ping/TTL, ARP, switch MAC jadvali, Simulation va PDU oynasi, variant va ko'chirmani aniqlash, savol-javoblar, B reja, uz/en/ru lug'at) va yoriqnoma.pdf (2 bet: darsdan oldin ro'yxat, vaqt jadvali + so'rovnoma javoblari, namoyish 1–4-qadam, kutilgan natija, xatolar jadvali, tezkor javoblar). PDF rasmga aylantirib tekshirildi. Keyingi: #4 @bekzod — PT o'rnatib namoyishni bir marta bajarib ko'rish, namoyish_1-amaliy.pkt zaxira fayl saqlash.

2026-12-11 · To'xtatildi: 12.12 darslari tayyorgarligi (TASK-9 KT 2-amaliy, TASK-10 MB 2-amaliy) faol. Waiting for @bekzod: 11.12 dagi dars o'tdimi (#6) va topshiriq LMS'ga joylansinmi (#5).
<!-- SECTION:NOTES:END -->
