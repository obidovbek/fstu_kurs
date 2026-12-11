---
id: TASK-10
title: 'MB 2-amaliy: Jadvallar, cheklovlar va ma''lumot kiritish (A3)'
status: To Do
assignee:
  - '@bekzod'
  - '@claude'
created_date: '2026-12-08T14:53:00Z'
updated_date: '2026-12-11T22:08:00Z'
due_date: '2026-12-12'
labels:
  - amaliy
milestone: m-1
dependencies: []
references:
  - https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23046
priority: medium
ordinal: 90
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
**Dars:** o'zbek guruh — shanba 12.12, 14:10 (BBB https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23046); D7, D5, D3 — seshanba 15.12, 13:00.

**Dasturdan:** A3 mini-loyiha uchun jadvallarni yaratish va to'ldirish (nazariya — M6).

**Namoyish:** CREATE DATABASE/TABLE, turlar, PK, FK (ON DELETE), UNIQUE, NOT NULL, CHECK, DEFAULT; ALTER, DROP; INSERT, UPDATE, DELETE.

**Variant:** o'z predmet sohasi jadvallari, har biriga 10 qator; .sql skript + skrinshot.

**Manba:** MB/3-dars/3-Amaliy.pdf; nazariya — MB/5-dars ma'ruzasi.

**Materiallar:** MB/onlayn/2-amaliy/
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 @claude Konspekt: 60 daqiqalik reja, qadam-baqadam namoyish, kutilgan natija va tipik xatolar (konspekt.md)
- [x] #2 @claude Talaba topshirig'i (jurnal raqami bo'yicha variant) va qisqa slaydlar PDF
- [x] #3 @claude O'qituvchi uchun tayyorgarlik matni — hayotiy misollar bilan (tayyorgarlik.md) va dars paytida qarash uchun yo'riqnoma (yoriqnoma.pdf)
- [ ] #4 @bekzod Namoyishni MBBT'da o'zingiz bajarib ko'rish
- [ ] #5 @bekzod @claude LMS'ga topshiriq yoki e'lon joylash (ruxsat bilan)
- [ ] #6 @bekzod Darsni BBB'da o'tish, yozib olish yoqilgan (12.12 14:10; D-guruhlar 15.12 13:00)
- [ ] #7 @claude Dars xulosasi va topshiriqlarni tekshirish
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 Materiallar dars oldidan tekshirildi
- [ ] #2 Dars xulosasi yozildi
<!-- DOD:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-11 · #1–#3 boshlandi (@bekzod so'rovi: ertangi darslar uchun materiallar, oldingilarga o'xshab). MB 1-amaliydagi 'Universitet' ER (5 jadval) dan CREATE TABLE; namoyish SQL'i PGlite (WASM PostgreSQL) bilan ishga tushirib tekshiriladi — Docker o'chiq, PostgreSQL yo'q (TASK-5).

2026-12-11 · #1–#3 bajarildi. MB/onlayn/2-amaliy/: konspekt.md; namoyish.sql (0–8-bloklar + B reja, PGlite PostgreSQL 19.0 da to'liq bajarildi: 7 ta ataylab xato kutilgandek, natija jadvallari yoriqnoma'ga ko'chirildi); topshiriq.md (variant = 1-amaliy mavzusi, 100 ball, muddat Du 14.12 12:00; MySQL'da FK alohida qatorda, onecompiler uchun skrinshot o'rnini bosuvchi); slaydlar.pptx + .pdf (22 ta, generator MB/onlayn/make_slides_2amaliy.py, PNG'da ko'rib chiqildi); tayyorgarlik.md (12 bo'lim + lug'at uz/en/ru); yoriqnoma.html → .pdf (2 bet). Kompyuterda PostgreSQL 19.0 (xizmat postgresql-x64-19 ishlayapti) va pgAdmin 9.19 borligi aniqlandi; sozlama: xabarlar inglizcha, datestyle 'iso, dmy' ('15.03.2006' sizda xato bermaydi — konspekt'da qayd). Waiting for @bekzod: #4 namoyish.sql ni pgAdmin'da sinov_univer bazasida bajarib ko'rish (parol sizda); #5 topshiriqni LMS'ga joylash — ruxsat kerak.
<!-- SECTION:NOTES:END -->
