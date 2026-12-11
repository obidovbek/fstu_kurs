---
id: TASK-24
title: 'MB: 1–2-dars qo''llanmasi talabalar uchun (eski LMS fayllari o''rniga)'
status: To Do
assignee:
  - '@claude'
  - '@bekzod'
created_date: '2026-12-09T22:01:00Z'
updated_date: '2026-12-10T18:09:00Z'
due_date: '2026-12-10'
labels:
  - tashkiliy
milestone: m-1
dependencies: []
priority: high
ordinal: 1210
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
**Nima:** MB/1-dars va MB/2-dars dagi eski LMS fayllari (1-maruza.pdf, 1-Amaliy.pdf, 2-Maruza.pdf, 2-Amaliy.pdf) asosida har dars uchun bittadan tartibli o'quv qo'llanma (PDF, A4) — eskirgan va ortiqcha joylarsiz, fan dasturining M1+A1 va M2+A2 mavzulari bo'yicha.

**Olib tashlanadi:** 2023-yilgi kurs ma'lumotlari, Access/FoxPro/Paradox, MySQL 5.6 + Windows 7 skrinshotlari, izohsiz rasmlar.
**To'g'rilanadi:** 3 sathli (ANSI/SPARC) va 3 pog'onali (mijoz-server) arxitektura aralashmasi; "Imtihon" misolidagi kalit va tur xatolari.
**Qo'shiladi:** PostgreSQL o'rnatish (onlayn darslar bilan bir xil), crow's foot + draw.io, test va lug'at.

**Materiallar:** MB/qollanma/
**Manba:** MB/1-dars, MB/2-dars; fan dasturi (MB/Malumotlar bazasi oquv dasturi (kechki).docx).
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 @claude 1-dars qo'llanmasi: MB asoslari (M1) + MBBT o'rnatish (A1), PDF
- [x] #2 @claude 2-dars qo'llanmasi: arxitektura va modellashtirish (M2) + ER-diagramma (A2), PDF
- [ ] #3 @bekzod Ko'rib chiqish va tasdiqlash
- [ ] #4 @bekzod @claude LMS'ga joylash (1- va 2-hafta bo'limlariga, ruxsat bilan)
<!-- AC:END -->

## Definition of Done
<!-- DOD:BEGIN -->
- [ ] #1 Materiallar dars oldidan tekshirildi
- [ ] #2 Dars xulosasi yozildi
<!-- DOD:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
2026-12-09 · #1/#2: generator MB/qollanma/make_qollanma.py yozildi (HTML → Edge PDF, A4, SVG rasmlar). 1-dars: M1 ma'ruza + A1 PostgreSQL o'rnatish; 2-dars: M2 + A2 ER (crow's foot, draw.io, to'g'rilangan Imtihon misoli, 30 variant). Endi PDF chiqarib tekshirilmoqda.

2026-12-09 · #1/#2 bajarildi: MB/qollanma/1-dars_qollanma.pdf (9 bet) va 2-dars_qollanma.pdf (9 bet); generator make_qollanma.py. Tekshirildi: har bet ko'rildi, jadval sarlavhasi bet oxirida yolg'iz qolmaydi (thead), ma'ruza va amaliy qismlar alohida betdan boshlanadi, test javoblari oxirida. Adabiyotlar fan dasturidan (Zokirov–Sobirov 2026, Dilshodov 2025, Burxonova 2025). LMS'ga hech narsa yuklanmagan. Keyingi: #3 @bekzod ko'rib chiqadi.

2026-12-10 · To'xtatildi: ertangi (11.12) KT darslari tayyorgarligi uchun TASK-8 faol. Waiting for @bekzod: 1-dars va 2-dars qo'llanmalarini ko'rib chiqish (#3).
<!-- SECTION:NOTES:END -->
