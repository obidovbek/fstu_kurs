# 1-amaliy mashg'ulot topshirig'i

**Mavzu:** PostgreSQL, birinchi so'rov va ER-diagramma
**Muddat:** 2-amaliy darsi boshlanguncha — shu darsda diagrammangizdan jadvallar yasaymiz.
**Baho:** 100 ball

## Variant

Predmet sohangiz — jurnaldagi tartib raqamingiz bo'yicha. Raqamingiz 30 dan katta bo'lsa, 30 ni ayiring (31 → 1, 35 → 5).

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

1. **PostgreSQL** o'rnating (postgresql.org/download → Windows → Download the installer; komponentlar: Server, pgAdmin 4, Command Line Tools). Parolni yozib qo'ying. MySQL ham bo'ladi.
2. pgAdmin'da o'z familiyangiz bilan baza oching: `familiya_db` (kichik harf, lotin, bo'sh joysiz).
3. Shu bazada Query Tool'ni ochib, darsdagi **LeetCode 595** kodini bajaring (jadval, 6 ta davlat, `SELECT ... WHERE area >= 3000000 OR population >= 25000000;`).
4. **ER-diagramma** — o'z variantingiz bo'yicha, draw.io'da (app.diagrams.net, Entity Relation shakllari):
   - kamida 5 ta mohiyat; nomi — ot (Buyurtma, Qabul), fe'l emas;
   - har mohiyatda birlamchi kalit (PK) va atributlar, turlari bilan: `INT`, `VARCHAR(50)`, `DATE`, `NUMERIC(12,2)`;
   - kamida bitta 1:N aloqa — tashqi kalit (FK) "ko'p" tomondagi jadvalda;
   - kamida bitta M:N aloqa — oraliq jadval orqali, oraliq jadvalning o'z ustuni bilan (masalan, miqdor, sana, narx);
   - qarg'a oyog'i (crow's foot) yoki Chen belgilari.
5. **Xohlasangiz:** leetcode.com'da ro'yxatdan o'tib, 595 va 1757 masalalarini yeching.

## Nima topshiriladi (LMS)

1. `familiya_er.drawio` — tahrirlanadigan diagramma.
2. `familiya_er.png` — shu diagrammaning rasmi (File → Export as → PNG).
3. Skrinshot: pgAdmin'da chapda `familiya_db`, o'ngda 595 so'rovining natijasi, ekranning pastida soat ko'rinsin.
4. Xohlovchilarga: LeetCode'dagi "Accepted" skrinshoti.

## Baholash

| Mezon | Ball |
|---|---|
| Skrinshot: o'z kompyuteringizdan, baza nomida familiya, 595 natijasi | 20 |
| Mohiyatlar va atributlar: mavzuga mos, turlari bilan | 25 |
| Kalitlar: har jadvalda PK, FK to'g'ri tomonda | 20 |
| Aloqalar: 1:N va M:N (oraliq jadval bilan) | 25 |
| Rasmiylashtirish: .drawio + PNG, o'qiladigan | 10 |
| **Jami** | **100** |

## Muhim

- Ikki talabaning diagrammasi bir xil bo'lsa, ikkalasi ham 0 oladi.
- AI yozgan matn-hisobot qabul qilinmaydi. Topshiriladigan narsa — `.drawio` fayl, PNG va skrinshot.
- PostgreSQL o'rnatilmasa: onecompiler.com/postgresql da 595 kodini bajaring va natijani skrinshot qiling. O'rnatishni keyingi darsgacha tugating.

## Ko'p uchraydigan xatolar

- Kalit yo'q yoki familiya kalit qilingan — ikki Karimov bo'lishi mumkin. Sun'iy kalit qo'ying: `mijoz_id`.
- FK "1" tomonda: guruh jadvalida `talaba_id`. To'g'risi — talaba jadvalida `guruh_id`.
- M:N to'g'ridan-to'g'ri chizilgan. O'rtaga oraliq jadval qo'ying: Buyurtma_tarkibi, Chipta, Qabul.
- Bitta katakda bir nechta qiymat (ikkita telefon, bir nechta kasallik). Bitta katak — bitta qiymat.
- `yoshi` atributi. Uning o'rniga `tugilgan_sana` — yosh har yili o'zgaradi.
- Faqat PNG yuborilgan — `.drawio` fayl ham kerak.
