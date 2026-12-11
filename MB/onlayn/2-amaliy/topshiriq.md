# 2-amaliy mashg'ulot topshirig'i

**Mavzu:** Jadvallarni yaratish, cheklovlar va ma'lumot kiritish
**Muddat:** dushanba, 14-dekabr 2026, 12:00 (14:10 dagi 3-amaliyda shu jadvallar bilan ishlaymiz)
**Baho:** 100 ball

## Variant

Predmet sohangiz — 1-amaliydagi mavzu: jurnaldagi tartib raqamingiz bo'yicha. Raqamingiz 30 dan katta bo'lsa, 30 ni ayiring (31 → 1, 35 → 5). Jadvallar 1-amaliyda chizgan ER-diagrammangizdan olinadi.

| № | Mavzu | № | Mavzu | № | Mavzu |
|---|---|---|---|---|---|
| 1 | Sug'urta kompaniyasi | 11 | Dars yuklamalarini taqsimlash | 21 | Mablag'larni investitsiyalash |
| 2 | Mehmonxona | 12 | Qo'shimcha majburiyatlarni taqsimlash | 22 | Teatr aktyorlarining bandligi |
| 3 | Lombard | 13 | Mashinalarga texnik xizmat | 23 | Pullik klinika |
| 4 | Tayyor mahsulotlarni sotish | 14 | Sayohat agentligi | 24 | Korxonalar moliyaviy hisobotlari |
| 5 | Buyurtmani boshqarish | 15 | Yuk tashish | 25 | Telekompaniya reklama xarajatlari |
| 6 | Bandlik byurosi | 16 | Telefon suhbatlarini hisobga olish | 26 | Onlayn do'kon |
| 7 | Notarial idoralar | 17 | Ofis xarajatlarini hisobga olish | 27 | Zargarlik ustaxonasi |
| 8 | Zaxira buyumlar sotadigan kompaniya | 18 | Kutubxona | 28 | Sartarosh |
| 9 | Malaka oshirish kurslari | 19 | Avtomobillarni ijaraga olish | 29 | Kimyoviy tozalash (ximchistka) |
| 10 | Talabalar uchun fakultetlarni aniqlash | 20 | Bank kreditlari | 30 | Savdo maydonini ijaraga berish |

## Nima qilish kerak

1. 1-amaliyda yaratgan `familiya_db` bazangizda ishlang (pgAdmin → baza → Query Tool). Hamma buyruqlarni bitta faylga yozib boring: `familiya_2amaliy.sql`.
2. **Jadvallar.** ER-diagrammangizdagi har bir mohiyat uchun `CREATE TABLE` — kamida 5 ta jadval:
   - har jadvalda asosiy kalit (PRIMARY KEY);
   - 1:N aloqalar — "ko'p" tomondagi jadvalda tashqi kalit (`REFERENCES`);
   - M:N aloqa — oraliq jadval, kaliti ikki ustundan: `PRIMARY KEY (a_id, b_id)`;
   - turlar mos bo'lsin: son — `INT`, pul — `NUMERIC(12,2)`, matn — `VARCHAR(n)`, sana — `DATE`, telefon — `VARCHAR`, son emas.
3. **Cheklovlar.** Majburiy ustunlarga `NOT NULL`. Bundan tashqari butun bazada kamida: 1 ta `UNIQUE`, 1 ta `CHECK`, 1 ta `DEFAULT` va 1 ta `ON DELETE CASCADE` (yoki `SET NULL`). Har birining yoniga izoh yozing: nega shu yerda (`-- ...`).
4. **Ma'lumot.** Har jadvalga kamida 10 qator (`INSERT`). Kichik ma'lumotnoma jadvallariga (masalan, Kategoriya, Lavozim) 5 qator yetarli. Avval ota jadvallar, keyin bolalari.
5. **O'zgartirishlar:** 1 ta `ALTER TABLE ... ADD COLUMN`, 1 ta `ALTER COLUMN ... TYPE` yoki `RENAME`, 2 ta `UPDATE` va 2 ta `DELETE` — hammasi `WHERE` bilan.
6. **Cheklovni sinash:** 2 ta ataylab noto'g'ri `INSERT` (masalan, `CHECK` va `FOREIGN KEY` buziladigan) — xato xabarini skrinshot qiling. Faylda bu buyruqlarni izohga oling (`--`), aks holda faylni bir martada bajarganda butun skript bekor bo'ladi.

