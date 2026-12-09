# MB 1-ma'ruza — MB asoslari, relyatsion model va normallashtirish

**Qachon:** payshanba, 10.12.2026, 15:20 · BigBlueButton (kurs 19). Ma'ruza dushanba kuni o'tmay qolgan, shuning uchun 1-amaliyot bilan bir kunda o'tiladi: avval ma'ruza, keyin amaliyot (`MB/onlayn/1-amaliy/`). D7, D5, D3 guruhlar uchun vaqti hali aniqlanmagan.
**Dasturdan:** M1 (MB va MBBT, fayl tizimidan farqi) · M2 (arxitektura, modellar, modellashtirish bosqichlari) · M3 (relyatsion model, kalitlar, yaxlitlik, relyatsion algebra asoslari) · M4 (anomaliyalar, funksional bog'liqlik, 1NF–BCNF).
**Slaydlar:** `slaydlar.pdf` (29) · **dars paytida:** `yoriqnoma.pdf`.

**Maqsad:** dars oxirida talaba 3 narsani bilsin:
1. MB nega kerak (Excel'dan farqi) va MBBT nima qiladi.
2. Relyatsion modelning tili va kalit turlari (PK, FK, potensial, alternativ, tarkibiy).
3. "Yomon" jadvalni 1NF → 2NF → 3NF bo'yicha qanday bo'lish kerak.

> **Sizga eslatma:** eng muhim blok — **normallashtirish (32–53)**. Uning natijasida chiqadigan 5 jadval amaliyotda ER-diagramma qilib chiziladi, shuning uchun uni qisqartirmang. Vaqt yetmasa 8, 11 va 15-slaydlarni (MBBT vazifalari, tasnif, relyatsion algebra) bir gap bilan o'tib keting.

### Ma'ruza va amaliyot bitta soatga to'g'ri kelsa — 30 daqiqalik variant
- sl. 1–3, 5–7, 10, 14, 16 — 10 daqiqa;
- sl. 18–23, 25 — 15 daqiqa;
- sl. 26 va 29 — 5 daqiqa.

Qolgan slaydlar (MBBT vazifalari, server/mijoz, tasnif, modellar, relyatsion algebra, BCNF, test savollari) o'tkazib yuboriladi: LMS'dagi 1–4-hafta ma'ruzalarida va 2-ma'ruzada bor. Amaliyot ham 30 daqiqalik variantda o'tadi (`1-amaliy/konspekt.md`).

---

## Vaqt rejasi (60 daqiqa)

| Vaqt | Slayd | Blok | Natija |
|---|---|---|---|
| 0–5 | 1–4 | Kirish | Reja, nega bugun ikki dars |
| 5–20 | 5–13 | 1. MB va MBBT | Tushunchalar, Excel'dan farqi, MBBT vazifalari, 3 sath, tasnif, modellar |
| 20–32 | 14–17 | 2. Relyatsion model | Terminlar, relyatsion algebra, kalitlar, yaxlitlik |
| 32–53 | 18–26 | **3. Normallashtirish (ASOSIY)** | Anomaliyalar, FB, 1NF, 2NF, 3NF, BCNF |
| 53–60 | 27–29 | Test savollari va xulosa | Yakuniy test uslubidagi 2 savol |

Har blok oxirida BBB so'rovnoma (Polling) bor, u davomat ham bo'ladi.

---

## 0–5 daqiqa · Kirish (sl. 1–4)

- "Assalomu alaykum. Dushanbadagi ma'ruza qolib ketdi, shuning uchun bugun avval ma'ruza, keyin amaliyot. Ma'ruzada nazariya, amaliyotda shu nazariyani o'z qo'lingiz bilan chizasiz."
- Reja (sl. 2): 9 ta dars. Baholash: joriy 30, oraliq 20, yakuniy 50.
- Bugun 3 mavzu (sl. 3): MB va MBBT · relyatsion model · normallashtirish.
- **So'rovnoma 0 (sl. 4):** "MB bilan qanchalik tanishsiz?" — SQL yozganman / faqat Excel / umuman ishlamaganman.

## 5–20 daqiqa · 1-blok: MB va MBBT (sl. 5–13)

**Sl. 5 — Asosiy tushunchalar.**
- **Ma'lumot** — belgilar ("86").
- **Axborot** — ularning ma'nosi ("Karimov MB'dan 86 oldi").
- Tizimlashtirilgan ma'lumot (jadval) va tizimlashtirilmagan ma'lumot (matn, rasm).
- **Axborot tizimi** = MB + dastur + odamlar (LMS, Hemis, bank). "MB — axborot tizimining yuragi."

**Sl. 6 — Nega Excel yetmaydi.** Ta'rif: *MB — bitta predmet sohaga oid, tizimlashtirilgan va o'zaro bog'langan ma'lumotlar to'plami.*
- Excel'ning 5 muammosi: takrorlanish, xato ma'lumot ("yuz" ball), bir vaqtda ishlash, ruxsat, hajm.
- Savol bering: "LMS Excel'da bo'lsa, 100 o'qituvchi bir vaqtda baho qo'ya olarmidi?"

**Sl. 7–8 — MBBT va uning 6 vazifasi.**
- MBBT — server-dastur: PostgreSQL, MySQL, Oracle, MS SQL, SQLite.
- 6 vazifasi:
  - ta'riflash — DDL, `CREATE`;
  - ishlov berish — DML, `INSERT`/`SELECT`;
  - yaxlitlik — `CHECK`, `FOREIGN KEY`;
  - xavfsizlik — DCL, `GRANT`;
  - bir vaqtda ishlash — tranzaksiya;
  - tiklash — backup.
- "Har birini keyingi amaliyotlarda qo'lda qilasiz."

**Sl. 9 — Server va mijoz.** PostgreSQL (server, port 5432) ↔ pgAdmin (mijoz). "Telegram serveri va Telegram ilovasi kabi."

**Sl. 10 — 3 sathli arxitektura (ANSI/SPARC).**
- **Tashqi** — har foydalanuvchining ko'rinishi: talaba, dekanat, buxgalteriya.
- **Konseptual** — butun baza.
- **Ichki** — diskdagi fayllar va indekslar.
- Foydasi — mustaqillik:
  - mantiqiy: jadvalga ustun qo'shilsa, ilova buzilmaydi;
  - fizik: baza boshqa diskka ko'chsa, SQL o'zgarmaydi.
- Pog'onalar: 1 — lokal (SQLite) · 2 — mijoz-server · 3 — brauzer, veb-server va MB (LMS).

**Sl. 11 — Tasnif.**
- Model bo'yicha.
- Saqlash joyi: markazlashgan yoki taqsimlangan (bank filiallari).
- Kirish usuli: lokal yoki tarmoq orqali.
- Ma'lumot turi: faktografik yoki hujjatli.

**Sl. 12 — Modellar.**
- Ierarxik (papkalar, IBM IMS).
- Tarmoq.
- **Relyatsion** (1970, E. F. Codd) — bugungi asosiy model.
- NoSQL (MongoDB, Redis).
- Modellashtirish bosqichlari: konseptual (ER) → mantiqiy (jadvallar) → fizik (aniq MBBT).

**So'rovnoma 1 (sl. 13):** jadvallarda saqlaydigan model → **C) Relyatsion**.

## 20–32 daqiqa · 2-blok: Relyatsion model (sl. 14–17)

**Sl. 14 — Jadval tili.**
- Relyatsiya = jadval · kortej = qator · atribut = ustun.
- Domen = ruxsat etilgan qiymatlar (ball: 0–100).
- Daraja = ustunlar soni · quvvat = qatorlar soni.
- 3 qoida: qatorlar tartibi muhim emas; ikki bir xil qator bo'lmaydi; har katakda bitta qiymat.

**Sl. 15 — Relyatsion algebra.**
- Tanlash σ (qatorlar) → `WHERE`.
- Proyeksiya π (ustunlar) → `SELECT ustun`.
- Birlashtirish ⋈ → `JOIN`.
- ∪ ∩ − → `UNION`, `INTERSECT`, `EXCEPT`.
- Dekart ko'paytma × → `CROSS JOIN`.
- "Har SQL so'rov — shu amallar ketma-ketligi."

**Sl. 16 — Kalitlar** (Talaba: talaba_id, pasport, familiya, telefon, guruh_id):

| Kalit | Ma'nosi | Misol |
|---|---|---|
| Super | qatorni yagona aniqlaydigan istalgan to'plam | {talaba_id, familiya} |
| Potensial (nomzod) | minimal super kalit | talaba_id, pasport |
| Birlamchi (PK) | tanlangan nomzod | talaba_id |
| Alternativ | tanlanmay qolgan nomzod | pasport |
| Tashqi (FK) | boshqa jadval PK'siga havola | guruh_id → Guruh |
| Tarkibiy | 2 va undan ortiq ustundan iborat | (talaba_id, fan_id) |

- **Yaxlitlik:** PK bo'sh emas va takrorlanmaydi; FK faqat mavjud qiymatga ishora qiladi.
- Savol bering: "Familiya nega kalit emas? Guruhda ikki Karimov bo'lsa-chi?"

**So'rovnoma 2 (sl. 17):** pasport → **B) Alternativ kalit**.

## 32–53 daqiqa · 3-blok: Normallashtirish (sl. 18–26) — ASOSIY

**Sl. 18 — Vedomost.** Bitta jadval: talaba · guruh · fakultet · dekan · fan · kredit · ball. Qizil kataklar takrorlanadi. Kalit — (talaba, fan). "500 talaba × 10 fan — dekan nomi 5000 marta yoziladi."

**Sl. 19 — 3 anomaliya.**
- **Qo'shish:** yangi fanni talabasiz kiritib bo'lmaydi.
- **O'zgartirish:** dekan almashsa, yuzlab qatorni o'zgartirish kerak; bittasi qolib ketsa, bazada ikki xil dekan bo'ladi.
- **O'chirish:** Toshev o'qishdan ketsa, KI fakulteti haqidagi yagona ma'lumot ham yo'qoladi.

**Sl. 20 — Funksional bog'liqlik.** X → Y: X ni bilsangiz, Y aniq; X — determinant.
- To'liq: (talaba, fan) → ball.
- **Qisman:** (talaba, fan) → kredit, chunki aslida fan → kredit.
- **Tranzit:** talaba → guruh → fakultet → dekan.
- "Normallashtirish = qisman va tranzit bog'liqliklarni alohida jadvallarga chiqarish."

**Sl. 21 — 1NF.** Bitta katakda "90 111…, 91 444…" yoki "MB, KT" bo'lishi mumkin emas → har bir qiymat alohida qatorga. telefon1, telefon2 kabi ustunlar ham yomon.

**Sl. 22 — 2NF.** Baho(talaba_id, fan_id, ball, familiya, fan_nomi, kredit):
- familiya faqat talaba_id ga bog'liq, fan_nomi va kredit faqat fan_id ga bog'liq.
- Yechim: Baho(talaba_id, fan_id, ball) + Talaba(talaba_id, familiya) + Fan(fan_id, fan_nomi, kredit).
- "Kalit bitta ustundan iborat bo'lsa, 2NF muammosi bo'lmaydi."

**Sl. 23 — 3NF.** Talaba(talaba_id, familiya, guruh, fakultet, dekan):
- dekan talabaga emas, fakultetga bog'liq.
- Yechim: Talaba + Guruh + Fakultet. "Dekan almashsa — 1 qator."
- Eslab qolish iborasi: **"kalitga, butun kalitga va faqat kalitga"**.

**Sl. 24 — BCNF.** Dars(talaba, fan, o'qituvchi), har o'qituvchi bitta fanni o'qitadi:
- o'qituvchi → fan, lekin o'qituvchi kalit emas, shuning uchun jadval 3NF'da, ammo BCNF emas.
- Yechim: Dars(talaba, o'qituvchi) + O'qituvchi(o'qituvchi, fan).
- "Amalda 3NF'dagi jadvallarning ko'pchiligi BCNF'da ham bo'ladi."

**Sl. 25 — Natija:** Fakultet, Guruh, Talaba, Fan, Baho. "Amaliyotda shu 5 jadvalni ER-diagramma qilib chizamiz."

**So'rovnoma 3 (sl. 26):** dekan Talaba jadvalida → **C) 3NF**.

## 53–60 daqiqa · Test savollari va xulosa (sl. 27–29)

- **So'rovnoma 4 (sl. 27):** diskdagi fayllar qaysi sathda → **C) Ichki**.
- **So'rovnoma 5 (sl. 28):** kerakli ustunlarni olish → **B) Proyeksiya (π)**.
- **Xulosa (sl. 29):** "MB — Excel emas. Jadval tilida PK qatorni aniqlaydi, FK jadvallarni bog'laydi. Normallashtirish takrorlanishni va anomaliyalarni yo'qotadi."
- "Hozir 1-amaliy: PostgreSQL o'rnatamiz va shu 5 jadvaldan boshlab ER-diagramma chizamiz."
- Mustaqil o'qish: LMS'dagi 1–4-hafta ma'ruzalari. 12-hafta testi 12.12 da ochiladi.

---

## Tez-tez beriladigan savollar

- **"MB va MBBT farqi?"** — MB — ma'lumotning o'zi, MBBT — uni boshqaradigan dastur. Bitta MBBT'da ko'p baza bo'lishi mumkin.
- **"Super va potensial kalit farqi?"** — Potensial kalit minimal: undan biror ustunni olib tashlasangiz, u endi yagona bo'lmaydi.
- **"Nega sun'iy id, pasport yetmaydimi?"** — Pasport o'zgarishi, yo'q bo'lishi yoki xato yozilishi mumkin; sun'iy id hech qachon o'zgarmaydi.
- **"Har doim 3NF kerakmi?"** — Kundalik ish bazalarida ha. Hisobot va analitikada ba'zan ataylab denormallashtiriladi (3-ma'ruza, OLAP).
- **"4NF, 5NF bormi?"** — Bor (ko'p qiymatli bog'liqliklar), lekin amalda kam ishlatiladi va dasturga kirmaydi.
- **"Relyatsion algebrani yodlash kerakmi?"** — Belgilarni (σ, π, ⋈) va ularning SQL'dagi mosini bilish yetarli.

## Manbalar
- `MB/1-dars/1-maruza.pdf` — ma'lumot, axborot, MB, MBBT, axborot tizimi.
- `MB/2-dars/2-Maruza.pdf` — MB tasnifi, MBBT tarkibi, 3 bosqichli arxitektura.
- `MB/3-dars/3-maruza.pdf` — relyatsion model, kortej, atribut, kalitlar.
- `MB/4-dars/4-maruza.pdf` — normallashtirish, funksional bog'liqlik turlari, 1NF–3NF, BCNF.
