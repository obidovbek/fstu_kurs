---
id: TASK-14
title: 'MB 4-amaliy: JOIN, ichki so''rovlar, VIEW va indekslar (A5, A6)'
status: To Do
assignee:
  - '@bekzod'
  - '@claude'
created_date: '2026-12-08T14:54:00Z'
updated_date: '2026-12-14T21:51:00Z'
due_date: '2026-12-15'
labels:
  - amaliy
milestone: m-1
dependencies: []
references:
  - https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23048
priority: medium
ordinal: 120
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
**Dars:** o'zbek guruh — seshanba 15.12, 14:10 (BBB https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23048); D7, D5, D3 — payshanba 17.12, 14:10.

**Dasturdan:** A5 bir nechta jadvalni birlashtirish (JOIN), A6 katta jadval, indeks bilan va indekssiz so'rovlarni taqqoslash.

**Namoyish:** INNER/LEFT/RIGHT/FULL JOIN, ichki so'rov (IN, EXISTS, skalyar), VIEW; katta jadval (1 mln qator), EXPLAIN bilan indeks bilan va indekssiz taqqoslash.

**Variant:** 5 JOIN + 2 ichki so'rov + 1 VIEW + indeks taqqoslash skrinshoti.

**Manba:** MB/5-dars/5-Amaliy.pdf, MB/6-dars/6-hafta amaliy.pdf; MB/7-dars (indekslar ma'ruzasi).

**Materiallar:** MB/onlayn/4-amaliy/
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 @claude Konspekt: 60 daqiqalik reja, qadam-baqadam namoyish, kutilgan natija va tipik xatolar (konspekt.md)
- [x] #2 @claude Talaba topshirig'i (jurnal raqami bo'yicha variant) va qisqa slaydlar PDF
- [x] #3 @claude O'qituvchi uchun tayyorgarlik matni — hayotiy misollar bilan (tayyorgarlik.md) va dars paytida qarash uchun yo'riqnoma (yoriqnoma.pdf)
- [ ] #4 @bekzod Namoyishni MBBT'da o'zingiz bajarib ko'rish
- [ ] #5 @bekzod @claude LMS'ga topshiriq yoki e'lon joylash (ruxsat bilan)
- [ ] #6 @bekzod Darsni BBB'da o'tish, yozib olish yoqilgan (15.12 14:10; D-guruhlar 17.12 14:10)
- [ ] #7 @claude Dars xulosasi va topshiriqlarni tekshirish
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 Materiallar dars oldidan tekshirildi
- [ ] #2 Dars xulosasi yozildi
<!-- DOD:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-14 · #1–#3 tayyor (@claude): MB/onlayn/4-amaliy/ — slaydlar.pptx/pdf (43 ta, A/B juftlari, so'rovnomalar sl. 17 B, 28 B, 37 D, 42 B), namoyish.sql, pgadmin.md, konspekt.md, topshiriq.md (muddat Ju 18.12 23:59), yoriqnoma.pdf (3 bet), tayyorgarlik.md (~4 900 so'z). PostgreSQL so'rovlari PGlite'da tekshirilgan; MySQL qismlari tekshirilmagan.
<!-- SECTION:NOTES:END -->
