---
id: TASK-9
title: 'KT 2-amaliy: IPv4 manzillash va subnetting (A4)'
status: In Progress
assignee:
  - '@bekzod'
  - '@claude'
created_date: '2026-12-08T14:53:00Z'
updated_date: '2026-12-11T22:08:00Z'
due_date: '2026-12-12'
labels:
  - amaliy
milestone: m-0
dependencies: []
references:
  - https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23369
priority: medium
ordinal: 80
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
**Dars:** shanba 12.12, 13:00–14:00 — BBB https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23369

**Dasturdan:** A4 manzillash prinsiplari, klassli manzillash, subnetting, VLSM.

**Namoyish:** ikkilik ↔ o'nlik, klasslar va xususiy diapazonlar, maska va prefiks, tarmoq/broadcast/hostlar soni (2^n−2); 192.168.10.0/24 ni 4 ga bo'lish; VLSM misoli; Packet Tracer'da router bilan 2 LAN (default gateway), ping.

**Variant:** jurnal № bo'yicha tarmoq va host talablari — subnetting jadvali + .pkt.

**Manba:** KT/3-dars/4-amaliy; nazariya — KT/6-dars (tarmoq sathi, IPv4).

**Materiallar:** KT/onlayn/2-amaliy/
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 @claude Konspekt: 60 daqiqalik reja, qadam-baqadam namoyish, kutilgan natija va tipik xatolar (konspekt.md)
- [x] #2 @claude Talaba topshirig'i (jurnal raqami bo'yicha variant) va qisqa slaydlar PDF
- [x] #3 @claude O'qituvchi uchun tayyorgarlik matni — hayotiy misollar bilan (tayyorgarlik.md) va dars paytida qarash uchun yo'riqnoma (yoriqnoma.pdf)
- [ ] #4 @bekzod Namoyishni Packet Tracer'da o'zingiz bajarib ko'rish
- [ ] #5 @bekzod @claude LMS'ga topshiriq yoki e'lon joylash (ruxsat bilan)
- [ ] #6 @bekzod Darsni BBB'da o'tish, yozib olish yoqilgan (12.12 13:00)
- [ ] #7 @claude Dars xulosasi va topshiriqlarni tekshirish
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 Materiallar dars oldidan tekshirildi
- [ ] #2 Dars xulosasi yozildi
<!-- DOD:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-11 · #1–#3 boshlandi (@bekzod so'rovi: ertangi darslar uchun materiallar, oldingilarga o'xshab — foydali, odam qilgandek, sodda). Konspekt, slaydlar (PPTX + PDF), topshiriq (jurnal № bo'yicha VLSM varianti), tayyorgarlik.md, yoriqnoma.pdf — KT/onlayn/2-amaliy/. Hisoblar Python ipaddress bilan tekshiriladi; Packet Tracer kompyuterda yo'q (TASK-1).

2026-12-11 · #1 tayyor: KT/onlayn/2-amaliy/konspekt.md (60 daq reja sl. bo'yicha; ikkilik, maska/prefiks, jadval, 4 ga bo'lish, VLSM; PT namoyishi: 2911 + 2×2960 + 4 PC, 192.168.10.0/26 va .64/26, gateway'siz ping ataylab, TTL=127, tracert, show ip interface brief / show ip route; so'rovnomalar B/C/C/B/B; tipik xatolar). #2 tayyor: topshiriq.md (192.168.N.0/24, N oxirgi raqami bo'yicha 10 xil VLSM qatori, router 2911 + 3 LAN, .pkt + jadval + 3 skrinshot, 100 ball, muddat 14.12 23:59) va slaydlar.pptx/.pdf (24 ta; generator KT/onlayn/make_slides_2amaliy.py). #3 tayyor: tayyorgarlik.md (ikkilik, maska, 'qaysi tarmoqda' usuli, teng bo'lish, VLSM, klasslar, router/gateway, namoyish nega shunday, kalit, savol-javoblar, B reja, lug'at) va yoriqnoma.pdf (2 bet: oqim, qadamlar, jadval, kutilgan natijalar, 10 variant kaliti, xatolar). Tekshirildi: hamma manzillar Python ipaddress bilan, slaydlar va PDF rasmga aylantirib ko'rildi. Packet Tracer'da ishga tushirib bo'lmadi (kompyuterda yo'q). Waiting for @bekzod: #4 namoyishni PT'da bajarib, namoyish_2-amaliy.pkt saqlash.
<!-- SECTION:NOTES:END -->
