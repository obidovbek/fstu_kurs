---
id: TASK-15
title: >-
  KT 3-amaliy: Switch va router CLI, Telnet-SSH, port security (A5, A9, A13,
  A15, A16)
status: To Do
assignee:
  - '@bekzod'
  - '@claude'
created_date: '2026-12-08T14:54:00Z'
updated_date: '2026-12-14T22:29:00Z'
due_date: '2026-12-15'
labels:
  - amaliy
milestone: m-0
dependencies: []
references:
  - https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23370
priority: medium
ordinal: 130
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
**Dars:** seshanba 15.12, 15:20–16:20 — BBB https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23370

**Dasturdan:** A5 kommutator CLI, A9 port security, A13 routerni dastlabki sozlash, A15 Telnet, A16 SSH.

**Namoyish:** CLI rejimlari; switch: hostname, enable secret, console/vty parol, banner, service password-encryption, SVI IP, copy run start; router: interfeys IP, no shutdown, show ip interface brief; SSH (ip domain-name, crypto key generate rsa, username, transport input ssh, login local); port security (maximum, sticky, violation shutdown) va sinov.

**Variant:** hostname = familiya, manzillar jurnal № bo'yicha; .pkt + SSH orqali kirilgan skrinshot.

**Manba:** KT/4-dars/5-amaliy, KT/8-dars/11-amaliy, KT/9-dars/12- va 13-amaliy, KT/13-dars/19-amaliy.

**Materiallar:** KT/onlayn/3-amaliy/
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 @claude Konspekt: 60 daqiqalik reja, qadam-baqadam namoyish, kutilgan natija va tipik xatolar (konspekt.md)
- [x] #2 @claude Talaba topshirig'i (jurnal raqami bo'yicha variant) va qisqa slaydlar PDF
- [x] #3 @claude O'qituvchi uchun tayyorgarlik matni — hayotiy misollar bilan (tayyorgarlik.md) va dars paytida qarash uchun yo'riqnoma (yoriqnoma.pdf)
- [ ] #4 @bekzod Namoyishni Packet Tracer'da o'zingiz bajarib ko'rish
- [ ] #5 @bekzod @claude LMS'ga topshiriq yoki e'lon joylash (ruxsat bilan)
- [ ] #6 @bekzod Darsni BBB'da o'tish, yozib olish yoqilgan (15.12 15:20)
- [ ] #7 @claude Dars xulosasi va topshiriqlarni tekshirish
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 Materiallar dars oldidan tekshirildi
- [ ] #2 Dars xulosasi yozildi
<!-- DOD:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-14 · #1–#3 tayyor (@claude): KT/onlayn/3-amaliy/ — slaydlar.pptx/pdf (33 ta, A/B juftlari, so'rovnomalar sl. 9 B, 14 A, 23 D, 31 C), packet-tracer.md (0–10-qadam, boshlash/tayyor .pkt), buyruqlar.txt (Paste uchun bloklar), konspekt.md, topshiriq.md (N va familiya, 100 ball, muddat Pa 17.12 23:59), yoriqnoma.pdf (3 bet), tayyorgarlik.md (~5 000 so'z). Buyruqlar PT 9.0.1 ma'lumotnomasi (2960, 2911), xabarlar PacketTracer.exe matnlari va eski LMS skrinshotlari bilan tekshirilgan; PT'da jonli yurgizilmagan — #4 da @bekzod bir marta bajarib ko'rsin.

2026-12-14 · LMS: KT 13-hafta -> '13-amaliy mashg'ulot topshirig'i' (cmid 23857, test 3484 oldida) yaratildi, BERKITILGAN; 13-Amaliy.pdf (8 bet, metodik qo'llanma) biriktirilgan, 100 ball, 1 fayl (ZIP), muddatsiz (matnda 17.12 23:59). Matn: KT/13-dars/topshiriq.txt. topshiriq.md va konspekt.md LMS nomlariga moslandi (Familiya_13-amaliy.zip).

2026-12-14 · cmid 23857 talabalarga ochildi (@bekzod ruxsati bilan), DOM'da tekshirildi: 13-bo'lim, berkitilgan emas.
<!-- SECTION:NOTES:END -->
