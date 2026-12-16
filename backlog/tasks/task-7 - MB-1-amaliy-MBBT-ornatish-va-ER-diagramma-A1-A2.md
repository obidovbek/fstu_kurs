---
id: TASK-7
title: 'MB 1-amaliy: MBBT o''rnatish va ER-diagramma (A1, A2)'
status: To Do
assignee:
  - '@bekzod'
  - '@claude'
created_date: '2026-12-08T14:53:00Z'
updated_date: '2026-12-12T08:13:00Z'
due_date: '2026-12-10'
labels:
  - amaliy
milestone: m-1
dependencies: []
references:
  - https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23045
priority: high
ordinal: 60
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
**Dars:** o'zbek guruh — payshanba 10.12, 15:20 (BBB https://lms.fstu.uz/mod/bigbluebuttonbn/view.php?id=23045); D7, D5, D3 — dushanba 14.12, 15:20 (kurs 36).

**Dasturdan:** A1 MB dasturlarini o'rnatish va sozlash, A2 draw.io'da ER-diagramma.

**Namoyish:** MBBT o'rnatish (PostgreSQL yoki MySQL) + DBeaver, birinchi baza; draw.io'da ER-diagramma (mohiyat, atribut, 1:N, M:N, crow's foot) — bitta predmet soha misolida.

**Variant:** 30 ta predmet sohadan jurnal № bo'yicha (MB/2-dars/topshiriq.txt); ER-diagramma (.drawio + PNG).

**Manba:** MB/1-dars/1-Amaliy.pdf, MB/2-dars/2-Amaliy.pdf.

**Materiallar:** MB/onlayn/1-amaliy/
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 @claude Konspekt: 60 daqiqalik reja, qadam-baqadam namoyish, kutilgan natija va tipik xatolar (konspekt.md)
- [x] #2 @claude Talaba topshirig'i (jurnal raqami bo'yicha variant) va qisqa slaydlar PDF
- [x] #3 @claude O'qituvchi uchun tayyorgarlik matni — hayotiy misollar bilan (tayyorgarlik.md) va dars paytida qarash uchun yo'riqnoma (yoriqnoma.pdf)
- [ ] #4 @bekzod Namoyishni MBBT'da o'zingiz bajarib ko'rish
- [ ] #5 @bekzod @claude LMS'ga topshiriq yoki e'lon joylash (ruxsat bilan)
- [ ] #6 @bekzod Darsni BBB'da o'tish, yozib olish yoqilgan (10.12 15:20; D-guruhlar 14.12 15:20)
- [ ] #7 @claude Dars xulosasi va topshiriqlarni tekshirish
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 Materiallar dars oldidan tekshirildi
- [ ] #2 Dars xulosasi yozildi
<!-- DOD:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-09 · #1: konspekt yozilmoqda (MB/onlayn/1-amaliy/konspekt.md). MBBT: PostgreSQL + pgAdmin (onlayn-reja tavsiyasi), zaxira — onecompiler.

2026-12-09 · #1 tayyor: MB/onlayn/1-amaliy/konspekt.md (60 daq reja, 5 so'rovnoma, pgAdmin namoyishi, draw.io 'Universitet' ER-misoli 5 mohiyat, tipik xatolar, topshiriq va 100 ballik mezon, muddat 12.12 14:00). SQL namoyishi ishga tushirib tekshirilmadi — Docker o'chiq, MBBT yo'q (TASK-5).

2026-12-09 · Foydalanuvchi so'rovi bilan (KT namunasida): MB/onlayn/1-amaliy/slaydlar.pdf (26 slayd, .html manba; 5 so'rovnoma, 'Universitet' ER-rasmi, 30 variant, topshiriq + 100 ballik mezon) va yoriqnoma.pdf (3 bet: dars oqimi, o'rnatish xatolari, tez javoblar, 30 variant uchun mohiyatlar va M:N shpargalkasi). Ochiq: #2 dagi alohida topshiriq matni (LMS uchun), #3 dagi tayyorgarlik.md.

2026-12-09 · Foydalanuvchi: 1-ma'ruza ham shu darsga qo'shildi (TASK-6). konspekt.md, slaydlar (35) va yoriqnoma (4 bet) birlashtirilgan dars uchun qayta yozildi: MB/MBBT/arxitektura, relyatsion model va kalitlar, normallashtirish (vedomost -> 5 jadval) -> ER/draw.io; o'rnatish uyga (shanbagacha). Tekshirildi: PDF'lar rasmga aylantirib ko'rildi.

2026-12-09 · Foydalanuvchi: ma'ruza va amaliyot alohida. 1-amaliy materiallari amaliyot-only holatiga qaytarildi (konspekt + 30 daqiqalik variant, slaydlar 26, yoriqnoma 3 bet); 1-ma'ruza alohida: MB/onlayn/1-maruza/ (TASK-6).

2026-12-09 · To'xtatildi: foydalanuvchi so'rovi bilan TASK-24 (1–2-dars qo'llanmasi) faol. Qolgan: #2 alohida LMS topshiriq matni, #3 tayyorgarlik.md.

2026-12-12 · Foydalanuvchi so'rovi: 1-amaliyni qayta ishlash — keraksizini olib tashlash, ko'proq hayotiy misollar, LeetCode misollari (sxemani o'qish -> ER, 595 birinchi so'rov), odam qilgandek. Slaydlar endi PPTX (pptx_kit, make_slides_1amaliy.py), konspekt, yoriqnoma, tayyorgarlik.md qayta yoziladi.

2026-12-12 · Qayta ishlandi (foydalanuvchi so'rovi): slaydlar.pptx + .pdf (28 sl., generator MB/onlayn/make_slides_1amaliy.py; olib tashlandi: 9 dars jadvali, ball taqsimoti, port/MBBT so'rovnomalari, 30 variant va baholash slaydlari, emoji; qo'shildi: Telegram/Click/Uzum/HEMIS/LMS misollari, Excel vs MBBT, LeetCode 595 birinchi so'rov, gapdagi otlar usuli, tez o'yin, hayotdagi oraliq jadvallar, LeetCode 183, 1280/181/1729 mustaqil, 1527 yomon loyiha). konspekt.md, namoyish.sql, topshiriq.md (LMS uchun), tayyorgarlik.md (LeetCode yechimlari bilan), yoriqnoma.pdf (3 bet) yangilandi. SQL PGlite (PG 19) da tekshirildi, LeetCode shartlari doocs/leetcode mirror'idan tekshirildi; slaydlar va PDF rasmga aylantirib ko'rildi. Eski slaydlar.html o'chirildi; foydalanuvchining mb-1-amaliy slide.pptx fayliga tegilmadi.
<!-- SECTION:NOTES:END -->
