# MB 1-amaliy — MBBT o'rnatish va ER-diagramma

**Qachon:** payshanba, 10.12.2026, 15:20 · BigBlueButton (kurs 19, BBB 23045) — 1-ma'ruza bilan bir kunda, ma'ruzadan keyin (ma'ruza materiallari: `MB/onlayn/1-maruza/`). D7, D5, D3 guruhlar — dushanba 14.12, 15:20 (kurs 36).
**Dasturdan:** A1 (MB dasturlarini o'rnatish va sozlash), A2 (mohiyat–aloqa diagrammasini qurish, relyatsion modelga o'tish).
**Slaydlar:** `slaydlar.pdf` (26) · **dars paytida:** `yoriqnoma.pdf`.
**Maqsad:** dars oxirida har bir talabada 2 narsa bo'lsin:
1. Kompyuterida ishlaydigan MBBT (PostgreSQL) va o'z familiyasi bilan nomlangan **birinchi baza**.
2. O'z predmet sohasi bo'yicha **ER-diagrammaning boshlanishi** (draw.io'da kamida mohiyatlar va kalitlar).

> **Sizga eslatma:** bu amaliyot — "qurol tayyorlash" darsi. Talabalarning yarmi o'rnatishda qiynaladi — bunga vaqt ajratilgan (5–20 daqiqa), lekin 20-daqiqadan keyin o'rnatishga qaytmang: qolganlar brauzerdagi muhitda (onecompiler) ishlaydi va o'rnatishni uyda tugatadi. Eng muhim blok — **ER-diagramma namoyishi (25–45)**, 12.12 dagi 2-amaliyot shu diagrammadan jadvallar yaratadi.
> **Ma'ruzadan keyin:** kalitlar va normallashtirish ma'ruzada aytilgan — 20–25 blokda ularni takrorlamang, faqat "ma'ruzadagi vedomostdan chiqqan 5 jadvalni endi chizamiz" deb bog'lang.

**Tanlov:** namoyish va talabalar uchun — **PostgreSQL + pgAdmin 4** (bitta o'rnatuvchida ikkalasi keladi). MySQL'da ishlamoqchi bo'lganlarga ruxsat (1–4-amaliyotlar ikkalasida bir xil), lekin namoyish PostgreSQL'da. DBeaver — ixtiyoriy.

### Vaqt kam bo'lsa — 30 daqiqalik variant
Ma'ruza va amaliyot bitta soatga to'g'ri kelsa: sl. 1–4 o'tkazib yuboriladi · o'rnatish (sl. 5–10) — faqat sl. 7–8 (5 qadam + pgAdmin, 3 daq), qolgani uyga · ER tushunchalari (sl. 11–15) o'tkazib yuboriladi (ma'ruzada bor) · **draw.io namoyishi (sl. 16–20) to'liq, 15 daq** · variant (sl. 21–22) 5 daq · topshiriq (sl. 23–24) 3 daq.

---

## Vaqt rejasi (60 daqiqa)

| Vaqt | Slayd | Blok | Natija |
|---|---|---|---|
| 0–5 | 1–4 | Kirish va tashkiliy | 6 amaliyot rejasi, topshiriq qoidasi, variant |
| 5–20 | 5–10 | 1. MBBT: o'rnatish va birinchi baza | `familiya_db` bazasi, birinchi so'rov |
| 20–25 | 11–15 | 2. ER-model: 5 ta tushuncha | Mohiyat, atribut, kalit, aloqa, kardinallik |
| 25–45 | 16–20 | 3. draw.io'da ER-diagramma (ASOSIY) | "Universitet" misoli: 1:N, M:N, crow's foot |
| 45–55 | 21–22 | 4. Talabalar o'z variantini boshlaydi | Chatda mohiyatlar ro'yxati, 2–3 ta ekran |
| 55–60 | 23–26 | Topshiriq va keyingi dars | Nima topshiriladi, qachon |

Har blok oxirida bitta BBB so'rovnoma (Polling) — davomat ham bo'ladi.

---

## 0–5 daqiqa · Kirish (sl. 1–4)

- "Ma'ruzada MB nima ekanini va jadvallarni qanday to'g'ri bo'lishni ko'rdik. Endi ikki ish qilamiz: kompyuterga ma'lumotlar bazasi serverini o'rnatamiz va o'z mavzungiz bo'yicha bazaning 'chizmasini' — ER-diagrammani boshlaymiz."
- "Keyingi 5 ta amaliyot shu chizma ustiga quriladi: shanba kuni (12.12, 14:10) undan jadvallar yasaymiz, keyin so'rovlar yozamiz."
- **Variant:** "Har kim o'z mavzusini jurnaldagi raqamiga qarab oladi — 30 ta mavzu ro'yxati slaydda va LMS'da. Raqamingiz 30 dan katta bo'lsa — 30 ni ayiring (31 → 1)."
- **Qoida:** "Qabul qilinadi: `.drawio` fayl + PNG rasm + o'z kompyuteringizdan skrinshot (baza nomida familiyangiz). AI yozib bergan matn-hisobot qabul qilinmaydi."
- "Dars yozib olinyapti."

**So'rovnoma 0:** "Kompyuteringizda MBBT bormi?" — PostgreSQL bor / MySQL bor / Hech narsa yo'q / Faqat telefon.

---

## 5–20 daqiqa · 1-blok: MBBT o'rnatish va birinchi baza (sl. 5–10)

**Bir gapda:** *MBBT — ma'lumotlarni saqlaydigan, himoya qiladigan va SQL so'rovlariga javob beradigan server-dastur.* PostgreSQL, MySQL, Oracle, MS SQL Server, SQLite.

**Server va mijoz:** server (PostgreSQL) fonda ishlaydi, 5432-portni tinglaydi; mijoz (pgAdmin, DBeaver, psql) — biz yozadigan oyna. "Telegram ilovasi — mijoz, Telegram serverlari — server. Bu yerda ikkalasi sizning kompyuteringizda."

**O'rnatish qadamlari (sl. 7):**
1. postgresql.org/download → Windows → "Download the installer" (EDB) → so'nggi versiya, Windows x86-64.
2. Komponentlar — **PostgreSQL Server, pgAdmin 4, Command Line Tools** (Stack Builder kerak emas).
3. Parol — `postgres` foydalanuvchisi uchun. **Yozib qo'ying!**
4. Port — **5432**. Locale — Default.
5. Pusk → **pgAdmin 4** → Servers → PostgreSQL → parol.

**Jonli namoyish (sl. 8, ~5 daqiqa):**
1. Databases → o'ng tugma → **Create → Database** → `karimov_db` (o'z familiyangiz, kichik harf, lotin).
2. `karimov_db` → **Query Tool** → ▶ (F5):

```sql
SELECT version(), current_database(), current_user, now();
```

"Mana shu ekran — topshiriqning 1-skrinshoti."

3. Xuddi shuni SQL bilan: `CREATE DATABASE karimov_db2;` — "grafik oyna ham orqada aynan shu buyruqni yuboradi."

**O'rnata olmaganlar (sl. 9):** onecompiler.com/postgresql — brauzerda, ro'yxatdan o'tmasdan. O'rnatishni uyda tugatish — 2-amaliyotgacha.

**So'rovnoma 1 (sl. 10):** "PostgreSQL odatda qaysi portda ishlaydi?" — 80 / 3306 / **5432** / 1433.

---

## 20–25 daqiqa · 2-blok: ER-model — 5 ta tushuncha (sl. 11–15)

"Uy qurishdan oldin chizma chiziladi. Baza ham shunday. Ma'ruzadagi vedomostni 5 ta jadvalga bo'ldik — endi ularni chizma qilamiz."

| Tushuncha | Ma'nosi | Misol |
|---|---|---|
| **Mohiyat** | "narsa" — kelajakdagi jadval (ot!) | Talaba, Guruh, Fan |
| **Atribut** | xususiyat — kelajakdagi ustun | familiya, tugilgan_sana |
| **PK** | har yozuvni yagona aniqlaydi | talaba_id |
| **Aloqa** | mohiyatlar orasidagi bog'lanish | Talaba guruhda o'qiydi |
| **Kardinallik** | nechtasi nechtasiga | 1 guruh — N talaba |

- **1:1** talaba ↔ talaba kartasi · **1:N** guruh → talabalar · **M:N** talabalar ↔ fanlar → oraliq mohiyat *Baho*.
- **Crow's foot**: ‖ = bitta, qarg'a oyog'i = ko'p; oyoq va FK "ko'p" tomonda. Chen usuli (LMS'dagi PDF) ham qabul qilinadi.

**So'rovnoma 2 (sl. 15):** "Talaba va Fan — qaysi aloqa?" → **M:N**.

---

## 25–45 daqiqa · 3-blok: draw.io'da ER-diagramma (sl. 16–20) — ASOSIY

**Ochish (sl. 16):** app.diagrams.net → Device → Blank → **More Shapes** → ✔ **Entity Relation** → Apply.

**Misol "Universitet" (sl. 17):**
1. **Fakultet** — `fakultet_id` (PK), `nomi`, `dekan`.
2. **Guruh** — `guruh_id` (PK), `nomi`, `kurs`, `fakultet_id` (FK).
3. **Talaba** — `talaba_id` (PK), `familiya`, `ism`, `tugilgan_sana`, `telefon`, `guruh_id` (FK).
4. **Fan** — `fan_id` (PK), `nomi`, `kredit`.
5. **Baho** — `talaba_id` (PK, FK), `fan_id` (PK, FK), `ball`, `sana`.

**Chizish:** Table shakli → sarlavha → 1-qator PK → atributlar turlari bilan (`VARCHAR(50)`, `DATE`, `INT`) → **1 to many** chiziq "1" jadvaldan "ko'p" jadvalga → File → Save `karimov_er.drawio` + Export as → PNG.

Har chiziqda so'rang: "Bitta guruhda nechta talaba? Bitta talaba nechta guruhda?"

**M:N (sl. 18):** "Talabaga `fan_id` yozsak — talaba bitta fan o'qiydimi?" → o'rtaga **Baho**. **M:N = ikkita 1:N.**

**Tipik xatolar (sl. 19):** PK yo'q yoki familiya PK · FK "1" tomonda · M:N oraliqsiz · bitta katakda bir nechta qiymat · `yoshi` · mohiyat o'rniga fe'l.

**So'rovnoma 3 (sl. 20):** "1:N aloqada FK qaysi jadvalga?" → **"Ko'p" tomonidagi**.

---

## 45–55 daqiqa · 4-blok: O'z variantingiz (sl. 21–22)

- "Variantingizni toping. 3 daqiqada chatga: raqam · mavzu · 4–5 mohiyat. Masalan: '18 — Kutubxona: Kitob, Muallif, Kitobxon, Berilish'."
- 3–4 javobni tahlil qiling: "M:N qayerda?" (30 variant javoblari — `yoriqnoma.pdf` 3-bet).
- 1–2 talabaga taqdimotchilik bering — draw.io'dagi ishini ko'rsatsin.

---

## 55–60 daqiqa · Topshiriq va keyingi dars (sl. 23–26)

**Topshiriq (LMS, 1-amaliy), muddat: 12.12, 14:00:**
1. **Skrinshot:** pgAdmin (yoki DBeaver/Workbench) — `familiya_db` va `SELECT version(), current_database(), now();` natijasi, soat ko'rinsin.
2. **ER-diagramma:** ≥ 5 mohiyat, PK, atributlar turlari bilan, ≥ 1 ta 1:N va ≥ 1 ta M:N (oraliq mohiyat orqali).
3. Fayllar: `familiya_er.drawio` + `familiya_er.png` + skrinshot.

**Baholash (100):** skrinshot 20 · mohiyatlar va atributlar 25 · kalitlar 20 · aloqalar 25 · rasmiylashtirish 10.

**So'rovnoma 4 (sl. 25):** "M:N relyatsion bazada qanday?" → **Oraliq jadval**.

**Yakunlovchi gap:** "Shanba 14:10 da 2-amaliyot — diagrammangizdan `CREATE TABLE` bilan haqiqiy jadvallar yasaymiz."

---

## Ilova A · O'rnatishdagi tipik xatolar

| Belgi | Sabab | Yechim |
|---|---|---|
| pgAdmin parol so'raydi, o'tmaydi | O'rnatishdagi parol unutilgan | Qayta o'rnatish (Uninstall + `C:\Program Files\PostgreSQL` o'chirish) yoki onecompiler |
| "port 5432 is already in use" | Eski PostgreSQL yoki boshqa dastur | 5433 port, ulanishda ham 5433 |
| "Failed to load SQL modules" / locale xatosi | Windows foydalanuvchi nomida kirill yoki bo'sh joy | Locale "C"; bo'lmasa onecompiler |
| pgAdmin oq ekran | Sekin yuklanadi | 1–2 daqiqa kuting |
| `database "Karimov_db" does not exist` | Katta harf bilan yaratilgan | Nomlarni doim kichik harf bilan |
| Faqat telefon | — | onecompiler + draw.io brauzerda |

## Ilova B · Tez-tez beriladigan savollar

- **"MySQL o'rnatsam bo'ladimi?"** — Ha, 1–4-amaliyotlar ikkalasida ishlaydi.
- **"Chen usulida chizsam bo'ladimi?"** — Ha; muhimi — kalitlar va kardinallik ko'rinsin.
- **"Mohiyat nechta?"** — Kamida 5, 8 dan oshirmang.
- **"draw.io'ni o'rnatish kerakmi?"** — Yo'q, brauzerda ishlaydi.
- **"Baza nomi nega familiya bilan?"** — Skrinshot o'zingizniki ekanini ko'rsatadi.

## Manbalar
- `MB/1-dars/1-Amaliy.pdf` — MySQL o'rnatish (eski, g'oya bir xil).
- `MB/2-dars/2-Amaliy.pdf` — "Imtihon" predmet sohasi, Chen belgilari.
- `MB/2-dars/topshiriq.txt` — 30 ta predmet soha.