## Nima topshiriladi (LMS)

1. `familiya_2amaliy.sql` — hamma buyruqlar izohlari bilan.
2. 4 ta skrinshot:
   - pgAdmin daraxti: `familiya_db` va uning jadvallari ro'yxati (Schemas → public → Tables ochiq);
   - eng katta jadvalingizning `SELECT * FROM ...;` natijasi (10+ qator);
   - ataylab xato: xato xabari (ERROR va DETAIL ko'rinsin);
   - ER-diagramma pgAdmin'dan: baza ustida o'ng tugma → **ERD For Database** (DBeaver'da — jadval → ER Diagram; MySQL Workbench'da — Database → Reverse Engineer).

## Baholash

| Mezon | Ball |
|---|---|
| Jadvallar (5+) va ustun turlari mos | 20 |
| Kalitlar: PK, FK, M:N uchun oraliq jadval | 20 |
| Cheklovlar: NOT NULL, UNIQUE, CHECK, DEFAULT, ON DELETE — izohlari bilan | 15 |
| Ma'lumot: har jadvalda yetarli qator, tashqi kalitlar mavjud qatorlarga ishora qiladi | 15 |
| ALTER, UPDATE, DELETE (WHERE bilan) | 10 |
| Skrinshotlar: baza nomida familiya, SELECT natijasi, xato xabari, ERD | 20 |
| **Jami** | **100** |

## Muhim

- Skrinshotlar o'z kompyuteringizdan bo'lsin, baza nomida familiyangiz ko'rinsin.
- Ikki talabaning skripti bir xil bo'lsa (jadval va ma'lumotlar), ikkalasi ham 0 oladi.
- AI yozgan matn-hisobot qabul qilinmaydi. Topshiriladigan narsa — ishlaydigan `.sql` fayl va skrinshotlar.
- MySQL'da bajarsangiz ham bo'ladi: `ALTER COLUMN ... TYPE` o'rniga `MODIFY COLUMN`, `SERIAL` o'rniga `INT AUTO_INCREMENT`, `CHECK` MySQL 8.0.16 va undan yangisida ishlaydi. Tashqi kalitni **alohida qatorda** yozing: `FOREIGN KEY (guruh_id) REFERENCES guruh (guruh_id)` — MySQL ustun yonidagi qisqa `REFERENCES` ni xatosiz qabul qiladi, lekin bog'lanish yaratmaydi. Workbench `DELETE ... WHERE ball < 60` da 1175-xato bersa: `SET SQL_SAFE_UPDATES = 0;`. Skrinshot — MySQL Workbench'dan.
- MBBT o'rnatilmagan bo'lsa: onecompiler.com/postgresql da bajaring, skriptni faylga saqlang, natija ekranini skrinshot qiling. Daraxt skrinshoti o'rniga — `SELECT table_name FROM information_schema.tables WHERE table_schema = 'public';` natijasi, ERD o'rniga — 1-amaliydagi diagrammangiz.

## Ko'p uchraydigan xatolar

- **`syntax error at or near "..."`** — vergul tushib qolgan yoki ortiqcha (oxirgi ustundan keyin vergul qo'yilmaydi), qavs yopilmagan.
- **O'zbekcha apostrof:** `'G'ulomov'` xato beradi. To'g'risi: `'G''ulomov'`, `'Ma''lumot'` — apostrof ikki marta.
- **`column "Karimov" does not exist`** — matn qo'sh qo'shtirnoqda yozilgan. Matn doim bittalik qo'shtirnoqda: `'Karimov'`.
- **Sana:** `'2006-03-15'` (yil-oy-kun). `15.03.2006` xato beradi yoki kun va oy almashib ketadi.
- **`violates foreign key constraint`** — ota jadvalda bunday id yo'q. Avval ota jadvalga kiriting.
- **Hamma buyruqni birdan bajardim, hech narsa yaratilmadi** — bitta xato butun paketni bekor qiladi. Bloklab bajaring: kerakli qismni belgilang → F5.
- **Jadval chapda ko'rinmayapti** — Tables → o'ng tugma → Refresh.
