---
id: TASK-15
title: >-
  KT 3-amaliy: Switch va router CLI, Telnet-SSH, port security (A5, A9, A13,
  A15, A16)
status: In Progress
assignee:
  - '@bekzod'
  - '@claude'
created_date: '2026-12-08T14:54:00Z'
updated_date: '2026-12-15T18:28:00Z'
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
- [x] #8 @claude 2-versiya: oddiydan murakkabga A/B misollar (2-amaliy v2 va MB'dagidek) — KT/onlayn/3-amaliy/2-versiya/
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

2026-12-15 · #4 boshlandi: @bekzod 3-amaliy namoyishini Packet Tracer'da kichik misollar bilan, eng soddasidan (2-amaliydagidek): 1) switch CLI rejimlari, hostname, enable secret → 2) konsol paroli, banner, saqlash → 3) switch'ga IP → 4) Telnet → 5) router + default-gateway → 6) SSH → 7) port security. @claude har misolni beradi, @bekzod bajarib natijani aytadi.

2026-12-15 · Waiting for @bekzod: 1-misolni Packet Tracer'da bajarish (bitta 2960: Switch> → enable → configure terminal → hostname SW1 → enable secret class → end → exit; tekshirish: enable → Password: class → SW1#) va natijani aytish. Keyingisi — 2-misol (konsol paroli, banner, saqlash).

2026-12-15 · #4: 1-misol (rejimlar, hostname, enable secret) @bekzod'da ishladi. 2-misol berildi: no ip domain-lookup, konsol paroli, service password-encryption, banner motd, copy running-config startup-config.

2026-12-15 · #8 boshlandi: @bekzod so'rovi bilan 3-amaliyning 2-versiyasi (v1 tegilmaydi): darajalar, A/B misollar, 'Xatoni toping', konspekt, yo'riqnoma.

2026-12-15 · #8 done. KT/onlayn/3-amaliy/2-versiya/: slaydlar.pptx/.pdf (41 slayd: 7 daraja, 13 ta A/B misol — A'da buyruq o'rnida «?», B'da sariq javob; 2 ta 'Xatoni toping', 3 so'rovnoma), buyruqlar.txt, konspekt.md (60 daq. + 30 daq. varianti), yoriqnoma.pdf (2 bet), topshiriq.md (muddat 22.12). Generator: KT/onlayn/make_slides_3amaliy_v2.py. Tekshirildi: slaydlar PNG'da ko'rildi, manzillar ipaddress bilan, slayd raqamlari konspekt/yo'riqnoma/topshiriqda mos. v1 tegilmagan. LMS 13-amaliy matnida hali v1 slayd raqamlari va 17.12 muddati.
<!-- SECTION:NOTES:END -->
