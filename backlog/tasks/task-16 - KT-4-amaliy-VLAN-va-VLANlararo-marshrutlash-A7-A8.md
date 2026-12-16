---
id: TASK-16
title: 'KT 4-amaliy: VLAN va VLANlararo marshrutlash (A7, A8)'
status: To Do
assignee:
  - '@bekzod'
  - '@claude'
created_date: '2026-12-08T14:54:00Z'
updated_date: '2026-12-15T15:27:00Z'
due_date: '2026-12-16'
labels:
  - amaliy
milestone: m-0
dependencies: []
references:
  - https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23371
priority: medium
ordinal: 140
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
**Dars:** chorshanba 16.12, 13:00–14:00 — BBB https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23371

**Dasturdan:** A7 VLAN loyihalash va sozlash, A8 Inter-VLAN routing.

**Namoyish:** VLAN = alohida broadcast domen; VLAN yaratish va nom berish, access portlar, trunk (802.1Q), show vlan brief; router-on-a-stick: g0/0.10 sub-interfeyslar, encapsulation dot1Q, PC gateway; VLANlar o'rtasida ping.

**Variant:** VLAN raqamlari va manzillar jurnal № bo'yicha; .pkt + skrinshot.

**Manba:** KT/5-dars/7-amaliy (Inter-VLAN uchun LMS'da alohida fayl yo'q).

**Materiallar:** KT/onlayn/4-amaliy/
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 @claude Konspekt: 60 daqiqalik reja, qadam-baqadam namoyish, kutilgan natija va tipik xatolar (konspekt.md)
- [x] #2 @claude Talaba topshirig'i (jurnal raqami bo'yicha variant) va qisqa slaydlar PDF
- [x] #3 @claude O'qituvchi uchun tayyorgarlik matni — hayotiy misollar bilan (tayyorgarlik.md) va dars paytida qarash uchun yo'riqnoma (yoriqnoma.pdf)
- [ ] #4 @bekzod Namoyishni Packet Tracer'da o'zingiz bajarib ko'rish
- [ ] #5 @bekzod @claude LMS'ga topshiriq yoki e'lon joylash (ruxsat bilan)
- [ ] #6 @bekzod Darsni BBB'da o'tish, yozib olish yoqilgan (16.12 13:00)
- [ ] #7 @claude Dars xulosasi va topshiriqlarni tekshirish
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 Materiallar dars oldidan tekshirildi
- [ ] #2 Dars xulosasi yozildi
<!-- DOD:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-15 · #1–#3 boshlandi (@claude, @bekzod so'rovi: keyingi KT darsiga tayyorgarlik — 3-amaliy kabi to'liq to'plam). Buyruqlar va xabarlar PT 9.0.1 ma'lumotnomasi (CLI_switchIOS, CLI_routerIOS15), PacketTracer.exe satrlari va KT/5-dars/7-amaliy skrinshotlari bilan tekshirilmoqda.

2026-12-15 · #1–#3 tayyor (@claude): KT/onlayn/4-amaliy/ — slaydlar.pptx/pdf (26 ta, A/B juftliklar; so'rovnomalar: sl.10 B, 15 C, 22 A, 25 D), buyruqlar.txt, packet-tracer.md (kechqurun: 4-amaliy_boshlash.pkt va _tayyor.pkt; darsda 0–8-qadam), konspekt.md (60 daq reja), topshiriq.md (variant: VLAN 100+N/200+N/300+N, 10.N.1-3.0/24, mehmonlar VLAN'i bilan; muddat Ju 18.12 23:59; fayl Familiya_VLAN.zip), yoriqnoma.pdf (3 bet), tayyorgarlik.md (~4,8 ming so'z). So'rovnoma 3: gateway bo'sh varianti (xato gateway'da proxy ARP javobni buzishi mumkin edi). Keyingi: #4 @bekzod — kechqurun PT'da 0–7-qadam; #5 — LMS joyi va nomi hal qilinmagan (13-haftada 23857 = 3-amaliy topshirig'i).
<!-- SECTION:NOTES:END -->
