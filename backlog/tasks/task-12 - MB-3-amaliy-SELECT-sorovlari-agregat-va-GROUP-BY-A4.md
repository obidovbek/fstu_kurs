---
id: TASK-12
title: 'MB 3-amaliy: SELECT so''rovlari, agregat va GROUP BY (A4)'
status: To Do
assignee:
  - '@bekzod'
  - '@claude'
created_date: '2026-12-08T14:53:00Z'
updated_date: '2026-12-13T21:35:00Z'
due_date: '2026-12-14'
labels:
  - amaliy
milestone: m-1
dependencies: []
references:
  - https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23047
priority: medium
ordinal: 100
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
**Dars:** o'zbek guruh — dushanba 14.12, 14:10 (BBB https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23047); D7, D5, D3 — chorshanba 16.12, 16:30.

**Dasturdan:** A4 SELECT so'rovlari, saralash, WHERE, AND, OR, NOT (nazariya — M7).

**Namoyish:** SELECT, WHERE (AND/OR/NOT, IN, BETWEEN, LIKE, IS NULL), ORDER BY, LIMIT, DISTINCT, COUNT/SUM/AVG/MIN/MAX, GROUP BY, HAVING.

**Variant:** o'z bazasida 10 ta so'rov; .sql + natija skrinshoti.

**Manba:** MB/4-dars/4-Amaliy.pdf; MB/6-dars (SELECT ma'ruzasi).

**Materiallar:** MB/onlayn/3-amaliy/
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 @claude Konspekt: 60 daqiqalik reja, qadam-baqadam namoyish, kutilgan natija va tipik xatolar (konspekt.md)
- [x] #2 @claude Talaba topshirig'i (jurnal raqami bo'yicha variant) va qisqa slaydlar PDF
- [x] #3 @claude O'qituvchi uchun tayyorgarlik matni — hayotiy misollar bilan (tayyorgarlik.md) va dars paytida qarash uchun yo'riqnoma (yoriqnoma.pdf)
- [ ] #4 @bekzod Namoyishni MBBT'da o'zingiz bajarib ko'rish
- [ ] #5 @bekzod @claude LMS'ga topshiriq yoki e'lon joylash (ruxsat bilan)
- [ ] #6 @bekzod Darsni BBB'da o'tish, yozib olish yoqilgan (14.12 14:10; D-guruhlar 16.12 16:30)
- [ ] #7 @claude Dars xulosasi va topshiriqlarni tekshirish
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 Materiallar dars oldidan tekshirildi
- [ ] #2 Dars xulosasi yozildi
<!-- DOD:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-13 · #1–#3 boshlandi (@bekzod so'rovi: 3-amaliy materiallari — tushunarli, foydali, qiziqarli, hayotiy, AI emas odam qilgandek). Uslub — MB 1-amaliy (12.12): PPTX slaydlar (pptx_kit), LeetCode SQL 50 misollari. Demo baza — onlayn do'kon buyurtmalari (bitta jadval, 30 qator, alohida familiya_dokon bazasida, uy vazifasidagi jadvallarga tegmaydi). LeetCode shartlari doocs/leetcode mirror'idan olindi; SQL PGlite (PostgreSQL 19.0) da tekshiriladi.

2026-12-13 · #1–#3 bajarildi: MB/onlayn/3-amaliy/ — konspekt.md (60 daq reja sl. bo'yicha, bloklar va kutilgan natijalar, tipik xatolar, 30 daq variant), namoyish.sql (12 blok + L-blok LeetCode jadvallari; PGlite PG 19.0 da to'liq bajarildi: 65 buyruq, faqat 4 ta ataylab xato), slaydlar.pptx/.pdf (31 ta, generator MB/onlayn/make_slides_3amaliy.py; so'rovnoma javoblari C, B, D, A), topshiriq.md (o'z jadvallarida 10 so'rov + 4 skrinshot, 100 ball, muddat Cho 16.12 23:59 — kerak bo'lsa o'zgartiring), tayyorgarlik.md (~5 ming so'z: har slayd bo'yicha tushuntirish, LeetCode 1757/584/620/1729/596/2356 + uyga 1148/1683/182/586 + 1141/176/619 yechimlari, lug'at, 15 fakt), yoriqnoma.pdf (3 bet). D-guruhlar (kurs 36, rus) versiyasi tayyorlanmagan.
Waiting for @bekzod: #4 — bugun kechqurun pgAdmin'da karimov_dokon bazasini ochib, L-blokni va 1–12-bloklarni bajarib ko'rish, keyin DROP TABLE buyurtma; #5 — topshiriq.md ni LMS'ga joylash uchun ruxsat (talabalarga ko'rinadi).

2026-12-13 · 2-versiya boshlandi (@bekzod so'rovi: hozirgisi qolsin, boshqa versiya — 2-amaliydagi Universitet bazasi: fakultet, guruh, talaba, fan, baho, to'ldirilgan jadvallar; har misol ketma-ket slaydlarda: ma'lumot → kerakli natija → qanday qilinadi; murakkab mavzularda ko'proq misol). Papka: MB/onlayn/3-amaliy/2-versiya/. Baholash shkalasi fan dasturidan: 60–69 → 3, 70–89 → 4, 90–100 → 5; 6 kredit = 180 soat.

2026-12-13 · 2-versiya tayyor: MB/onlayn/3-amaliy/2-versiya/ — slaydlar.pptx/.pdf (55 ta; har misol ikki slaydda: A — ma'lumot va kerakli natija, B — so'rov; so'rovnoma javoblari: sl. 19 C, 28 B, 47 D, 54 A), namoyish.sql (1–12-bloklar; baza familiya_univer2: 2-amaliydagi 5 jadval, 12 talaba, 24 baho), konspekt.md (60 daq reja, 9 ta chat joyi, pgAdmin'ga 5 marta, tipik xatolar, ../tayyorgarlik.md bo'limlari xaritasi), yoriqnoma.pdf (3 bet), topshiriq.md (1-versiya bilan bir xil; namuna va LeetCode bo'limi moslangan, 'Universitet bazasi kirmaydi' eslatmasi). Generator MB/onlayn/make_slides_3amaliy_v2.py; 63 so'rov va xato matnlari PGlite (PG 19.0) da tekshirildi. Qaysi versiyada o'tishni @bekzod tanlaydi; 2-versiya tanlansa #4 — karimov_univer2 bazasida 1–12-bloklar, oxirida DROP.
<!-- SECTION:NOTES:END -->
