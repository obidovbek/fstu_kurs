# Fstu_course — LMS-FSTU (Moodle) kurslari bilan ishlash

Foydalanuvchi o'zbek tilida yozadi, javoblar ham o'zbekcha va qisqa bo'lsin.

## Ish tartibi (backlog-starter, 2026-12-08 dan)
Papka `obidovbek/backlog-starter` bilan ulangan: Obsidian vault + Backlog Board + agent.
- Vazifalar `backlog/tasks/` da: har bir onlayn dars = bitta vazifa (muddati = dars sanasi), bosqichlar `KT - ...` (m-0) va `MB - ...` (m-1). Faqat `backlog` CLI (`backlog task create/edit ...`), task faylini qo'lda yozmang.
- Boshlash: `node scripts/board.mjs`, faol vazifani o'qing (`backlog task <id> --plain`). "davom et" → `.claude/commands/next.md`.
- Bir vaqtda bitta vazifa `In Progress`, bitta sub-qadam: avval log (`--append-notes`), bajarish, tekshirish, belgilash (`--check-ac <n>`), keyin to'xtab hisobot.
- Sub-qadam boshida egasi: `@bekzod` (o'qituvchining o'zi), `@claude` (agent) yoki ikkalasi.
- Push faqat so'ralganda; vazifa tugaganda commit taklif qiling.

```powershell
node scripts/board.mjs          # faol, tayyor va kutilayotgan vazifalar
backlog task list --plain       # hamma vazifalar
backlog task <id> --plain       # bitta vazifa
```

## Onlayn darslar — dekabr 2026 (BigBlueButton, har biri 60 daqiqa)
Semestr onlayn o'tdi, talabalar yaxshi o'zlashtirmagan → butun dastur 3 ma'ruza + 6 amaliyotga sig'diriladi. Umumiy reja va "nima, qanday": `docs/onlayn-reja.md`. Tayyorlangan materiallar: `KT/onlayn/<N-maruza|N-amaliy>/`, `MB/onlayn/...`.
- KT (kurs 22): 1-ma'ruza 09.12 13:00 · 1-amaliy 11.12 13:00 · 2-amaliy 12.12 13:00 · 3-amaliy 15.12 15:20 · 4-amaliy 16.12 13:00 · 5-amaliy 18.12 15:20 · 6-amaliy 19.12 13:00 · 2-ma'ruza 23.12 15:20 · 3-ma'ruza 25.12 14:10. BBB cmid: 23367 (1-ma'ruza), 23368–23373 (1–6-amaliy), 23374–23375 (2–3-ma'ruza).
- MB (kurs 19): 1-amaliy 10.12 15:20 · 2-amaliy 12.12 14:10 · 3-amaliy 14.12 14:10 · 4-amaliy 15.12 14:10 · 2-ma'ruza 19.12 14:10 · 3-ma'ruza 21.12 13:00 · 5-amaliy 22.12 14:10 · 6-amaliy 24.12 15:20. 1-ma'ruza (BBB 23044) o'z vaqtida o'tmay qoldi — 10.12 15:20 da 1-amaliy bilan bir kunda o'tiladi, materiallar ALOHIDA: `MB/onlayn/1-maruza/`, `MB/onlayn/1-amaliy/` (har birida 30 daqiqalik qisqa variant bor). BBB cmid: 23044–23048 (1-ma'ruza, 1–4-amaliy), 23049–23050 (2–3-ma'ruza), 23051–23052 (5–6-amaliy).
- MB "D7, D5, D3 guruhlar" = LMS kurs 36 "База данных" (rus tilida): 1-amaliy 14.12 15:20 · 2-ma'ruza 14.12 16:30 · 2-amaliy 15.12 13:00 · 3-amaliy 16.12 16:30 · 4-amaliy 17.12 14:10 · 3-ma'ruza 21.12 14:10 · 5-amaliy 22.12 13:00 · 6-amaliy 22.12 16:30. 2026-12-08 holati: kurs 36 ochilmaydi ("Вы исключены из списка преподавателей этого курса").
- KT "D7, D5, D3 guruhlar" = LMS kurs 35 "Компьютерные сети" (rus tilida, 12–14-bo'limlar; 2026-12-10 da kirish bor), 5 ma'ruza + 7 amaliy: 1-amaliy 11.12 15:20 · 1-ma'ruza 11.12 16:30 · 2-ma'ruza 12.12 13:00 · 2-amaliy 12.12 16:30 · 3-ma'ruza 17.12 16:30 · 3-amaliy 18.12 13:00 · 4-ma'ruza 18.12 16:30 · 5-ma'ruza 19.12 13:00 · 4-amaliy 19.12 16:30 · 5-amaliy 22.12 14:10 · 6-amaliy 23.12 13:00 · 7-amaliy 25.12 16:30. BBB cmid 23633–23644 (shu tartibda). Materiallar: `KT/onlayn-ru/<N-maruza|N-amaliy>/`. Ustma-ust: 12.12 13:00 va 19.12 13:00 da kurs 22 amaliyoti bilan bir vaqtda.
- Uslub (foydalanuvchi, 2026-12-10): "AI yozgandek emas, odamdek" — oddiy oq slaydlar (Calibri, bitta ko'k rang, emoji va gradient yo'q), PowerPoint'da tahrirlanadigan PPTX + PDF (foydalanuvchi MB 1-dars PDF'larini o'zi PPTX'ga o'tkazib qisqartirgan: `MB/onlayn/1-*/mb-1-* *.pptx`). Slayd generatori `KT/onlayn/pptx_kit.py` (namuna: `make_slides_1amaliy.py`), HTML→PDF `KT/onlayn/html2pdf.py` (Edge), PPTX→PDF PowerPoint COM orqali.
- Kompyuterda (2026-12-08): Docker Desktop, Obsidian bor; Packet Tracer, PostgreSQL/MySQL, pgAdmin/DBeaver yo'q.
- 2026-12-11 holati: PostgreSQL 19.0 (xizmat `postgresql-x64-19`, xabarlar inglizcha, `datestyle = 'iso, dmy'`) va pgAdmin 9.19 o'rnatilgan, parol foydalanuvchida — agent ulanmaydi. Packet Tracer hali yo'q, Docker daemon o'chiq. SQL'ni tekshirish: PGlite (`@electric-sql/pglite`, PostgreSQL 19 WASM) sessiya scratchpad'ida.

## Papkalar
- `KT/` — Kompyuter tarmoqlari (LMS kurs id=22). `KT/Kompyuter tarmoqlari_2026_fan dasturi.docx` = o'quv dasturi, `N-dars/` = N-hafta ma'ruza va amaliy fayllari (2026-12-08 da LMS'dagi hamma `resource` asl fayllari yuklandi, LMS nomi → fayl ro'yxati: `docs/lms_manifest.tsv`).
- `MB/` — Ma'lumotlar bazasi (LMS kurs id=19). `MB/Malumotlar bazasi oquv dasturi (kechki).docx` = dastur.
- LMS: https://lms.fstu.uz (Moodle, interfeys o'zbekcha). Kurs: `/course/view.php?id=<id>`.
- LMS'da har material ikki nusxada: asl fayl (`resource`, talabalardan berkitilgan) + `fsturead` (talabalarga ko'rinadigan o'quvchi). Videolar (`fstuvideo`: KT 20240, 20788; MB 20241, 20787) oqim, fayl sifatida yuklanmaydi.

## Brauzer
- Moodle foydalanuvchining Chrome'ida ochiq. `mcp__claude-in-chrome__*` ishlatiladi (avval ToolSearch bilan yuklang). "Not connected" chiqsa: `list_connected_browsers` ni qayta-qayta tekshiring, kengaytma yoqilgan bo'lsa ham ulanish bir necha urinishdan keyin tiklanishi mumkin.
- "Leave site?" dialogi navigatsiyani to'sadi: yangi tab oching.
- Ko'p amal tezroq `javascript_tool` ichida `fetch` bilan bajariladi (sesskey: `M.cfg.sesskey`).

## Haftalik tuzilma (ikkala kursda bir xil)
- Bo'limlar: 0 = Fan ma'lumoti, 1..15 = haftalar, keyin "4 yanvar - 10 yanvar" (oraliq test shu yerda eski o'quv yilidan qolgan, talabalardan berkitilgan).
- Har haftada "N-hafta nazorat testi" (quiz) bor. Joriy hafta bo'limida `li.section.current`.
- Dasturdagi ballar: oraliq 20 ball, joriy 30, yakuniy 50. Oraliq test: 20 savol x 1 ball, o'tish 12, 30 daqiqa.

## Oraliq nazorat testi yaratish (ishlagan usul)
Moodle'da "Yangi test" formasi ishlamaydi (o'tish bahosi maydoni bloklangan). Ishlagan yo'l:
1. Eski "Oraliq nazorat..." quizini nusxalash: `fetch('/course/mod.php?sesskey=..&duplicate=<cmid>&sr=0')`. Nusxa ASL quiz bo'limiga tushadi.
2. Joriy hafta bo'limiga ko'chirish: `POST /lib/ajax/service.php?sesskey=..&info=core_courseformat_update_course`, `{methodname:'core_courseformat_update_course', args:{action:'cm_move', courseid, ids:[cmid], targetsectionid:<section dataset.id>}}`. Ko'chirgandan keyin DOM'da tekshiring (bo'lim raqamini ayting).
3. Nomini o'zgartirish: `/course/modedit.php?update=<cmid>`, `#id_name`, `#id_submitbutton`.
4. Savollar: har haftalik quiz bankidan Moodle XML eksport (`/question/bank/exportquestions/export.php`, formati xml, savollar eng ko'p bo'lgan kategoriya "ilk tanlangan holat"), har haftadan 2-3 ta tanlash, bitta XML qilib nusxaning bankiga import (`/repository/repository_ajax.php?action=upload` repo_id=5, keyin `/question/bank/importquestions/import.php`).
5. Nusxadagi eski savollarni o'chirish: edit sahifasida "Bir nechta elementni tanlash" -> hammasi -> "Tanlanganni o'chirib tashlash" -> "Ha" (faqat urinishlari yo'q nusxada!). `edit_rest.php` ishlamaydi.
6. Yangi savollarni qo'shish: bank sahifasidan eng katta 20 ta ID (import qilinganlari), `POST /mod/quiz/edit.php` `{sesskey, cmid, addonpage:0, add:1, q<ID>:1...}`.
7. Ko'rsatish: `cm_show` (xuddi shu ajax, action `cm_show`), keyin kurs sahifasida "berkitilgan" yo'qligini tekshiring.

## Cheklovlar (saytda qulflangan, aylanib o'tmang)
- Quiz ochilish/yopilish sana maydonlari bloklangan (disabled). Muddat kerak bo'lsa administrator yoki qo'lda yashirish.
- Ba'zi kurslarda "Urinishlar soni" yashirin maydon (MB: 3). KT da 1 ga o'zgartirildi.
- Urinishlari bor testga savol qo'shib/olib bo'lmaydi. Eski testlarga tegmang, faqat nusxa bilan ishlang.

## Bajarilgan (2026-11-17)
- KT: "Oraliq nazorat (1–8-mavzular) 2026", cmid 22135, 9-hafta, ochiq, 1 urinish.
- MB: shu nom, cmid 22136, 9-hafta, ochiq, 3 urinish.

## Qoida: oraliq nazorat tugadi (9-hafta)
Kursning oxirigacha har hafta FAQAT amaliy mashg'ulot topshirig'i qo'yiladi (oraliq topshiriq/test emas). Format: KT – "N-amaliy mashg'ulot topshirig'i", intro "N-Amaliyot ishi / Mavzu: ...", vazifa matni activityeditor'da, 100 ball, 1 fayl, muddatsiz; matn `KT/N-dars/topshiriq.txt` ga ham yoziladi.
- MUHIM: KT topshirig'iga `KT/N-dars/N-Amaliy.pdf` metodik qo'llanma biriktiriladi (introattachments). Tuzilishi: "N-Amaliyot ishi", Mavzu, Ishdan maqsad, Masalani qo'yilishi, Uslubiy ko'rsatmalar (nazariya + jadval + 2-3 rasm), Packet Tracer'da qadam-baqadam misol (Consolas kod, "natijadan parcha"), oxirida Topshiriq. Word: A4, TNR 14, 5-8 bet. Generator: python-docx + matplotlib rasmlar, Word COM (PowerShell) bilan PDF. 10-dars namunasi skripti sessiya scratchpad'ida edi.
- PDF'ni LMS'ga yuklash: sahifaga yashirin `<input type=file>` qo'shib, `file_upload` tool bilan faylni berib, JS'da `/repository/repository_ajax.php?action=upload` (repo_id=5, itemid = formadagi `introattachments` draft id), keyin modedit formasini POST qilish. MB'da haftalik "N-hafta nazorat topshirig'i" eski yildan bor (5 ball) — avval mavjudini tekshiring.

## Bajarilgan (2026-11-23)
- KT: "10-amaliy mashg'ulot topshirig'i", cmid 22291, 10-hafta (14-amaliy: server, DHCP, DNS, Web), OCHIQ, `10-Amaliy.pdf` (6 bet) biriktirilgan.
- MB 10-hafta: "10-hafta nazorat topshirig'i" (cmid 3512, backup/tiklash) allaqachon bor edi.
- Xato bilan qo'yilgan oraliq topshiriq "Oraliq nazorat topshirig'i (mustaqil ish)" (KT cmid 22289, MB 22290) foydalanuvchi ruxsati bilan O'CHIRILDI.
- KT 7, 8, 9-haftalarda amaliy topshiriq yo'q — foydalanuvchi: kerak emas, faqat joriy haftaga qo'yiladi.
  - KT: cmid 22289, esse + taqdimot, mavzu = jurnal raqami mod 10, 2 fayl.
  - MB: cmid 22290, loyiha (o'z predmet sohasi bo'yicha BD) + taqdimot, 3 fayl.
- Topshiriq yaratish usuli: `/course/modedit.php?add=assign&course=<id>&section=<N>` formasini fetch qilib, FormData bilan POST (`submitbutton2`, `visible=0`). Ishladi.

## Bajarilgan (2026-11-30)
- MB 11-hafta: "11-hafta nazorat topshirig'i" (cmid 3606, NoSQL) eski yildan bor, ochiq — yangisi kerak emas.
- KT: "11-amaliy mashg'ulot topshirig'i", cmid 22536, 11-hafta (test 3466 oldida), OCHIQ (foydalanuvchi ruxsati bilan), `11-Amaliy.pdf` (7 bet: RIP v2, PAT + statik NAT, FTP server) biriktirilgan. Asos: 15-amaliy (korporativ tarmoq, NAT) + 16-amaliy (FTP).
- KT faoliyatlarida ketma-ketlik sharti bor (har biri oldingisini tugatishni talab qiladi; 10-hafta testi 22291 topshiriqqa bog'langan). Formadagi `availabilityconditionsjson` yangi faoliyat yaratishda saqlanmadi.
- fsturead ("Hujjatni o'qish") matnini o'qish: sahifani ochib, `performance.getEntriesByType('resource')` dan `mod_fsturead/document/...pdf` ni topib, `pdfjsLib.getDocument({data})` bilan matn olish. javascript_tool natijasi `k=v; k=v` ko'rinishida bo'lsa "Cookie/query string" deb bloklanadi — boshqa ajratgich ishlating.

## Topshiriqlarni baholash (LMS'ga emas, Excel'ga) — 2026-11-30
- KT 5, 6, 10-amaliy (204 ish) baholandi: `KT/baholar/KT_amaliy_baholar_2026-11-30.xlsx` (Jamlama, "5-hafta", "6-hafta", "10-hafta" varaqlari — LMS'da tekshirilgan: 5-amaliy 5-haftada, 6-amaliy 6-haftada, 10-amaliy 10-haftada, Ko'chirmalar, Mezon). LMS'ga hech narsa yozilmagan.
- MB 1–11 (829 ish, 126 talaba) baholandi 2026-11-30: `MB/baholar/MB_amaliy_baholar_2026-11-30.xlsx` (Jamlama — ustunlar haftalar bo'yicha, "1-hafta"…"11-hafta" varaqlari — foydalanuvchi haftalar bo'yicha ajratishni so'radi, Ko‘chirmalar + 3+ marta ko'chirganlar ro'yxati, Mezon). LMS'ga hech narsa yozilmagan. Ma'lumot lms.fstu.uz IndexedDB'sida (`mbgrade`/`kv`: `subs`, `guide`, `mat`, `f:<cmid>:<uid>` matnlar, `res_lines` = yakuniy qatorlar). MB cmid -> raqam: 1795=1, 1845=2, 1847=3, 1848=4, 1850=5, 1851=6, 2083=7, 1853=8, 2420=9, 3512=10, 3606=11. Barcha MB topshiriqlari 5 ballik.
- MB xulosa: 279 ish ko'chirma (38 guruh; ~30 talaba 3+ haftada, 4 tasi 11 haftaning hammasida), 57 ta qo'llanmaning o'zi, 44 ta boshqa fan/boshqa topshiriq/bo'sh. Rasmli ishlar ekranda ko'rilgan: taqdimot slaydlari, AI chat kod bloklari, AI "terminal" rasmlari, qo'llanma rasmlari skrinshot hisoblanmagan; matnda "kutiladigan/namunaviy natija" = bajarilmagan.
- Brauzerdan diskka katta matn: `get_page_text` (~25 KB bo'laklar). Localhost'ga fetch (127.0.0.1) Chrome'da osilib qoladi (Local Network Access ruxsati) — ishlatmang.
- Ogohlantirish: LMS bitta sessiya so'rovlarini navbat bilan bajaradi (~10–28 fayl/daqiqa); parallel ko'p so'rov va keshda katta buferlar tabni qotiradi.
- Foydalanuvchi qarori: avto-tekshiruv + shubhalisini qo'lda; ko'chirma (bir xil fayl yoki matn >=60%) = 0 ball + izoh; natija Excel.
- Usul: grading jadvali `/mod/assign/view.php?id=<cmid>&action=grading&perpage=-1` (shu yil = sana >= 2026-09; oy nomlari "oktabr", "sentabr" ham uchraydi). Fayllar brauzerda fetch, pdf.js `import('/mod/fsturead/vendor/pdfjs/legacy/build/pdf.mjs')`, DOCX — DecompressionStream bilan zip. Diskka yuklanmaydi. Uzoq ishni fonda yurgizing (javascript_tool 45 s limit).
- Foydalanuvchi: "ko'pchilikni yiqitib bo'lmaydi" — Excel'da asl baho turadi + yashil "Yumshatilgan" ustun: kritik (qo'llanmaning o'zi, boshqa fan, ish yo'q) = 0; ko'chirma = 60%; o'z hisoboti skrinshotsiz = 70% (shablon/familiyasiz 60%); zaif urinish = 50%; haqiqiy ish o'zgarmaydi. Har bir ishga "Talabaga izoh (fikr-mulohaza)" ustuni ham yoziladi (nima yetishmaydi, nima qilish kerak; boshqa talaba nomi yozilmaydi). MB'ga ham shunday. Generator: sessiya scratchpad'idagi `make_xlsx.py` (KT).
- Mezon (100): 1-band 20, 2-band 20, haqiqiy PT skrinshot 40, o'z familiyasi 10, rasmiylashtirish 10. Ko'p talabalar AI hisobot topshiradi: "[F.I.Sh.]", "Karimov", "N=7" shablonlari, AI chizgan sxema/slayd — skrinshot hisoblanmaydi; rasmli ishlarni albatta ekranda ko'ring (canvas overlay + screenshot).
- Natijani brauzerdan olish: `<article>` ga matn yozib `get_page_text` (tab/newline yo'qoladi — `|` va ` ## ` ajratgich).

## Bajarilgan (2026-12-08)
- LMS'dan KT va MB'ning hamma asl fayllari (67 ta, 64 MB) `KT/N-dars`, `MB/N-dars` ga yuklandi (39 tasi yangi, qolgani aynan shunday bor edi). LMS'da "kurs tarkibini yuklab olish" yo'q. Ishlagan usul: brauzerda fayllarni ketma-ket `fetch` qilib JS'da ZIP (store, CRC32) yig'ish → `<a download>` bilan bitta yuklab olish (`Downloads/`) → Python bilan papkalarga joylash (md5 bir xil bo'lsa o'tkazib yuborish). Skan va yig'ish fonda (`window.__...`), natija `<article>` + `get_page_text` orqali.
- backlog-starter lokal `setup.mjs` bilan o'rnatildi (GitHub bilan bir xil versiya, 88f5edd): `.claude/`, `.obsidian/`, `backlog/`, `scripts/board.mjs`, `AGENTS.md`, `.gitignore`. DoD: "Materiallar dars oldidan tekshirildi", "Dars xulosasi yozildi"; label: maruza, amaliy, tashkiliy.
- 23 vazifa. Tashkiliy: TASK-1 (Packet Tracer), 2 (KT e'lon), 3 (MB e'lon), 5 (MBBT muhiti), 11 (kurs 36). KT darslari: 4 (1-ma'ruza), 8, 9, 15, 16, 17, 18 (1–6-amaliy), 22, 23 (2–3-ma'ruza). MB darslari: 6 (1-ma'ruza), 7, 10, 12, 14 (1–4-amaliy), 13, 19 (2–3-ma'ruza), 20, 21 (5–6-amaliy). Ko'p qatorli tavsifli vazifani PowerShell orqali emas, Node `spawnSync(node, [cli.js, ...])` bilan yarating (`C:/nvm4w/nodejs/node_modules/backlog.md/cli.js`).

## Bajarilgan (2026-12-14)
- KT: "13-amaliy mashg'ulot topshirig'i", cmid 23857, 13-hafta (test 3484 oldida), OCHIQ (foydalanuvchi ruxsati bilan), `13-Amaliy.pdf` (8 bet: CLI rejimlari, parollar, Telnet/SSH, port security) biriktirilgan; mazmuni onlayn 3-amaliy darsi (15.12) bilan bir xil. Generator: `KT/onlayn/make_amaliy13_pdf.py <scratch dir>`. KT 12-hafta topshirig'i qo'yilmadi (faqat joriy hafta). MB 13-hafta: 3620 eski yildan bor.

## Keyingi rejalar (foydalanuvchi aytgan, hali boshlanmagan)
- Ma'ruza uchun **video dars matni** (nutq/speech): "N-dars" PDF'laridan, jonli so'zlashuv tilida, o'zbekcha, kamera oldida o'qishga qulay tuzilma bilan.
Boshlashdan oldin qaysi kurs/hafta/mavzu ekanini va kerakli uzunlikni so'rang.

## Qoidalar
- Talabalarga ko'rinadigan o'zgarishdan (ochish) oldin foydalanuvchidan so'rang.
- Moodle'da nima yaratganingizni (qaysi bo'limga) tekshirib keyin ayting, taxmin qilmang.
