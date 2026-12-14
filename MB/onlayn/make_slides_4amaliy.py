# -*- coding: utf-8 -*-
"""MB 4-amaliy (kurs 19, o'zbekcha): JOIN, ichki so'rovlar, VIEW va indeks — 3-amaliy 2-versiyasining davomi.

Baza — kechagi familiya_univer2 (2-amaliydagi 5 ta jadval, 3-amaliyda to'ldirilgan) + bugungi 2 ta yangilik:
yangi fan (imtihoni hali bo'lmagan) va ko'chib kelgan talaba (hali bahosi yo'q) — LEFT JOIN shular uchun kerak.
Har misol ikki slaydda (2-versiyadagidek): A — ma'lumot va kerakli natija, B — xuddi shu + SQL.

Ishga tushirish (3 qadam):
  1) python MB/onlayn/make_slides_4amaliy.py --dump qadamlar.json
  2) node pglite_run.mjs qadamlar.json MB/onlayn/natijalar_4amaliy.json   (PGlite = PostgreSQL 19.0, WASM)
  3) python MB/onlayn/make_slides_4amaliy.py [--no-pdf]
Natija: MB/onlayn/4-amaliy/slaydlar.pptx, .pdf, namoyish.sql, pgadmin.md.
Slayddagi hamma natija jadvali natijalar_4amaliy.json dan olinadi — ya'ni PostgreSQL'ning o'zi chiqargan.
Uslub va vositalar: KT/onlayn/pptx_kit.py (oq fon, Calibri, bitta ko'k rang).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "KT" / "onlayn"))
from pptx_kit import (BLUE, CODEBG, DARK, GRAY, GREEN, LIGHT, NAVY, ORANGE, PALE, RED, WHITE, Deck, _cell,  # noqa: E402
                      box, export_pdf, line, poll, rgb, table, text)
from pptx_kit import code as _code  # noqa: E402

OUT = ROOT / "MB/onlayn/4-amaliy"
RES_FILE = ROOT / "MB/onlayn/natijalar_4amaliy.json"
HINT = "Javobni BBB so'rovnomasida belgilang."
HL = "FFE699"  # sariq marker — kerakli qatorlar

# ======================================================================
# Ma'lumot — kechagi baza (3-amaliy 2-versiya, 1-blok) + bugungi 2-blok
# ======================================================================
FAKULTET = [(1, "Kompyuter injiniringi", "Nazarov B."), (2, "Iqtisodiyot", None), (3, "Energetika", "Saidova M.")]
GURUH = [(1, "KI-25", 1, 1), (2, "SI-25", 1, 1), (3, "IQ-24", 2, 2)]
TALABA = [
    (1, "Karimov", "Aziz", "2006-03-15", "+998901112233", 1),
    (2, "Rahimova", "Dilnoza", "2005-11-02", "+998935554466", 1),
    (3, "Toshmatov", "Jasur", "2006-07-21", "+998977001122", 2),
    (4, "Yusupova", "Madina", "2004-01-30", None, 3),
    (5, "G'ulomov", "Sardor", "2006-09-09", "+998998887766", 2),
    (6, "Qodirov", "Bobur", "2005-06-12", "+998915550011", 1),
    (7, "Ergasheva", "Nodira", "2006-12-14", "+998901234567", 1),
    (8, "Hamidov", "Otabek", "2005-05-05", None, 3),
    (9, "Nurmatova", "Malika", "2006-02-28", "+998940001122", 2),
    (10, "Abdullayev", "Javohir", "2007-01-10", "+998996543210", 1),
    (11, "Sobirova", "Shahzoda", "2004-08-19", "+998977778899", 3),
    (12, "Tolipov", "Sardor", "2007-04-03", "+998903334455", 2),
    (13, "Usmonov", "Jahongir", "2006-10-05", "+998977774411", 2),  # bugun qo'shiladi (2-blok)
]
FAN = [(1, "Ma'lumotlar bazasi", 6), (2, "Kompyuter tarmoqlari", 5), (3, "Oliy matematika", 6),
       (4, "Dasturlash asoslari", 5)]  # 4 — bugun qo'shiladi
D10, D11, D12 = "2026-12-10", "2026-12-11", "2026-12-12"
BAHO = [
    (1, 1, 86, D10), (2, 1, 92, D10), (3, 1, 58, D10), (4, 1, 77, D12), (5, 1, 64, D10),
    (6, 1, 85, D10), (7, 1, 95, D10), (8, 1, 45, D10), (9, 1, 73, D10), (11, 1, 90, D10),
    (1, 2, 74, D11), (2, 2, 89, D11), (5, 2, 81, D11), (7, 2, 96, D11), (10, 2, 55, D11), (12, 2, 78, D11),
    (1, 3, 94, D12), (3, 3, 65, D12), (4, 3, 70, D12), (7, 3, 91, D12), (8, 3, 60, D12), (9, 3, 62, D12),
    (11, 3, 93, D12), (12, 3, 52, D12),
]
FAM = {t[0]: t[1] for t in TALABA}
FAN_Q = {1: "MB", 2: "KT", 3: "Oliy mat.", 4: "Dasturlash"}

# 1-blok — aynan 3-amaliy 2-versiyadagi (14.12 darsida bajarilgan) matn: SERIAL, id'larsiz INSERT.
SETUP1 = """CREATE TABLE fakultet (
    fakultet_id  SERIAL PRIMARY KEY,
    nomi         VARCHAR(100) NOT NULL UNIQUE,
    dekan        VARCHAR(60)
);
CREATE TABLE guruh (
    guruh_id     SERIAL PRIMARY KEY,
    nomi         VARCHAR(20) NOT NULL UNIQUE,
    kurs         SMALLINT NOT NULL CHECK (kurs BETWEEN 1 AND 4),
    fakultet_id  INT NOT NULL,
    FOREIGN KEY (fakultet_id) REFERENCES fakultet (fakultet_id)
);
CREATE TABLE talaba (
    talaba_id      SERIAL PRIMARY KEY,
    familiya       VARCHAR(40) NOT NULL,
    ism            VARCHAR(40) NOT NULL,
    tugilgan_sana  DATE,
    telefon        VARCHAR(13) UNIQUE,
    guruh_id       INT NOT NULL,
    FOREIGN KEY (guruh_id) REFERENCES guruh (guruh_id)
);
CREATE TABLE fan (
    fan_id  SERIAL PRIMARY KEY,
    nomi    VARCHAR(80) NOT NULL UNIQUE,
    kredit  SMALLINT NOT NULL DEFAULT 6 CHECK (kredit BETWEEN 1 AND 10)
);
CREATE TABLE baho (
    talaba_id  INT,
    fan_id     INT,
    ball       SMALLINT NOT NULL CHECK (ball BETWEEN 0 AND 100),
    sana       DATE NOT NULL DEFAULT CURRENT_DATE,
    PRIMARY KEY (talaba_id, fan_id),
    FOREIGN KEY (talaba_id) REFERENCES talaba (talaba_id) ON DELETE CASCADE,
    FOREIGN KEY (fan_id) REFERENCES fan (fan_id)
);
INSERT INTO fakultet (nomi, dekan) VALUES
('Kompyuter injiniringi', 'Nazarov B.'), ('Iqtisodiyot', NULL), ('Energetika', 'Saidova M.');
INSERT INTO guruh (nomi, kurs, fakultet_id) VALUES
('KI-25', 1, 1), ('SI-25', 1, 1), ('IQ-24', 2, 2);
INSERT INTO talaba (familiya, ism, tugilgan_sana, telefon, guruh_id) VALUES
('Karimov', 'Aziz', '2006-03-15', '+998901112233', 1),
('Rahimova', 'Dilnoza', '2005-11-02', '+998935554466', 1),
('Toshmatov', 'Jasur', '2006-07-21', '+998977001122', 2),
('Yusupova', 'Madina', '2004-01-30', NULL, 3),
('G''ulomov', 'Sardor', '2006-09-09', '+998998887766', 2),
('Qodirov', 'Bobur', '2005-06-12', '+998915550011', 1),
('Ergasheva', 'Nodira', '2006-12-14', '+998901234567', 1),
('Hamidov', 'Otabek', '2005-05-05', NULL, 3),
('Nurmatova', 'Malika', '2006-02-28', '+998940001122', 2),
('Abdullayev', 'Javohir', '2007-01-10', '+998996543210', 1),
('Sobirova', 'Shahzoda', '2004-08-19', '+998977778899', 3),
('Tolipov', 'Sardor', '2007-04-03', '+998903334455', 2);
INSERT INTO fan (nomi, kredit) VALUES
('Ma''lumotlar bazasi', 6), ('Kompyuter tarmoqlari', 5), ('Oliy matematika', 6);
INSERT INTO baho VALUES
(1, 1, 86, '2026-12-10'), (2, 1, 92, '2026-12-10'), (3, 1, 58, '2026-12-10'), (4, 1, 77, '2026-12-12'),
(5, 1, 64, '2026-12-10'), (6, 1, 85, '2026-12-10'), (7, 1, 95, '2026-12-10'), (8, 1, 45, '2026-12-10'),
(9, 1, 73, '2026-12-10'), (11, 1, 90, '2026-12-10'), (1, 2, 74, '2026-12-11'), (2, 2, 89, '2026-12-11'),
(5, 2, 81, '2026-12-11'), (7, 2, 96, '2026-12-11'), (10, 2, 55, '2026-12-11'), (12, 2, 78, '2026-12-11'),
(1, 3, 94, '2026-12-12'), (3, 3, 65, '2026-12-12'), (4, 3, 70, '2026-12-12'), (7, 3, 91, '2026-12-12'),
(8, 3, 60, '2026-12-12'), (9, 3, 62, '2026-12-12'), (11, 3, 93, '2026-12-12'), (12, 3, 52, '2026-12-12');"""

SETUP2 = """INSERT INTO fan (nomi, kredit) VALUES
('Dasturlash asoslari', 5);
INSERT INTO talaba (familiya, ism, tugilgan_sana, telefon, guruh_id) VALUES
('Usmonov', 'Jahongir', '2006-10-05', '+998977774411', 2);"""

BIG = """CREATE TABLE abituriyent (
    id        SERIAL PRIMARY KEY,
    pasport   VARCHAR(9) NOT NULL,
    familiya  VARCHAR(40) NOT NULL,
    viloyat   VARCHAR(30) NOT NULL,
    ball      NUMERIC(4,1) NOT NULL
);
INSERT INTO abituriyent (pasport, familiya, viloyat, ball)
SELECT 'AD' || LPAD(n::text, 7, '0'),
       (ARRAY['Karimov', 'Rahimova', 'Toshmatov', 'Yusupova',
              'Qodirov', 'Ergasheva'])[n % 6 + 1],
       (ARRAY['Toshkent', 'Samarqand', 'Buxoro', 'Andijon',
              'Namangan', 'Xorazm', 'Qashqadaryo'])[n % 7 + 1],
       (n * 37 % 1890) / 10.0
FROM generate_series(1, 1000000) AS n;
ANALYZE abituriyent;"""

# ======================================================================
# So'rovlar — bajarilish tartibida (namoyish.sql ham shu tartibda)
# ======================================================================
STEPS = []   # (key, sql, mode)
Q = {}       # key → {comment, sql, mode, block}
USED = {}    # key → slayd raqamlari
_block = [None]


def block(title):
    _block[0] = title


def q(key, comment, sql, mode="query"):
    sql = sql.strip("\n")
    Q[key] = {"comment": comment, "sql": sql, "mode": mode, "block": _block[0]}
    STEPS.append((key, sql, mode))


block("1-blok. Kecha qatnashmaganlar uchun: jadvallar va ma'lumot (3-amaliydagi 1-blokning o'zi)")
q("setup1", "Faqat familiya_univer2 bazasi bo'lmaganlar bajaradi", SETUP1, "exec")
block("2-blok. Bugungi yangiliklar — HAMMA bajaradi")
q("setup2", "Yangi fan (imtihoni hali yo'q) va ko'chib kelgan talaba (bahosi hali yo'q)", SETUP2, "exec")
q("check", "Tekshirish: har jadvalda nechta qator", """
SELECT (SELECT COUNT(*) FROM fakultet) AS fakultet, (SELECT COUNT(*) FROM guruh) AS guruh,
       (SELECT COUNT(*) FROM talaba) AS talaba, (SELECT COUNT(*) FROM fan) AS fan,
       (SELECT COUNT(*) FROM baho) AS baho;""")

block("3-blok. JOIN: ikki va uch jadval")
q("j_guruh", "Talabalar ro'yxati — guruh nomi bilan", """
SELECT talaba.familiya, talaba.ism, guruh.nomi
FROM talaba
JOIN guruh ON talaba.guruh_id = guruh.guruh_id
ORDER BY guruh.nomi, talaba.familiya;""")
q("j_alias", "Xuddi shu — qisqa nomlar (alias) bilan", """
SELECT t.familiya, t.ism, g.nomi AS guruh
FROM talaba t
JOIN guruh g ON t.guruh_id = g.guruh_id
ORDER BY g.nomi, t.familiya;""")
q("j_ambig_err", "XATO · guruh_id ikkala jadvalda bor — qaysi biri?", """
SELECT familiya, guruh_id, nomi
FROM talaba
JOIN guruh ON talaba.guruh_id = guruh.guruh_id;""")
q("j_alias_err", "XATO · qisqa nom berilgandan keyin to'liq nom ishlamaydi", """
SELECT talaba.familiya
FROM talaba t
JOIN guruh g ON t.guruh_id = g.guruh_id;""")
q("j_noon_err", "XATO · ON yozilmagan", "SELECT * FROM talaba JOIN guruh;")
q("cross", "JOIN'siz (vergul bilan), WHERE'siz: har talaba × har guruh = 13 × 3", """
SELECT t.familiya, g.nomi
FROM talaba t, guruh g
ORDER BY t.talaba_id, g.guruh_id;""")
q("cross_ok", "Eski yozuv, WHERE bilan — JOIN bilan bir xil natija", """
SELECT t.familiya, g.nomi
FROM talaba t, guruh g
WHERE t.guruh_id = g.guruh_id
ORDER BY g.nomi, t.familiya;""")
q("j_qarz", "Qarzdorlar — ism va fan nomi bilan (kecha: talaba_id 3, 8, 10, 12)", """
SELECT t.familiya, t.ism, f.nomi AS fan, b.ball
FROM baho b
JOIN talaba t ON b.talaba_id = t.talaba_id
JOIN fan f    ON b.fan_id = f.fan_id
WHERE b.ball < 60
ORDER BY b.ball;""")
q("j_ergasheva", "Ergasheva Nodiraning baholari (id'sini bilmasak ham)", """
SELECT f.nomi AS fan, b.ball, b.sana
FROM baho b
JOIN talaba t ON b.talaba_id = t.talaba_id
JOIN fan f    ON b.fan_id = f.fan_id
WHERE t.familiya = 'Ergasheva'
ORDER BY b.sana;""")
q("j_fan_avg", "Qaysi fan eng qiyin — fan nomi bilan", """
SELECT f.nomi AS fan, COUNT(*) AS baholar,
       ROUND(AVG(b.ball), 1) AS ortacha
FROM baho b
JOIN fan f ON b.fan_id = f.fan_id
GROUP BY f.nomi
ORDER BY ortacha;""")
q("j_guruh_avg", "Qaysi guruh yaxshiroq o'qiydi: baho → talaba → guruh", """
SELECT g.nomi AS guruh, COUNT(*) AS baholar,
       ROUND(AVG(b.ball), 1) AS ortacha
FROM baho b
JOIN talaba t ON b.talaba_id = t.talaba_id
JOIN guruh g  ON t.guruh_id = g.guruh_id
GROUP BY g.nomi
ORDER BY ortacha DESC;""")
q("j_fak", "Har fakultetda nechta talaba: talaba → guruh → fakultet", """
SELECT f.nomi AS fakultet, COUNT(*) AS talabalar
FROM talaba t
JOIN guruh g    ON t.guruh_id = g.guruh_id
JOIN fakultet f ON g.fakultet_id = f.fakultet_id
GROUP BY f.nomi
ORDER BY talabalar DESC;""")
q("j_nomi_err", "XATO · nomi — ham guruhda, ham fakultetda", """
SELECT nomi, COUNT(*)
FROM talaba t
JOIN guruh g    ON t.guruh_id = g.guruh_id
JOIN fakultet f ON g.fakultet_id = f.fakultet_id
GROUP BY nomi;""")

block("4-blok. LEFT JOIN: juftligi yo'q qatorlar ham")
q("l_inner", "JOIN bilan: Usmonov tushib qoladi (12 qator)", """
SELECT t.familiya, t.ism,
       COUNT(b.fan_id) AS imtihonlar
FROM talaba t
JOIN baho b ON t.talaba_id = b.talaba_id
GROUP BY t.familiya, t.ism
ORDER BY imtihonlar, t.familiya;""")
q("l_count", "LEFT JOIN: har talaba nechta imtihon topshirgan — hammasi, Usmonov ham", """
SELECT t.familiya, t.ism,
       COUNT(b.fan_id) AS imtihonlar
FROM talaba t
LEFT JOIN baho b ON t.talaba_id = b.talaba_id
GROUP BY t.familiya, t.ism
ORDER BY imtihonlar, t.familiya;""")
q("l_star", "COUNT(*) bilan — Usmonovga 1 chiqadi (NULL qator ham qator)", """
SELECT t.familiya, COUNT(*) AS imtihonlar
FROM talaba t
LEFT JOIN baho b ON t.talaba_id = b.talaba_id
GROUP BY t.familiya
ORDER BY imtihonlar, t.familiya
LIMIT 3;""")
q("l_raw", "LEFT JOIN natijasi guruhlashsiz: 24 juft + Usmonov", """
SELECT t.familiya, b.fan_id, b.ball
FROM talaba t
LEFT JOIN baho b ON t.talaba_id = b.talaba_id
ORDER BY t.talaba_id, b.fan_id;""")
q("l_none", "Hali bitta ham bahosi yo'q talabalar", """
SELECT t.familiya, t.ism
FROM talaba t
LEFT JOIN baho b ON t.talaba_id = b.talaba_id
WHERE b.talaba_id IS NULL;""")
q("l_fan_none", "Imtihoni hali bo'lmagan fanlar", """
SELECT f.nomi
FROM fan f
LEFT JOIN baho b ON f.fan_id = b.fan_id
WHERE b.fan_id IS NULL;""")
q("l_fan_count", "Hamma fanlar va baholar soni (imtihoni bo'lmagani — 0)", """
SELECT f.nomi AS fan, COUNT(b.ball) AS baholar
FROM fan f
LEFT JOIN baho b ON f.fan_id = b.fan_id
GROUP BY f.nomi
ORDER BY baholar DESC;""")
q("l_fak", "Har fakultetda nechta guruh (Energetikada — 0)", """
SELECT f.nomi AS fakultet, COUNT(g.guruh_id) AS guruhlar
FROM fakultet f
LEFT JOIN guruh g ON f.fakultet_id = g.fakultet_id
GROUP BY f.nomi
ORDER BY guruhlar DESC;""")
q("l_where", "Tuzoq: o'ng jadval sharti WHERE'da — LEFT JOIN oddiy JOIN'ga aylanadi", """
SELECT t.familiya, b.ball
FROM talaba t
LEFT JOIN baho b ON t.talaba_id = b.talaba_id
WHERE b.fan_id = 1
ORDER BY t.familiya;""")
q("l_on", "To'g'risi: shart ON'da — 13 qator, MB topshirmaganlarda [null]", """
SELECT t.familiya, b.ball
FROM talaba t
LEFT JOIN baho b ON t.talaba_id = b.talaba_id
               AND b.fan_id = 1
ORDER BY t.familiya;""")
VJ = "(VALUES ('Karimov'), ('Rahimova'), ('Toshmatov')) AS j(familiya)"
VK = "(VALUES ('Rahimova'), ('Toshmatov'), ('Mehmon_77')) AS k(familiya)"
for kind, nm in (("JOIN", "INNER"), ("LEFT JOIN", "LEFT"), ("RIGHT JOIN", "RIGHT"), ("FULL JOIN", "FULL")):
    q(f"v_{nm.lower()}", f"{nm}: jurnal (LMS) va BBB'ga kirganlar", f"""
SELECT j.familiya AS jurnalda, k.familiya AS bbb_da
FROM {VJ}
{kind} {VK}
  ON j.familiya = k.familiya
ORDER BY COALESCE(j.familiya, k.familiya);""")

block("5-blok. Ichki so'rovlar (subquery)")
q("s_avg_err", "XATO · WHERE'da AVG — kechagi xato", """
SELECT talaba_id, ball
FROM baho
WHERE fan_id = 1 AND ball > AVG(ball);""")
q("s_avg_in", "Ichki so'rovning o'zi: MB bo'yicha o'rtacha", "SELECT ROUND(AVG(ball), 1) FROM baho WHERE fan_id = 1;")
q("s_avg", "MB'dan o'rtachadan yuqori ball olganlar", """
SELECT t.familiya, b.ball
FROM baho b
JOIN talaba t ON b.talaba_id = t.talaba_id
WHERE b.fan_id = 1
  AND b.ball > (SELECT AVG(ball) FROM baho
                WHERE fan_id = 1)
ORDER BY b.ball DESC;""")
q("s_in_in", "Ichki so'rovning o'zi: MB qarzdorlari", "SELECT talaba_id FROM baho WHERE fan_id = 1 AND ball < 60;")
q("s_in", "MB qarzdorlariga qo'ng'iroq: telefonlar", """
SELECT familiya, ism, telefon
FROM talaba
WHERE talaba_id IN (
  SELECT talaba_id FROM baho
  WHERE fan_id = 1 AND ball < 60)
ORDER BY familiya;""")
q("s_notin", "KT imtihoniga kirmaganlar: NOT IN", """
SELECT familiya, ism
FROM talaba
WHERE talaba_id NOT IN (
  SELECT talaba_id FROM baho
  WHERE fan_id = 2)
ORDER BY familiya;""")
q("s_exists", "Kamida bitta 5 bahosi (90+) borlar: EXISTS", """
SELECT t.familiya, t.ism
FROM talaba t
WHERE EXISTS (
  SELECT 1 FROM baho b
  WHERE b.talaba_id = t.talaba_id
    AND b.ball >= 90)
ORDER BY t.familiya;""")
q("s_none_in", "Bahosi yo'qlar: NOT IN", """
SELECT familiya, ism
FROM talaba
WHERE talaba_id NOT IN (
  SELECT talaba_id FROM baho);""")
q("s_none_ex", "Bahosi yo'qlar: NOT EXISTS", """
SELECT t.familiya, t.ism
FROM talaba t
WHERE NOT EXISTS (
  SELECT 1 FROM baho b
  WHERE b.talaba_id = t.talaba_id);""")

block("6-blok. VIEW — saqlangan so'rov")
q("v_create", "Jurnal: kim, qaysi guruh, qaysi fan, ball — bitta VIEW", """
CREATE VIEW jurnal AS
SELECT t.familiya, t.ism, g.nomi AS guruh,
       f.nomi AS fan, b.ball, b.sana
FROM baho b
JOIN talaba t ON b.talaba_id = t.talaba_id
JOIN guruh g  ON t.guruh_id = g.guruh_id
JOIN fan f    ON b.fan_id = f.fan_id;""")
q("v_select", "VIEW'dan — xuddi jadvaldan: IQ-24 jurnali", """
SELECT familiya, fan, ball
FROM jurnal
WHERE guruh = 'IQ-24'
ORDER BY familiya, fan;""")
q("v_group", "Guruhlar reytingi endi uch qator", """
SELECT guruh, ROUND(AVG(ball), 1) AS ortacha
FROM jurnal
GROUP BY guruh
ORDER BY ortacha DESC;""")
q("v_before", "Hamidov qayta topshirishdan oldin", """
SELECT fan, ball FROM jurnal
WHERE familiya = 'Hamidov'
ORDER BY fan;""")
q("v_update", "Hamidov MB'dan qayta topshirdi: 45 → 71 (talaba_id = 8)", """
UPDATE baho SET ball = 71
WHERE talaba_id = 8 AND fan_id = 1;""")
q("v_after", "VIEW'ni qayta yaratmadik — o'zi yangilandi", """
SELECT fan, ball FROM jurnal
WHERE familiya = 'Hamidov'
ORDER BY fan;""")

block("7-blok. Indeks: 1 000 000 qatorli jadvalda qidiruv")
q("big", "Katta jadval: 1 000 000 abituriyent (3–10 soniya)", BIG, "exec")
q("big_count", "Nechta qator?", "SELECT COUNT(*) FROM abituriyent;")
q("big_find", "Pasport bo'yicha qidiruv", "SELECT * FROM abituriyent WHERE pasport = 'AD0777777';")
q("big_set", "Soddalik uchun: bitta jarayon o'qisin (faqat shu Query Tool oynasi uchun)",
  "SET max_parallel_workers_per_gather = 0;")
q("e_before", "Indekssiz: baza so'rovni qanday bajardi?", """
EXPLAIN ANALYZE
SELECT * FROM abituriyent WHERE pasport = 'AD0777777';""")
q("ix", "Indeks yaratamiz", "CREATE INDEX idx_pasport ON abituriyent (pasport);")
q("e_after", "Indeks bilan — xuddi o'sha so'rov", """
EXPLAIN ANALYZE
SELECT * FROM abituriyent WHERE pasport = 'AD0777777';""")
q("big_size", "Indeksning narxi: joy", """
SELECT pg_size_pretty(pg_relation_size('abituriyent')) AS jadval,
       pg_size_pretty(pg_relation_size('idx_pasport'))  AS indeks;""")
q("pk_idx", "PRIMARY KEY va UNIQUE o'zi indeks yaratadi", """
SELECT indexname FROM pg_indexes
WHERE tablename = 'talaba';""")

BLOCK_ORDER = []
for k, v in Q.items():
    if v["block"] not in BLOCK_ORDER:
        BLOCK_ORDER.append(v["block"])

R = {}


def load_results():
    global R
    if RES_FILE.exists():
        R = json.loads(RES_FILE.read_text(encoding="utf-8"))
    else:
        print("DIQQAT: natijalar fayli yo'q —", RES_FILE)
        R = {}


def res(key):
    r = R.get(key)
    if r is None:
        raise KeyError(f"natija yo'q: {key}")
    return r


def cols_rows(key):
    r = res(key)
    if r.get("error"):
        raise ValueError(f"{key}: kutilmagan xato {r['error']}")
    return tuple(r["cols"]), [tuple(x) for x in r["rows"]]


def err(key):
    r = res(key)
    if not r.get("error"):
        raise ValueError(f"{key}: xato kutilgan edi")
    return r["error"]


# ======================================================================
# Slayd vositalari (2-versiyadagidek)
# ======================================================================
LX, RX, RW = 0.6, 8.0, 4.75
LBL_Y, TBL_Y = 1.36, 1.76
WID = {"talaba_id": 0.95, "familiya": 1.25, "ism": 1.0, "tugilgan_sana": 1.45, "telefon": 1.5, "guruh_id": 0.9,
       "fan_id": 0.75, "ball": 0.6, "sana": 1.15, "baholar": 0.95, "ortacha": 0.95, "talabalar": 1.0,
       "kredit": 0.8, "imtihonlar": 1.15, "guruhlar": 1.0, "fakultet_id": 1.1, "count": 0.8, "kurs": 0.6,
       "nomi": 1.9, "fan": 1.9, "guruh": 0.85, "fakultet": 2.1, "jurnalda": 1.2, "bbb_da": 1.2, "dekan": 1.3}
CENTER = {"talaba_id", "fan_id", "guruh_id", "ball", "kurs", "kredit", "fakultet_id", "baholar", "ortacha",
          "talabalar", "imtihonlar", "guruhlar", "count"}
MINI_Y = 1.76          # "1. Ma'lumot" ostidagi kichik jadval sarlavhasi (jadvalning o'zi +0.33 da)
SHRUNK = []            # shrift kichraytirilgan kod bloklari (tekshirish uchun)


def fit_size(lines, w, size, min_size=10.0):
    """Consolas: belgi kengligi ≈ 0.55 em. Eng uzun satr sig'maguncha shriftni kichraytiradi."""
    n = max((len(ln[0] if isinstance(ln, tuple) else ln) for ln in lines), default=1)
    s0 = size
    while size > min_size and n * 0.55 * size / 72 + 0.32 > w:
        size -= 0.5
    if size != s0:
        SHRUNK.append((s0, size, n, w))
    return size


def code(s, x, y, w, h, lines, size=14, fill=CODEBG, min_size=10.0):
    return _code(s, x, y, w, h, lines, size=fit_size(lines, w, size, min_size), fill=fill)


def fmt(v):
    return "[null]" if v is None else str(v)


def fit(cols, widths, size):
    widths = list(widths or [WID.get(c, 1.2) for c in cols])
    return [max(w, len(c) * size * 0.0066 + 0.22) for c, w in zip(cols, widths)]


def lbl(s, x, y, t, w=7.0, size=15, color=BLUE):
    text(s, x, y, w, 0.36, [t], size=size, bold=True, color=color, space=0)


def caption(s, x, y, w, t, size=13, color=GRAY, h=0.4):
    text(s, x, y, w, h, [t], size=size, color=color, space=0)


def dtable(s, x, y, cols, rows, widths=None, size=13, row_h=0.34, hl=(), hl_cols=(), fills=None, colors=None,
           bold=(), hl_fill=HL, col_fills=None, center=None):
    widths = fit(cols, widths, size)
    cen = CENTER if center is None else center
    aligns = "".join("c" if c in cen else "l" for c in cols)
    disp = [[fmt(v) for v in r] for r in rows]
    gf = table(s, x, y, sum(widths), [list(cols)] + disp, widths, size=size, row_h=row_h, aligns=aligns)
    t = gf.table
    for ci in hl_cols:
        _cell(t.cell(0, ci), HL)
    for ci, f in (col_fills or {}).items():
        _cell(t.cell(0, ci), f)
    for ri in range(len(rows)):
        for ci in range(len(cols)):
            fill = (fills or {}).get(ri)
            if ci in (col_fills or {}):
                fill = col_fills[ci]
            if ri in hl or ci in hl_cols:
                fill = hl_fill
            if fill:
                _cell(t.cell(ri + 1, ci), fill)
            col = (colors or {}).get((ri, ci)) or (GRAY if disp[ri][ci] == "[null]" else None)
            if col or (ri, ci) in bold:
                for p in t.cell(ri + 1, ci).text_frame.paragraphs:
                    for r in p.runs:
                        if col:
                            r.font.color.rgb = rgb(col)
                        if (ri, ci) in bold:
                            r.font.bold = True
    return sum(widths)


def mini(s, x, y, title, cols, rows, widths=None, size=12, row_h=0.29, title_color=NAVY, **kw):
    """Sarlavhali kichik jadval: sarlavha jadval ustida. Pastki chegara y'ini qaytaradi."""
    text(s, x, y, 4.5, 0.32, [title], size=13, bold=True, color=title_color, space=0)
    dtable(s, x, y + 0.33, cols, rows, widths, size=size, row_h=row_h, **kw)
    return y + 0.33 + row_h * (len(rows) + 1)


def side_notes(s, x, y, row_h, notes, w=1.9, size=12, color=GRAY):
    for i, n in enumerate(notes):
        if n:
            text(s, x, y + row_h * (i + 1), w, row_h, [n], size=size, color=color, anchor="middle", space=0)


def halves(s, x, y, cols, rows, widths=None, gap=0.15, hl=(), fills=None, colors=None, bold=(), **kw):
    widths = fit(cols, widths, kw.get("size", 13))
    n = (len(rows) + 1) // 2
    xs = [x, x + sum(widths) + gap]
    for k in range(2):
        lo, hi = k * n, min(len(rows), (k + 1) * n)
        dtable(s, xs[k], y, cols, rows[lo:hi], widths, hl={i - lo for i in hl if lo <= i < hi},
               fills={i - lo: f for i, f in (fills or {}).items() if lo <= i < hi},
               colors={(i - lo, c): f for (i, c), f in (colors or {}).items() if lo <= i < hi},
               bold={(i - lo, c) for (i, c) in bold if lo <= i < hi}, **kw)
    return xs


def need(s, key, widths=None, x=RX, y=TBL_Y, size=14, row_h=0.34, notes=None, limit=None,
         label="2. Kerakli natija", w=RW, hl=(), notes_w=None):
    cols, rows = cols_rows(key)
    lbl(s, x, LBL_Y if y == TBL_Y else y - 0.4, label, w=w)
    shown = rows[:limit] if limit else rows
    widths = fit(cols, widths, size)
    dtable(s, x, y, cols, shown, widths, size=size, row_h=row_h, hl=hl)
    if notes:
        side_notes(s, x + sum(widths) + 0.1, y, row_h, notes[:len(shown)],
                   w=notes_w or (w - sum(widths) - 0.1))
    bottom = y + row_h * (len(shown) + 1)
    if limit and len(rows) > limit:
        caption(s, x, bottom + 0.02, w, f"… jami {len(rows)} qator")
        bottom += 0.36
    return bottom


def code_h(n, size):
    return n * size * 1.2 / 72 + 0.22


def sql_lines(key, navy=(), red=()):
    out = []
    for i, ln in enumerate(Q[key]["sql"].split("\n")):
        out.append((ln, NAVY) if i in navy else ((ln, RED) if i in red else ln))
    return out


def ask(s, y, hint, x=RX, w=RW, h=None, title="**Qanday yozamiz?**"):
    lbl(s, x, y, "3. Qanday qilinadi", w=w)
    h = h or min(1.35, 6.75 - y - 0.4)
    box(s, x, y + 0.4, w, h, [title, hint], fill=WHITE, border=BLUE, dash=True, size=15,
        align="left", anchor="middle", margin=0.2, space=4)


def how(s, y, key, navy=(), size=14, notes=None, notes_size=13, x=RX, w=RW, label="3. Qanday qilinadi"):
    if label:
        lbl(s, x, y, label, w=w)
        y += 0.4
    lines = sql_lines(key, navy)
    size = fit_size(lines, w, size)
    h = code_h(len(lines), size)
    code(s, x, y, w, h, lines, size=size)
    if notes:
        text(s, x, y + h + 0.08, w, max(0.4, 6.85 - (y + h + 0.08)), notes, size=notes_size, space=3)
    return y + h


def err_box(s, x, y, w, key, size=13, prefix="ERROR: "):
    msg = prefix + err(key)
    lines, cur = [], ""
    for word in msg.split(" "):
        if len(cur) + len(word) + 1 > int(w * 72 / (size * 0.6)) - 2:
            lines.append(cur)
            cur = word
        else:
            cur = (cur + " " + word).strip()
    lines.append(cur)
    h = code_h(len(lines), size)
    code(s, x, y, w, h, [(ln, RED) for ln in lines], size=size)
    return y + h


def use(d, *keys):
    for k in keys:
        if k not in Q:
            raise KeyError(k)
        USED.setdefault(k, []).append(d.n)


def code_poll(d, label, question, options, sql=None, notes=None, opt_size=17):
    s = d.slide(label, notes=notes)
    text(s, 0.8, 1.5, 11.8, 1.2, [question], size=26, bold=True)
    y, step = 2.75, 0.8
    if sql:
        code(s, 0.8, 2.6, 11.8, code_h(len(sql), 17), sql, size=17)
        y = 2.6 + code_h(len(sql), 17) + 0.25
        step = 0.72
    for o in options:
        letter, rest = o.split(")", 1)
        rest = rest.strip()
        text(s, 1.0, y, 0.6, 0.6, [f"**{letter})**"], size=24, anchor="middle")
        text(s, 1.6, y, 11.1, 0.6, [rest], size=opt_size if rest.startswith("`") else 24, anchor="middle")
        y += step
    text(s, 0.8, 6.45, 11.8, 0.4, [HINT], size=14, color=GRAY)
    return s


def entity(s, x, y, w, name, cols, size=13, fill=NAVY):
    box(s, x, y, w, 0.42, [name], fill=fill, border=fill, size=15, bold=True, color=WHITE)
    h = 0.29 * len(cols) + 0.14
    box(s, x, y + 0.42, w, h, cols, fill=WHITE, border=BLUE, size=size, align="left", anchor="top",
        margin=0.12, space=0)
    return y + 0.42 + h


def plan_box(s, x, y, w, key, size=13, keep=None, mark=()):
    """EXPLAIN natijasi: keep — qaysi qatorlar qolsin (prefiks bo'yicha), mark — ko'k bilan belgilanadi."""
    _, rows = cols_rows(key)
    lines = [r[0] for r in rows]
    if keep:
        seen, kept = set(), []
        for ln in lines:
            k = next((k for k in keep if ln.strip().startswith(k)), None)
            if k and k not in seen:          # Buffers — faqat birinchisi (Planning ostidagisi emas)
                seen.add(k)
                kept.append(ln)
        lines = kept
    out = []
    for ln in lines:
        short = ln.replace("  (cost=", "\n    (cost=").replace(") (actual", ")\n    (actual") if len(ln) > 60 else ln
        for part in short.split("\n"):
            col = NAVY if any(m in part for m in mark) else DARK
            out.append((part, col))
    size = fit_size(out, w, size)
    h = code_h(len(out), size)
    code(s, x, y, w, h, out, size=size)
    return y + h


def plan_num(key, prefix):
    """EXPLAIN natijasidan: 'Execution Time' → '0.236 ms'; 'Buffers' → o'qilgan sahifalar soni (hit + read)."""
    _, rows = cols_rows(key)
    ln = next(r[0] for r in rows if r[0].strip().startswith(prefix))
    if prefix == "Buffers":
        import re
        return sum(int(v) for v in re.findall(r"(?:hit|read)=(\d+)", ln))
    return ln.split(":", 1)[1].strip()


def t_rows(ids, cols=(0, 1, 2)):
    by = {t[0]: t for t in TALABA}
    return [tuple(by[i][c] for c in cols) for i in ids]


# ======================================================================
# Slaydlar
# ======================================================================
def build():
    d = Deck("Ma'lumotlar bazasi · 4-amaliy mashg'ulot")
    ids13 = [t[0] for t in TALABA]
    T3 = [(t[0], t[1], t[2]) for t in TALABA]               # talaba_id, familiya, ism
    TG = [(t[0], t[1], t[5]) for t in TALABA]               # talaba_id, familiya, guruh_id

    # 1 — sarlavha
    s = d.slide()
    text(s, 0.9, 1.55, 7, 0.5, ["Ma'lumotlar bazasi"], size=20, color=BLUE)
    text(s, 0.9, 2.05, 7.2, 0.9, ["4-amaliy mashg'ulot"], size=40, bold=True, color=NAVY)
    text(s, 0.9, 3.0, 7.0, 0.8, ["JOIN: jadvallarni ulaymiz"], size=28, space=0)
    line(s, 0.95, 3.95, 7.5, 3.95, color=BLUE, width=2)
    text(s, 0.9, 4.1, 7.0, 1.3, ["Kechagi Universitet bazasi.", "Ichki so'rovlar, VIEW va indeks — 1 000 000 qatorda."],
         size=18, color=GRAY, space=2)
    use(d, "j_qarz")
    cols, rows = cols_rows("j_qarz")
    code(s, 7.9, 1.45, 4.85, code_h(6, 12), sql_lines("j_qarz"), size=12)
    dtable(s, 7.9, 3.05, cols, rows, [1.15, 0.9, 2.0, 0.55], size=12, row_h=0.32)
    text(s, 7.9, 4.75, 4.85, 0.9, ["Kechagi qarzdorlar. Kecha natijada raqamlar edi (talaba_id = 8, fan_id = 1), "
                                   "bugun — ism va fan nomi."], size=13, color=GRAY)

    # 2 — baza
    s = d.slide("Bugungi baza: kechagi familiya_univer2 + 2 ta yangilik",
                notes="2-blokni chatga tashlang (hamma bajaradi). Kecha bo'lmaganlar: avval familiya_univer2 "
                      "bazasini yaratib, 1-blokni, keyin 2-blokni bajaradi.")
    use(d, "setup2", "check")
    ents = [("fakultet", ["fakultet_id (PK)", "nomi", "dekan"], "3 qator"),
            ("guruh", ["guruh_id (PK)", "nomi", "kurs", "fakultet_id (FK)"], "3 qator"),
            ("talaba", ["talaba_id (PK)", "familiya", "ism", "tugilgan_sana", "telefon", "guruh_id (FK)"],
             "12 → **13** qator"),
            ("baho", ["talaba_id (FK)", "fan_id (FK)", "ball", "sana"], "24 qator"),
            ("fan", ["fan_id (PK)", "nomi", "kredit"], "3 → **4** qator")]
    ew, gap = 2.15, 0.35
    for k, (nm, cols_, cnt) in enumerate(ents):
        x = 0.6 + k * (ew + gap)
        bottom = entity(s, x, 1.5, ew, nm, cols_)
        text(s, x, bottom + 0.05, ew, 0.4, [cnt], size=15, color=NAVY, align="center", space=0)
        if k < len(ents) - 1:
            line(s, x + ew, 1.71, x + ew + gap, 1.71, color=BLUE, width=1.5)
    box(s, 0.6, 4.45, 7.3, 2.05, ["**Birga qilamiz**",
                                  "1. pgAdmin → kechagi `familiya_univer2` → **Query Tool**",
                                  "2. Chatdagi **2-blok**ni joylang → **F5** → pastda `INSERT 0 1`",
                                  "3. Tekshiring: `SELECT * FROM talaba;` → 13 qator",
                                  "Kecha bo'lmaganlar: `familiya_univer2` yarating → **1-blok** → **2-blok**"],
        fill=PALE, border=None, size=16, align="left", anchor="top", margin=0.22, space=6)
    text(s, 8.2, 4.45, 4.55, 2.1, ["**Yangiliklar:**",
                                   "- yangi fan — **Dasturlash asoslari**: imtihoni hali bo'lmagan;",
                                   "- **Usmonov Jahongir** boshqa OTMdan ko'chib keldi (SI-25): bahosi hali yo'q.",
                                   ("Ikkalasi bugun kerak bo'ladi.", {"color": GRAY})], size=15, space=5)

    # 3 — muammo
    s = d.slide("Kechagi muammo: natijada raqamlar")
    lbl(s, LX, LBL_Y, "Kecha: qarzdorlar", w=5)
    dtable(s, LX, TBL_Y, ("talaba_id", "fan_id", "ball"), [(3, 1, 58), (8, 1, 45), (10, 2, 55), (12, 3, 52)],
           [0.95, 0.75, 0.6], size=15, row_h=0.4, hl_cols={0, 1})
    text(s, LX, 3.95, 5.6, 1.3, ["Dekanat so'raydi: **8 kim? Qaysi fan 1?**", "Raqamni odam o'qimaydi."], size=18,
         space=6)
    lbl(s, 6.2, LBL_Y, "Javob boshqa jadvallarda", w=6)
    mini(s, 6.2, 1.76, "talaba", ("talaba_id", "familiya", "ism"), t_rows([3, 8, 10, 12]), [0.95, 1.25, 1.0],
         size=14, row_h=0.36, hl_cols={0})
    mini(s, 6.2, 4.0, "fan", ("fan_id", "nomi"), [(f[0], f[1]) for f in FAN[:3]], [0.8, 2.2], size=14,
         row_h=0.36, hl_cols={0})
    box(s, 9.75, 1.76, 3.0, 4.0, ["Baho — `baho` jadvalida,", "ism — `talaba` da,", "fan nomi — `fan` da.", "",
                                  "Ularni bitta natijaga yig'ish — **JOIN**.", "",
                                  ("Click ilovasida ham to'lov tarixida \"merchant 4521\" emas, do'kon nomi "
                                   "yoziladi: ilova nomni boshqa jadvaldan oladi.", {"size": 13, "color": GRAY})],
        fill=PALE, border=None, size=16, align="left", anchor="top", margin=0.2, space=2)

    # 4 — JOIN qanday ishlaydi
    s = d.slide("JOIN qanday ishlaydi: har qatorga juftini topib, yoniga qo'yadi")
    sample = [1, 2, 3, 4, 5]
    rh = 0.42
    text(s, LX, 1.45, 4, 0.35, ["talaba"], size=15, bold=True, color=NAVY, space=0)
    dtable(s, LX, 1.82, ("familiya", "ism", "guruh_id"), t_rows(sample, (1, 2, 5)), [1.3, 1.05, 0.95], size=15,
           row_h=rh, hl_cols={2})
    gx = 5.3
    text(s, gx, 1.45, 4, 0.35, ["guruh"], size=15, bold=True, color=NAVY, space=0)
    dtable(s, gx, 1.82, ("guruh_id", "nomi", "kurs"), [(g[0], g[1], g[2]) for g in GURUH], [0.95, 0.95, 0.7],
           size=15, row_h=rh, hl_cols={0})
    for i, tid in enumerate(sample):
        gid = TALABA[tid - 1][5]
        y1 = 1.82 + rh * (i + 1) + rh / 2
        y2 = 1.82 + rh * gid + rh / 2
        line(s, LX + 3.3 + 0.02, y1, gx - 0.02, y2, color=BLUE, width=1.25, end_arrow=True)
    text(s, gx, 3.65, 3.2, 0.9, ["`talaba.guruh_id = guruh.guruh_id`", "— ON sharti"], size=14, color=GRAY, space=0)
    lbl(s, LX, 4.45, "Natija: har talaba qatoriga — o'z guruhining qatori", w=7.5)
    joined = [(t[1], t[2], t[5], t[5], GURUH[t[5] - 1][1], GURUH[t[5] - 1][2]) for t in TALABA[:3]]
    dtable(s, LX, 4.85, ("familiya", "ism", "guruh_id", "guruh_id", "nomi", "kurs"), joined,
           [1.3, 1.05, 0.95, 0.95, 0.95, 0.7], size=14, row_h=0.36, col_fills={2: HL, 3: HL})
    caption(s, LX, 6.33, 7.3, "… va hokazo, 13 ta talabaning har biri.", size=13)
    box(s, 8.45, 1.5, 4.3, 5.0, ["**JOIN ... ON ...**", "",
                                 "1. Chap jadvaldan qator oladi (Karimov, guruh_id = 1).",
                                 "2. O'ng jadvaldan ON sharti bajariladigan qatorni topadi (guruh_id = 1 → KI-25).",
                                 "3. Ikkalasini yonma-yon qo'yib, natijaga yozadi.", "",
                                 "ON'da odatda: **FK = PK** (2-amaliyda qo'ygan kalitlarimiz)."],
        fill=PALE, border=None, size=16, align="left", anchor="top", margin=0.22, space=4)

    # ---------------- INNER JOIN ----------------
    # 5–6 — guruh nomi bilan ro'yxat
    title = "Talabalar ro'yxati kerak — guruh nomi bilan"
    for st in "AB":
        s = d.slide(title, notes="Natija 13 qator: har talabaga bittadan. Guruh jadvalida 3 qator bo'lsa ham "
                                 "natija talabalar soniga teng.")
        lbl(s, LX, LBL_Y, "1. Ma'lumot")
        mini(s, LX, MINI_Y, "talaba", ("talaba_id", "familiya", "ism", "guruh_id"),
             [(t[0], t[1], t[2], t[5]) for t in TALABA], [0.95, 1.25, 1.0, 0.9], size=12, row_h=0.29,
             hl_cols={3})
        bot = mini(s, 5.05, MINI_Y, "guruh", ("guruh_id", "nomi"), [(g[0], g[1]) for g in GURUH], [0.9, 0.85],
                   size=12, row_h=0.29, hl_cols={0}, col_fills={1: "DDEBF7"})
        line(s, 4.73, MINI_Y + 0.33 + 0.43, 5.03, MINI_Y + 0.33 + 0.43, color=BLUE, width=1.5, end_arrow=True)
        text(s, 5.05, bot + 0.1, 2.5, 1.6, ["Sariq ustunlar bo'yicha ulaymiz.", "Ko'k — natijaga olinadigan nom."],
             size=12, color=GRAY, space=3)
        y = need(s, "j_guruh", widths=[1.25, 1.0, 0.9], size=13, row_h=0.3, limit=6)
        if st == "A":
            ask(s, y + 0.12, "Ikki jadval: `FROM talaba JOIN guruh ON …`")
        else:
            use(d, "j_guruh")
            how(s, y + 0.1, "j_guruh", navy=(2,), size=12,
                notes=["`ON` — qaysi ustunlar bo'yicha juftlanadi: FK = PK."], notes_size=13)

    # 7 — alias va ambiguous
    s = d.slide("Qisqa nomlar va \"ambiguous\" xatosi",
                notes="pgAdmin'da j_ambig_err ni bajaring (3-blok). Keyin alias'li variantni. "
                      "j_alias_err — talabalar ko'p qiladigan xato: alias berib, keyin to'liq nom yozish.")
    use(d, "j_alias", "j_ambig_err", "j_alias_err", "j_noon_err")
    lbl(s, LX, LBL_Y, "XATO: guruh_id ikkala jadvalda bor", w=5.9, color=RED)
    code(s, LX, 1.76, 5.9, code_h(3, 14), sql_lines("j_ambig_err", red=(0,)), size=14)
    err_box(s, LX, 2.75, 5.9, "j_ambig_err", size=13)
    text(s, LX, 3.4, 5.9, 0.9, ["Baza so'raydi: qaysi `guruh_id` — talabaniki yoki guruhniki? Taxmin qilmaydi."],
         size=15)
    lbl(s, LX, 4.35, "To'g'risi: jadval nomi bilan", w=5.9, color=NAVY)
    code(s, LX, 4.75, 5.9, code_h(1, 14), ["SELECT familiya, talaba.guruh_id, nomi"], size=14)
    caption(s, LX, 5.25, 5.9, "Ustun bitta jadvalda bo'lsa (familiya, nomi) — nomsiz ham bo'ladi.", size=13)
    lbl(s, 6.85, LBL_Y, "Qisqa nom (alias): talaba → t, guruh → g", w=5.9, color=NAVY)
    code(s, 6.85, 1.76, 5.9, code_h(4, 14), sql_lines("j_alias", navy=(1, 2)), size=14)
    text(s, 6.85, 3.05, 5.9, 0.75, ["`FROM talaba t` — bu so'rovda talaba endi **t**. `g.nomi AS guruh` — "
                                    "natijadagi ustun nomi."], size=14)
    lbl(s, 6.85, 3.9, "Yana ikki xato", w=5.9, color=RED)
    table(s, 6.85, 4.3, 5.9, [["Yozildi", "Xato"],
                              ["`FROM talaba t` + `talaba.familiya`", "invalid reference to FROM-clause entry for "
                                                                       "table \"talaba\""],
                              ["`FROM talaba JOIN guruh;` (ON yo'q)", "syntax error at or near \";\""]],
          [2.85, 3.05], size=12, row_h=0.62, aligns="ll")
    caption(s, 6.85, 6.2, 5.9, "Alias berdingizmi — so'rov oxirigacha shu nomni ishlating.", size=13, color=DARK)

    # 8–9 — qarzdorlar
    qarz_ids = [3, 8, 10, 12]
    title = "Qarzdorlar kerak — ism va fan nomi bilan"
    for st in "AB":
        s = d.slide(title, notes="Chatga yozdiring. Uchta jadval: baho (ball shu yerda), talaba (ism), fan (nomi).")
        lbl(s, LX, LBL_Y, "1. Ma'lumot")
        mini(s, LX, MINI_Y, "baho (ball < 60 — kecha)", ("talaba_id", "fan_id", "ball"),
             [(3, 1, 58), (8, 1, 45), (10, 2, 55), (12, 3, 52)], [0.95, 0.75, 0.6], hl_cols={0, 1})
        mini(s, LX, 3.75, "fan", ("fan_id", "nomi"), [(f[0], f[1]) for f in FAN], [0.75, 1.9],
             hl={0, 1, 2})
        mini(s, 3.9, MINI_Y, "talaba", ("talaba_id", "familiya", "ism"), T3, [0.95, 1.25, 1.0],
             hl={i - 1 for i in qarz_ids})
        y = need(s, "j_qarz", widths=[1.2, 0.95, 1.95, 0.55], size=13, row_h=0.32)
        if st == "A":
            ask(s, y + 0.15, "Uchta jadval: baho, talaba, fan. Nechta JOIN kerak?")
        else:
            use(d, "j_qarz")
            how(s, y + 0.12, "j_qarz", navy=(2, 3), size=13,
                notes=["Uch jadval — **ikkita** JOIN, har biri o'z ON'i bilan.",
                       ("`b`, `t`, `f` — qisqa nomlar.", {"color": GRAY})])

    # 10–11 — Ergasheva
    title = "Ergasheva Nodiraning baholari kerak (id'sini bilmaymiz)"
    for st in "AB":
        s = d.slide(title, notes="Kechagi so'z: talaba_id = 7 o'rniga Ergasheva Nodira. WHERE'da familiya — "
                                 "talaba jadvalidan, demak talaba ham JOIN qilinadi.")
        lbl(s, LX, LBL_Y, "1. Ma'lumot")
        mini(s, LX, MINI_Y, "talaba", ("talaba_id", "familiya", "ism"), T3, [0.95, 1.25, 1.0], hl={6})
        mini(s, 3.9, MINI_Y, "baho (talaba_id = 7)", ("talaba_id", "fan_id", "ball", "sana"),
             [b for b in BAHO if b[0] == 7], [0.95, 0.75, 0.6, 1.15], hl_cols={1})
        mini(s, 3.9, 3.6, "fan", ("fan_id", "nomi"), [(f[0], f[1]) for f in FAN], [0.75, 1.9], hl={0, 1, 2})
        y = need(s, "j_ergasheva", widths=[2.1, 0.6, 1.2], size=14, row_h=0.36)
        if st == "A":
            ask(s, y + 0.15, "Shart — familiya bo'yicha: `WHERE t.familiya = 'Ergasheva'`. Qaysi jadvallar kerak?")
        else:
            use(d, "j_ergasheva")
            how(s, y + 0.12, "j_ergasheva", navy=(4,), size=13,
                notes=["WHERE'da istalgan ulangan jadvalning ustuni ishlatiladi."])

    # 12–13 — fan o'rtacha
    title = "Qaysi fan eng qiyin? Endi fan nomi bilan"
    for st in "AB":
        s = d.slide(title, notes="Kechagi GROUP BY so'rovi + JOIN. Dasturlash asoslari yo'q — chatdan so'rang: "
                                 "nega? (bahosi yo'q). Keyingi bo'limga ko'prik.")
        lbl(s, LX, LBL_Y, "1. Ma'lumot")
        mini(s, LX, MINI_Y, "kechagi natija (GROUP BY fan_id)", ("fan_id", "baholar", "ortacha"),
             [(3, 8, "73.4"), (1, 10, "76.5"), (2, 6, "78.8")], [0.8, 0.95, 0.95], size=14, row_h=0.36,
             hl_cols={0})
        mini(s, LX, 3.8, "fan", ("fan_id", "nomi", "kredit"), FAN, [0.8, 2.3, 0.8], size=14, row_h=0.36,
             hl_cols={0}, col_fills={1: "DDEBF7"})
        y = need(s, "j_fan_avg", widths=[2.1, 0.95, 0.95], size=14, row_h=0.36)
        if st == "A":
            ask(s, y + 0.15, "Kechagi so'rovga JOIN qo'shamiz. Guruhlash — fan nomi bo'yicha.")
        else:
            use(d, "j_fan_avg")
            how(s, y + 0.12, "j_fan_avg", navy=(3, 4), size=13,
                notes=["**Dasturlash asoslari qani?** Uning bahosi yo'q — JOIN faqat jufti borlarni oladi."],
                notes_size=14)

    # 14–15 — guruh reytingi
    title = "Qaysi guruh yaxshiroq o'qiydi?"
    gnames = {g[0]: g[1] for g in GURUH}
    for st in "AB":
        s = d.slide(title, notes="Chatga yozdiring. Bahoda guruh yo'q: baho → talaba (guruh_id) → guruh (nomi). "
                                 "Uchta jadval, ikkita JOIN.")
        lbl(s, LX, LBL_Y, "1. Ma'lumot")
        mini(s, LX, MINI_Y, "talaba", ("talaba_id", "familiya", "guruh_id"), TG, [0.95, 1.25, 0.9],
             hl_cols={0, 2})
        mini(s, 3.9, MINI_Y, "guruh", ("guruh_id", "nomi"), [(g[0], g[1]) for g in GURUH], [0.9, 0.85],
             hl_cols={0}, col_fills={1: "DDEBF7"})
        text(s, 3.9, 3.5, 3.8, 2.6, ["**baho** — 24 qator: talaba_id, fan_id, ball.", "",
                                     "Bahoda guruh yo'q. Yo'l:", "baho.talaba_id → talaba,",
                                     "talaba.guruh_id → guruh."], size=13, space=2)
        y = need(s, "j_guruh_avg", widths=[0.9, 0.95, 0.95], size=14, row_h=0.36, notes=[
            "10 ta baho", "6 ta", "8 ta"])
        if st == "A":
            ask(s, y + 0.15, "baho → talaba → guruh. Keyin GROUP BY guruh nomi, AVG.")
        else:
            use(d, "j_guruh_avg")
            how(s, y + 0.12, "j_guruh_avg", navy=(3, 4), size=13)

    # 16 — fakultet
    s = d.slide("Zanjir uzunroq: talaba → guruh → fakultet",
                notes="Vaqt kam bo'lsa tez o'ting. Muhimi — nomi xatosi: uchta jadvalda nomi bor (guruh, fan, "
                      "fakultet).")
    use(d, "j_fak", "j_nomi_err")
    fl = sql_lines("j_fak", navy=(3,))
    code(s, LX, 1.45, 6.3, code_h(len(fl), 14), fl, size=14)
    cols, rows = cols_rows("j_fak")
    dtable(s, LX, 3.15, cols, rows, [2.3, 1.1], size=14, row_h=0.36)
    caption(s, LX, 4.3, 6.3, "Energetika yo'q — u yerda guruh ham, talaba ham yo'q.", size=14, color=DARK)
    lbl(s, 7.25, LBL_Y, "XATO: nomi — qaysi jadvalniki?", w=5.5, color=RED)
    code(s, 7.25, 1.76, 5.5, code_h(1, 13), [("SELECT nomi, COUNT(*) …  GROUP BY nomi;", RED)], size=13)
    err_box(s, 7.25, 2.25, 5.5, "j_nomi_err", size=13)
    text(s, 7.25, 2.95, 5.5, 1.6, ["`nomi` ustuni uch jadvalda bor: `guruh.nomi`, `fan.nomi`, `fakultet.nomi`. "
                                   "Shuning uchun: `f.nomi AS fakultet`."], size=14)
    box(s, LX, 5.1, 12.15, 1.3, ["Jadvallar zanjiri FK bo'ylab boradi: `talaba.guruh_id` → `guruh`, "
                                 "`guruh.fakultet_id` → `fakultet`. Har bo'g'inga bitta JOIN.",
                                 ("Nechta jadval bo'lsa — shuncha minus bitta JOIN.", {"color": GRAY})],
        fill=PALE, border=None, size=16, align="left", margin=0.25, space=4)

    # 17 — so'rovnoma 1
    code_poll(d, "So'rovnoma 1", "talaba — 13 qator, guruh — 3 qator. Bu so'rov nechta qator qaytaradi?",
              ["A) 3 ta", "B) 13 ta", "C) 16 ta", "D) 39 ta"],
              sql=["SELECT * FROM talaba t", "JOIN guruh g ON t.guruh_id = g.guruh_id;"],
              notes="Javob: B. Har talabaga bitta guruh. 39 = 13 × 3 — ON (WHERE) yozilmaganda chiqadi: keyingi slayd.")

    # 18 — eski yozuv va 39 qator
    s = d.slide("39 qator qayerdan? JOIN'siz eski yozuv",
                notes="pgAdmin'da cross so'rovini bajaring: 39 qator. 'Karimov uchta guruhda o'qiydimi?' "
                      "LMS'dagi 5-amaliy qo'llanmasida vergulli yozuv ishlatilgan.")
    use(d, "cross", "cross_ok")
    lbl(s, LX, LBL_Y, "WHERE'siz: 39 qator — xato natija", w=5.9, color=RED)
    code(s, LX, 1.76, 5.9, code_h(3, 14), sql_lines("cross", red=(1,)), size=14)
    cols, rows = cols_rows("cross")
    dtable(s, LX, 2.8, cols, rows[:6], [1.4, 1.0], size=13, row_h=0.31, fills={0: HL, 1: HL, 2: HL})
    caption(s, LX, 2.8 + 0.31 * 7 + 0.03, 5.9, f"… jami {len(rows)} qator. Karimov uchta guruhda o'qiydimi?",
            size=14, color=RED)
    lbl(s, 6.85, LBL_Y, "WHERE bilan: 13 qator — to'g'ri", w=5.9, color=NAVY)
    code(s, 6.85, 1.76, 5.9, code_h(4, 14), sql_lines("cross_ok", navy=(2,)), size=14)
    text(s, 6.85, 3.2, 5.9, 1.3, ["Vergul bilan yozish (`FROM talaba t, guruh g`) — eski usul, LMS "
                                  "qo'llanmasida shunday. Bog'lovchi shart — WHERE'da."], size=15)
    box(s, 6.85, 4.45, 5.9, 1.6, ["Shartsiz — har talaba har guruh bilan: 13 × 3 = 39. Buni **CROSS JOIN** "
                                   "(dekart ko'paytma) deyiladi.",
                                   "`JOIN … ON` da shartni unutib bo'lmaydi — ON'siz xato beradi."],
        fill=PALE, border=None, size=15, align="left", anchor="top", margin=0.22, space=6)

    # ---------------- LEFT JOIN ----------------
    title = "Har talaba nechta imtihon topshirgan? Hammasi — Usmonov ham"
    i_us = 12
    for st in "AB":
        s = d.slide(title, notes="A: avval so'rang — oddiy JOIN bilan Usmonov chiqadimi? B: pgAdmin'da l_inner va "
                                 "l_count ni ketma-ket bajaring: 12 va 13 qator.")
        lbl(s, LX, LBL_Y, "1. Ma'lumot")
        mini(s, LX, MINI_Y, "talaba", ("talaba_id", "familiya", "ism"), T3, [0.95, 1.25, 1.0], hl={i_us})
        cnt = [(i, sum(1 for b in BAHO if b[0] == i)) for i in ids13]
        mini(s, 3.95, MINI_Y, "baho — har talabada nechta", ("talaba_id", "baholar"), cnt, [0.95, 0.95],
             hl={i_us}, colors={(i_us, 1): RED})
        caption(s, LX, 6.27, 7.2, "Usmonovning bahosi yo'q: baho jadvalida talaba_id = 13 umuman uchramaydi.",
                color=DARK)
        y = need(s, "l_count", widths=[1.3, 1.0, 1.25], size=13, row_h=0.3, limit=6, hl={0})
        if st == "A":
            ask(s, y + 0.12, "Oddiy JOIN'da Usmonov chiqadimi? Chiqmasa — nima qilamiz?")
        else:
            use(d, "l_count", "l_inner")
            how(s, y + 0.1, "l_count", navy=(3,), size=12,
                notes=["`JOIN` → 12 qator (Usmonov yo'q). `LEFT JOIN` → 13: chap jadval (talaba) to'liq qoladi."],
                notes_size=13)

    # 21 — LEFT JOIN ichida nima bor
    s = d.slide("LEFT JOIN ichida nima bor: juft topilmasa — [null]",
                notes="l_raw: 25 qator. COUNT(*) va COUNT(b.fan_id) farqini shu yerda tushuntiring.")
    use(d, "l_raw", "l_star")
    cols, rows = cols_rows("l_raw")
    lbl(s, LX, LBL_Y, "talaba LEFT JOIN baho — 25 qator (24 juft + Usmonov)", w=7.3)
    halves(s, LX, TBL_Y, cols, rows, [1.25, 0.75, 0.6], gap=0.3, size=12, row_h=0.3, hl={len(rows) - 1})
    box(s, 7.9, 1.5, 4.85, 2.35, ["Chap jadvalning (`talaba`) **har bir** qatori natijaga tushadi.",
                                  "O'ngdan (`baho`) jufti topilmasa — uning ustunlari **[null]**."],
        fill=PALE, border=None, size=16, align="left", anchor="top", margin=0.22, space=8)
    lbl(s, 7.9, 4.05, "Usmonovni nima sanaydi?", w=4.85)
    table(s, 7.9, 4.45, 4.85, [["", "Usmonov"], ["`COUNT(*)`", "**1** — qator bor"],
                               ["`COUNT(b.fan_id)`", "**0** — NULL sanalmaydi"]], [2.2, 2.65], size=15, row_h=0.42,
          aligns="ll")
    caption(s, 7.9, 5.85, 4.85, "LEFT JOIN bilan sanaganda — o'ng jadval ustunini sanang.", size=14, color=DARK, h=0.6)

    # 22–23 — bahosi yo'qlar
    title = "Hali bitta ham bahosi yo'q talabalar kerak"
    for st in "AB":
        s = d.slide(title, notes="Chatga yozdiring. Kalit: LEFT JOIN natijasida [null] qatorlarni kechagi IS NULL "
                                 "bilan tanlaymiz.")
        lbl(s, LX, LBL_Y, "1. Ma'lumot — talaba LEFT JOIN baho (oxirgi qatorlar)")
        tail = rows[-7:]
        dtable(s, LX, TBL_Y, cols, tail, [1.4, 0.8, 0.65], size=14, row_h=0.36, hl={len(tail) - 1})
        caption(s, LX, TBL_Y + 0.36 * 8 + 0.05, 6.5, "… yuqorida yana 18 qator. Juftsiz qator — faqat Usmonov.",
                size=13)
        box(s, LX, 5.3, 6.9, 1.2, ["Kerakli qator — o'ng tomoni **[null]** bo'lgani. NULL qanday tekshiriladi? "
                                   "(Kechagi dars.)"], fill=PALE, border=None, size=15, align="left", margin=0.22)
        y = need(s, "l_none", widths=[1.4, 1.2], size=15, row_h=0.4)
        if st == "A":
            ask(s, y + 0.15, "`LEFT JOIN … WHERE …` — sharti qanday?")
        else:
            use(d, "l_none")
            how(s, y + 0.12, "l_none", navy=(2, 3), size=14,
                notes=["\"Jufti yo'qlar\" — har joyda kerak: buyurtma bermagan mijoz, kitob olmagan kitobxon, "
                       "darsga kelmagan talaba."], notes_size=13)

    # 24–25 — imtihoni bo'lmagan fan
    title = "Imtihoni hali bo'lmagan fan kerak"
    for st in "AB":
        s = d.slide(title, notes="Chatga — o'zlari yozishsin: xuddi oldingisi, faqat fan va baho. "
                                 "Natija: Dasturlash asoslari.")
        lbl(s, LX, LBL_Y, "1. Ma'lumot")
        mini(s, LX, MINI_Y, "fan", ("fan_id", "nomi", "kredit"), FAN, [0.8, 2.3, 0.8], size=14, row_h=0.38,
             hl={3})
        mini(s, LX, 4.15, "baho — har fanda nechta", ("fan_id", "baholar"), [(1, 10), (2, 6), (3, 8), (4, 0)],
             [0.8, 0.95], size=14, row_h=0.38, hl={3}, colors={(3, 1): RED})
        text(s, 3.85, 4.5, 3.7, 2.0, ["Dasturlash asoslari yangi: imtihoni hali bo'lmagan, `baho` da fan_id = 4 "
                                      "yo'q."], size=14, color=GRAY)
        y = need(s, "l_fan_none", widths=[2.4], size=15, row_h=0.4)
        if st == "A":
            ask(s, y + 0.15, "Xuddi oldingi misol — faqat `fan` va `baho`. O'zingiz yozing.")
        else:
            use(d, "l_fan_none", "l_fan_count")
            yy = how(s, y + 0.12, "l_fan_none", navy=(2, 3), size=14)
            cols2, rows2 = cols_rows("l_fan_count")
            caption(s, RX, yy + 0.1, RW, "Sanab ham ko'rsatish mumkin: `COUNT(b.ball)` → 0", size=13, color=DARK)
            dtable(s, RX, yy + 0.5, cols2, rows2, [2.2, 0.95], size=12, row_h=0.27, hl={3})

    # 26 — WHERE tuzog'i
    s = d.slide("Tuzoq: LEFT JOIN'dan keyin WHERE",
                notes="Vaqt kam bo'lsa — o'tkazib yuboring. Kerak: MB jurnali, hamma 13 talaba, topshirmaganlar "
                      "bo'sh katak bilan.")
    use(d, "l_where", "l_on")
    text(s, LX, 1.4, 12.1, 0.45, ["Kerak: **MB jurnali** — hamma 13 talaba, MB'dan bahosi bo'lmaganlar bo'sh katak "
                                  "bilan."], size=17, space=0)
    lbl(s, LX, 1.95, "Shart WHERE'da: 10 qator — xato", w=5.9, color=RED)
    code(s, LX, 2.35, 5.9, code_h(5, 13), sql_lines("l_where", red=(3,)), size=13)
    text(s, LX, 3.85, 5.9, 2.4, ["Abdullayev, Tolipov, Usmonov yo'qoldi. WHERE [null] qatorlarni ham tashlab "
                                 "yubordi: `NULL = 1` — \"ha\" emas.",
                                 "Natijada LEFT JOIN oddiy JOIN'ga aylandi."], size=15, space=8)
    lbl(s, 6.85, 1.95, "Shart ON'da: 13 qator — to'g'ri", w=5.9, color=NAVY)
    code(s, 6.85, 2.35, 5.9, code_h(5, 13), sql_lines("l_on", navy=(3,)), size=13)
    cols, rows = cols_rows("l_on")
    nulls = {i for i, r in enumerate(rows) if r[1] is None}
    halves(s, 6.85, 3.85, cols, rows, [1.35, 0.6], gap=0.3, size=12, row_h=0.28, hl=nulls)

    # 27 — JOIN turlari
    s = d.slide("JOIN turlari: darsga kim keldi?",
                notes="Jurnal (LMS ro'yxati) va BBB'ga kirganlar. Mehmon_77 — jurnalda yo'q odam. "
                      "So'rovlar namoyish.sql 4-blokida (v_inner … v_full) — ixtiyoriy.")
    use(d, "v_inner", "v_left", "v_right", "v_full")
    mini(s, LX, 1.4, "jurnal (j)", ("familiya",), [("Karimov",), ("Rahimova",), ("Toshmatov",)], [1.4],
         size=14, row_h=0.36)
    mini(s, 2.35, 1.4, "BBB'ga kirganlar (k)", ("familiya",), [("Rahimova",), ("Toshmatov",), ("Mehmon_77",)],
         [1.4], size=14, row_h=0.36)
    text(s, 4.35, 1.75, 3.3, 1.6, ["Karimov kelmadi.", "Mehmon_77 — jurnalda yo'q."], size=14, color=GRAY,
         space=4)
    kinds = [("v_inner", "JOIN (INNER)", "faqat ikkalasida borlar"),
             ("v_left", "LEFT JOIN", "jurnaldagilarning hammasi"),
             ("v_right", "RIGHT JOIN", "BBB'dagilarning hammasi"),
             ("v_full", "FULL JOIN", "hammasi")]
    for k, (key, nm, desc) in enumerate(kinds):
        x = LX + k * 3.08
        lbl(s, x, 3.4, nm, w=2.95, color=NAVY)
        caption(s, x, 3.75, 2.95, desc, size=13)
        cols, rows = cols_rows(key)
        dtable(s, x, 4.15, cols, rows, [1.35, 1.3], size=12, row_h=0.31)
    caption(s, LX, 6.25, 12.1, "Amalda ko'pi JOIN va LEFT JOIN. RIGHT JOIN = jadvallar o'rni almashgan LEFT JOIN. "
                               "MySQL'da FULL JOIN yo'q.", size=13, color=DARK)

    # 28 — so'rovnoma 2
    code_poll(d, "So'rovnoma 2", "Hali bitta ham bahosi yo'q talabalarni qaysi so'rov topadi?",
              ["A) `… FROM talaba t JOIN baho b ON … WHERE b.ball IS NULL`",
               "B) `… FROM talaba t LEFT JOIN baho b ON … WHERE b.talaba_id IS NULL`",
               "C) `… FROM talaba t LEFT JOIN baho b ON … WHERE b.talaba_id = NULL`",
               "D) `… FROM baho b LEFT JOIN talaba t ON … WHERE t.talaba_id IS NULL`"],
              notes="Javob: B. A — oddiy JOIN'da NULL qator bo'lmaydi; C — = NULL hech qachon ishlamaydi; "
                    "D — chap jadval baho: har bahoning egasi bor, 0 qator.")

    # ---------------- Ichki so'rovlar ----------------
    mb = [b for b in BAHO if b[1] == 1]
    title = "MB'dan o'rtachadan yuqori ball olganlar kerak"
    for st in "AB":
        s = d.slide(title, notes="A: avval so'rang — WHERE ball > AVG(ball) ishlaydimi? (Kecha: aggregate functions "
                                 "are not allowed in WHERE.) B: pgAdmin'da avval ichki so'rovning o'zini (76.5), "
                                 "keyin butunini bajaring.")
        lbl(s, LX, LBL_Y, "1. Ma'lumot — MB baholari (10 ta)")
        rows_mb = [(b[0], FAM[b[0]], b[2]) for b in mb]
        over = {i for i, r in enumerate(rows_mb) if r[2] > 76.5}
        dtable(s, LX, TBL_Y, ("talaba_id", "familiya", "ball"), rows_mb, [0.95, 1.3, 0.6], size=13, row_h=0.32,
               hl=over)
        box(s, 4.2, TBL_Y, 3.5, 1.5, ["O'rtacha (kechagi hisobot):", "**76.5**"], fill=PALE, border=None, size=18,
            align="left", margin=0.2, space=2)
        text(s, 4.2, 3.45, 3.5, 2.5, ["Ikki qadam:", "1) o'rtachani hisoblash;", "2) undan kattalarini tanlash.",
                                      "Bitta so'rovda-chi?"], size=15, space=3)
        y = need(s, "s_avg", widths=[1.3, 0.6], size=13, row_h=0.31)
        if st == "A":
            ask(s, y + 0.12, "`WHERE ball > AVG(ball)` — ishlaydimi? Kechagi xatoni eslang.")
        else:
            use(d, "s_avg", "s_avg_in", "s_avg_err")
            how(s, y + 0.1, "s_avg", navy=(4, 5), size=12,
                notes=["Qavs ichidagi so'rov **avval** bajariladi → 76.5, keyin tashqi so'rov: `ball > 76.5`."],
                notes_size=13)

    # 31–32 — IN
    title = "MB qarzdorlariga qo'ng'iroq: telefonlari kerak"
    for st in "AB":
        s = d.slide(title, notes="IN (3, 8) — kecha qo'lda yozgan bo'lardik. Ichki so'rov ro'yxatni o'zi tuzadi. "
                                 "Hamidovning telefoni yo'q — dekanat xat yozadi.")
        lbl(s, LX, LBL_Y, "1. Ma'lumot")
        mini(s, LX, MINI_Y, "talaba", ("talaba_id", "familiya", "telefon"), [(t[0], t[1], t[4]) for t in TALABA],
             [0.95, 1.25, 1.55], size=12, row_h=0.29, hl={2, 7})
        mini(s, 4.6, MINI_Y, "baho: MB, ball < 60", ("talaba_id", "fan_id", "ball"), [(3, 1, 58), (8, 1, 45)],
             [0.95, 0.75, 0.6], hl_cols={0})
        text(s, 4.6, 3.25, 3.0, 2.5, ["Qarzdorlar ro'yxati — baho jadvalidan.", "Telefon — talaba jadvalidan."],
             size=14, color=GRAY, space=6)
        y = need(s, "s_in", widths=[1.2, 0.95, 1.55], size=14, row_h=0.36)
        if st == "A":
            ask(s, y + 0.15, "Kecha: `WHERE talaba_id IN (3, 8)`. Ro'yxatni qo'lda yozmasdan-chi?")
        else:
            use(d, "s_in", "s_in_in")
            how(s, y + 0.12, "s_in", navy=(2, 3, 4), size=13,
                notes=["`IN (…)` ichida endi qo'lda yozilgan ro'yxat emas — so'rov. U 3 va 8 ni qaytaradi.",
                       ("NOT IN — teskarisi: KT'ga kirmaganlar (namoyish.sql).", {"color": GRAY})])

    # 33 — uch yechim
    s = d.slide("Bitta savol — uch yechim: kim hali imtihon topshirmagan?",
                notes="Uchalasi Usmonovni beradi. Qaysi biri qulay — o'zingiz tanlaysiz. EXISTS — "
                      "'shunday qator bormi?' deb so'raydi.")
    use(d, "l_none", "s_none_in", "s_none_ex", "s_exists", "s_notin")
    sols = [("LEFT JOIN + IS NULL", "l_none", 4.6), ("NOT IN", "s_none_in", 3.45), ("NOT EXISTS", "s_none_ex", 3.8)]
    x = LX
    for nm, key, w_ in sols:
        lbl(s, x, LBL_Y, nm, w=w_, color=NAVY)
        lines_ = sql_lines(key)
        code(s, x, 1.76, w_, code_h(5, 12), lines_, size=12)
        x += w_ + 0.15
    box(s, LX, 3.0 + 0.2, 12.15, 0.6, ["Uchalasining natijasi bir xil: **Usmonov Jahongir**."], fill=PALE,
        border=None, size=17, align="left", margin=0.25)
    lbl(s, LX, 4.05, "EXISTS — \"shunday qator bormi?\": kamida bitta 5 bahosi (90+) borlar", w=12)
    code(s, LX, 4.45, 6.6, code_h(7, 12), sql_lines("s_exists", navy=(2, 3, 4, 5)), size=12)
    cols, rows = cols_rows("s_exists")
    dtable(s, 7.45, 4.45, cols, rows, [1.35, 1.1], size=13, row_h=0.32)
    caption(s, 10.05, 4.5, 2.7, "Kechagi 4 kishi (1, 2, 7, 11) — endi ismlari bilan.", size=13, h=1.2)

    # ---------------- VIEW ----------------
    s = d.slide("VIEW: har safar 3 ta JOIN yozmaylik",
                notes="pgAdmin'da v_create, keyin v_select. Chapdagi daraxtda: Schemas → public → Views "
                      "(o'ng tugma → Refresh) — jurnal paydo bo'ladi.")
    use(d, "v_create", "v_select", "v_group")
    lbl(s, LX, LBL_Y, "1. Bir marta yaratamiz", w=6.3)
    code(s, LX, 1.76, 6.3, code_h(8, 13), sql_lines("v_create", navy=(0,)), size=13)
    text(s, LX, 3.95, 6.3, 0.8, ["pgAdmin: Schemas → public → **Views** → jurnal. Ichida ma'lumot yo'q — faqat "
                                 "so'rov matni."], size=14, color=GRAY)
    lbl(s, LX, 4.75, "Guruhlar reytingi endi uch qator:", w=6.3)
    code(s, LX, 5.15, 6.3, code_h(4, 13), sql_lines("v_group"), size=13)
    lbl(s, 7.25, LBL_Y, "2. Xuddi jadvaldek ishlatamiz", w=5.5)
    code(s, 7.25, 1.76, 5.5, code_h(4, 13), sql_lines("v_select"), size=13)
    cols, rows = cols_rows("v_select")
    dtable(s, 7.25, 2.85, cols, rows, [1.3, 2.05, 0.6], size=13, row_h=0.31)
    caption(s, 7.25, 2.85 + 0.31 * 7 + 0.08, 5.5, "Telegram'dagi papka kabi: chatlar o'sha-o'sha, papka — tayyor "
                                                  "filtr.", size=13, h=0.7)

    s = d.slide("VIEW — nusxa emas: Hamidov qayta topshirdi",
                notes="pgAdmin: v_before → v_update → v_after. VIEW'ni qayta yaratmadik, natija o'zgardi. "
                      "Muhim: bundan keyin Hamidovning MB bahosi 71.")
    use(d, "v_before", "v_update", "v_after")
    lbl(s, LX, LBL_Y, "Oldin", w=3.6)
    code(s, LX, 1.76, 3.6, code_h(3, 12), sql_lines("v_before"), size=12)
    cols, rows = cols_rows("v_before")
    dtable(s, LX, 2.72, cols, rows, [2.1, 0.6], size=13, row_h=0.32, hl={0})
    lbl(s, 4.55, LBL_Y, "Qayta topshirish", w=4.0)
    code(s, 4.55, 1.76, 4.0, code_h(2, 12), sql_lines("v_update", navy=(0,)), size=12)
    caption(s, 4.55, 2.45, 4.0, "Messages: UPDATE 1 · 8 — Hamidov", size=13)
    lbl(s, 8.85, LBL_Y, "Keyin — xuddi o'sha so'rov", w=3.9)
    code(s, 8.85, 1.76, 3.9, code_h(3, 12), sql_lines("v_after"), size=12)
    cols, rows = cols_rows("v_after")
    dtable(s, 8.85, 2.72, cols, rows, [2.1, 0.6], size=13, row_h=0.32, hl={0})
    line(s, 3.6, 3.2, 4.45, 3.2, color=BLUE, width=1.5, end_arrow=True)
    line(s, 8.0, 3.2, 8.75, 3.2, color=BLUE, width=1.5, end_arrow=True)
    box(s, LX, 3.85, 12.15, 1.4, ["VIEW ma'lumotni saqlamaydi — **so'rovni** saqlaydi. Har murojaatda asl "
                                  "jadvallardan qaytadan oladi, shuning uchun doim yangi.",
                                  "Jadval — tokchadagi kitob; VIEW — kitobdan kerakli betlarni ko'rsatadigan "
                                  "xatcho'p."], fill=PALE, border=None, size=17, align="left", margin=0.25, space=6)
    table(s, LX, 5.45, 12.15, [["Nima uchun VIEW", "Misol"],
                               ["Uzun so'rovni qayta yozmaslik", "jurnal: 3 ta JOIN → `SELECT * FROM jurnal`"],
                               ["Kerakli ustunlarnigina ko'rsatish", "telefonsiz ro'yxat — kuratorga"]],
          [4.5, 7.65], size=14, row_h=0.36, aligns="ll")

    # ---------------- INDEKS ----------------
    s = d.slide("Katta jadval: 1 000 000 abituriyent",
                notes="7-blok. INSERT 3–10 soniya oladi — kutib turing. generate_series(1, 1000000) — 1 dan "
                      "1 000 000 gacha sonlar, har biridan bitta qator. ANALYZE — baza jadval haqida statistika "
                      "yig'adi.")
    use(d, "big", "big_count", "big_find")
    code(s, LX, 1.45, 7.0, code_h(17, 11), [(ln, NAVY) if "generate_series" in ln else ln
                                            for ln in Q["big"]["sql"].split("\n")], size=11)
    cols, rows = cols_rows("big_find")
    lbl(s, 7.9, LBL_Y, "Qidiruv: pasport bo'yicha", w=4.85)
    code(s, 7.9, 1.76, 4.85, code_h(2, 13), ["SELECT * FROM abituriyent", "WHERE pasport = 'AD0777777';"], size=13)
    dtable(s, 7.9, 2.55, cols, rows, [0.85, 1.25, 1.0, 1.05, 0.6], size=12, row_h=0.32)
    box(s, 7.9, 3.5, 4.85, 2.0, ["DTM saytida natijangizni pasport raqami bilan qidirasiz: baza million qatordan "
                                 "bittasini topib beradi.",
                                 "", "Qanday topadi — boshidan oxirigacha o'qibmi?"],
        fill=PALE, border=None, size=16, align="left", anchor="top", margin=0.22, space=4)
    caption(s, LX, 4.85, 7.0, "Ma'lumot o'ylab topilgan. `SELECT COUNT(*) FROM abituriyent;` → 1000000", size=13)
    text(s, LX, 5.35, 7.0, 1.5, ["`generate_series(1, 1000000)` — 1 dan 1 000 000 gacha sonlar, har biridan bitta "
                                 "qator.",
                                 "`'AD' || LPAD(n::text, 7, '0')` — 777777 → AD0777777.",
                                 "`(ARRAY[…])[n % 6 + 1]` — familiyani ro'yxatdan navbat bilan oladi."],
         size=13, space=3)

    poll(d, "So'rovnoma 3", "Indeks yo'q. Bitta pasportni topish uchun baza nechta qatorni tekshiradi?",
         ["A) 1 ta", "B) 20 ta", "C) 1 000 ta", "D) 1 000 000 ta — hammasini"], HINT,
         notes="Javob: D. Indekssiz baza tartibni bilmaydi — har qatorni ko'radi. Keyingi slaydda EXPLAIN shuni "
               "ko'rsatadi: Rows Removed by Filter: 999999.")

    s = d.slide("Indekssiz: EXPLAIN ANALYZE — baza qanday qidirdi?",
                notes="big_set (SET …) bir marta — shu Query Tool oynasi uchun. Busiz Gather / Parallel Seq Scan "
                      "chiqadi: ma'nosi o'sha, faqat 3 jarayon bo'lib o'qiydi. Vaqt kompyuterga qarab har xil.")
    use(d, "big_set", "e_before")
    code(s, LX, 1.45, 12.15, code_h(3, 15), ["SET max_parallel_workers_per_gather = 0;   -- soddalik uchun, bir marta",
                                             ("EXPLAIN ANALYZE", NAVY),
                                             "SELECT * FROM abituriyent WHERE pasport = 'AD0777777';"], size=15)
    pb = plan_box(s, LX, 2.65, 7.4, "e_before", size=13,
                  keep=["Seq Scan", "Filter", "Rows Removed", "Buffers", "Execution Time"],
                  mark=("Seq Scan", "Rows Removed", "Buffers", "Execution Time"))
    caption(s, LX, pb + 0.05, 7.4, "Qisqartirilgan: pgAdmin'da yana Planning Time qatori bor.", size=12)
    nb = f"{plan_num('e_before', 'Buffers'):,}".replace(",", " ")
    table(s, 8.3, 2.65, 4.45, [["Qator", "Ma'nosi"],
                               ["`Seq Scan`", "jadvalni boshidan oxirigacha o'qidi"],
                               ["`Rows Removed by Filter: 999999`", "999 999 qatorni ko'rib, tashlab yubordi"],
                               ["`Buffers: shared …`", f"{nb} ta sahifa (8 KB dan) o'qildi — butun jadval"],
                               ["`Execution Time`", "ketgan vaqt"]], [2.3, 2.15], size=13, row_h=0.52, aligns="ll")
    box(s, LX, 5.45, 12.15, 1.05, ["Kitobdan bitta so'zni mundarijasiz qidirish: birinchi betdan boshlab hammasini "
                                   "varaqlaysiz. Vaqt kompyuterga qarab har xil — muhimi keyingi slayddagi bilan "
                                   "farqi."], fill=PALE, border=None, size=16, align="left", margin=0.25)

    s = d.slide("CREATE INDEX — va xuddi o'sha so'rov",
                notes="ix (1–3 soniya), keyin e_after. Execution Time'larni chatga yozdiring: sizda nechchi chiqdi?")
    use(d, "ix", "e_after")
    code(s, LX, 1.45, 12.15, code_h(1, 16), [("CREATE INDEX idx_pasport ON abituriyent (pasport);", NAVY)], size=16)
    pb = plan_box(s, LX, 2.15, 7.4, "e_after", size=13,
                  keep=["Index Scan", "Index Cond", "Index Searches", "Buffers", "Execution Time"],
                  mark=("Index Scan", "Buffers", "Execution Time"))
    caption(s, LX, pb + 0.05, 7.4, "Qisqartirilgan: Planning qatorlari tashlab ketildi.", size=12)
    eb, ea = plan_num("e_before", "Execution Time"), plan_num("e_after", "Execution Time")
    bb = f"{plan_num('e_before', 'Buffers'):,}".replace(",", " ")
    ba = plan_num("e_after", "Buffers")
    table(s, 8.3, 2.15, 4.45, [["", "Indekssiz", "Indeks bilan"],
                               ["Usul", "Seq Scan", "Index Scan"],
                               ["Ko'rilgan qator", "1 000 000", "1"],
                               ["O'qilgan sahifa", bb, str(ba)],
                               ["Vaqt", eb, ea]], [1.45, 1.5, 1.5], size=14, row_h=0.42, aligns="lcc",
          bold_first_col=True)
    caption(s, 8.3, 2.15 + 0.42 * 5 + 0.05, 4.45, "Yuzlab marta tez. Vaqt sizda boshqacha chiqadi, sahifalar soni "
                                                  "— deyarli shunday.", size=13, color=DARK, h=0.6)
    box(s, LX, 4.95, 12.15, 1.3, ["**Indeks** — ustun qiymatlarining tartiblangan ro'yxati, har biri yonida qator "
                                   "manzili. Kitob oxiridagi alfavitli ko'rsatkichdek: so'zni topasiz — betini "
                                   "ko'rasiz.",
                                   f"B-tree: million qiymat ichidan bir necha qadamda topadi — o'sha {ba} ta sahifa: "
                                   "indeks pog'onalari va jadvaldagi qatorning o'zi."],
        fill=PALE, border=None, size=16, align="left", anchor="top", margin=0.25, space=8)

    s = d.slide("Indeks bepul emas",
                notes="big_size va pk_idx ni bajaring. Darsdan keyin: DROP TABLE abituriyent; — 100 MB joy bo'shaydi.")
    use(d, "big_size", "pk_idx")
    cols, rows = cols_rows("big_size")
    lbl(s, LX, LBL_Y, "Joy egallaydi", w=5.9)
    dtable(s, LX, TBL_Y, cols, rows, [1.4, 1.4], size=16, row_h=0.45)
    text(s, LX, 2.8, 5.9, 1.6, ["- Jadvalning yarmicha joy.",
                                "- Har INSERT/UPDATE'da indeks ham yangilanadi — yozish sekinlashadi.",
                                "- Shuning uchun hamma ustunga emas, **tez-tez qidiriladigan** ustunga qo'yiladi."],
         size=15, space=6)
    lbl(s, 6.85, LBL_Y, "Bizda indeks avvaldan bor edi", w=5.9)
    code(s, 6.85, 1.76, 5.9, code_h(2, 13), sql_lines("pk_idx"), size=13)
    cols, rows = cols_rows("pk_idx")
    dtable(s, 6.85, 2.5, cols, rows, [2.4], size=14, row_h=0.36)
    text(s, 6.85, 3.65, 5.9, 1.2, ["PRIMARY KEY va UNIQUE o'zi indeks yaratadi. JOIN'dagi `talaba_id` bo'yicha "
                                   "qidiruv shuning uchun tez."], size=15)
    table(s, LX, 4.85, 12.15, [["Indeks kerak", "Indeks kerak emas"],
                               ["WHERE va JOIN'da ko'p ishlatiladigan ustun (pasport, telefon, login)",
                                "kichik jadval (bizning 13 talaba)"],
                               ["qator ko'p, qidiruv natijasi kam (1 mln dan 1 ta)",
                                "qiymati 2–3 xil ustun (jins, holat: ha/yo'q)"]],
          [6.1, 6.05], size=14, row_h=0.5, aligns="ll")

    # ---------------- Yakun ----------------
    s = d.slide("Tipik xatolar")
    table(s, LX, 1.4, 12.15, [["Xato", "Nima bo'ladi", "To'g'risi"],
                              ["`SELECT guruh_id …` (ikki jadvalda bor)", "column reference \"guruh_id\" is ambiguous",
                               "`t.guruh_id`"],
                              ["`FROM talaba t …` keyin `talaba.familiya`", "invalid reference to FROM-clause entry",
                               "`t.familiya`"],
                              ["`FROM talaba JOIN guruh;`", "syntax error at or near \";\"", "`… ON t.guruh_id = "
                                                                                              "g.guruh_id`"],
                              ["`FROM talaba t, guruh g` (WHERE'siz)", "39 qator — har biri har biri bilan",
                               "`WHERE t.guruh_id = g.guruh_id`"],
                              ["Bahosi yo'qlar `JOIN` bilan", "ular natijada yo'q", "`LEFT JOIN`"],
                              ["LEFT JOIN + `COUNT(*)`", "bahosizga 1 chiqadi", "`COUNT(b.fan_id)`"],
                              ["LEFT JOIN + `WHERE b.fan_id = 1`", "[null] qatorlar yo'qoladi", "shartni ON'ga"],
                              ["`WHERE ball > AVG(ball)`", "aggregate functions are not allowed in WHERE",
                               "`> (SELECT AVG(ball) FROM …)`"],
                              ["Hamma ustunga indeks", "yozish sekin, joy ko'p", "faqat qidiriladigan ustunga"]],
          [4.4, 4.3, 3.45], size=13, row_h=0.5, aligns="lll")

    poll(d, "So'rovnoma 4 · test uslubida", "VIEW haqida qaysi gap to'g'ri?",
         ["A) VIEW jadvaldagi ma'lumotlarning nusxasini saqlaydi",
          "B) VIEW so'rovni saqlaydi, ma'lumotni har safar asl jadvallardan oladi",
          "C) VIEW faqat bitta jadvaldan yaratiladi",
          "D) Asl jadval o'zgarsa, VIEW'ni qayta yaratish kerak"], HINT,
         notes="Javob: B. Hamidov misoli: UPDATE'dan keyin VIEW o'zi yangilandi.")

    s = d.slide("Xulosa va uyga vazifa")
    text(s, LX, 1.45, 5.9, 4.1, [
        "# **JOIN … ON** — jadvallarni kalit bo'yicha ulaydi: FK = PK. Uch jadval — ikkita JOIN.",
        "# **LEFT JOIN** — chap jadval to'liq qoladi; jufti yo'qlar — `IS NULL` bilan.",
        "# **Ichki so'rov** — qavs ichida, avval bajariladi: `> (SELECT AVG …)`, `IN (SELECT …)`.",
        "# **VIEW** — saqlangan so'rov. **Indeks** — tez qidiruv: Seq Scan → Index Scan."], size=16, space=10)
    box(s, 6.8, 1.45, 5.95, 4.1, ["**Uyga** (`familiya_db` — o'z mavzuingiz)", "",
                                  "1. 5 ta JOIN (biri LEFT JOIN, biri 3 jadvalli).",
                                  "2. 2 ta ichki so'rov, 1 ta VIEW.",
                                  "3. 100 000+ qatorli jadval: EXPLAIN ANALYZE indekssiz va indeks bilan.", "",
                                  "`familiya_4amaliy.sql` + skrinshotlar. Batafsil — LMS'da.", "",
                                  "Xohlasangiz: LeetCode SQL 50 — 1378, 1068, 1581, 577, 1280 "
                                  "(\"Accepted\" skrinshoti)."],
        fill=PALE, border=None, size=15, align="left", anchor="top", margin=0.25, space=0)
    box(s, LX, 5.75, 12.15, 0.8, ["**Keyingi dars — 19.12, 14:10: 2-ma'ruza** (SQL tili, so'rov rejasi, indekslar). "
                                  "Bugungi EXPLAIN o'sha yerda davom etadi."],
        fill=WHITE, border=BLUE, size=17, align="left", margin=0.25)
    return d


# ======================================================================
# namoyish.sql va pgadmin.md
# ======================================================================
def result_lines(key, full=False):
    r = R.get(key, {})
    qq = Q[key]
    if r.get("error"):
        return [f"ERROR: {r['error']}"], "error"
    if qq["mode"] == "exec":
        return [], "exec"
    cols, rows = r.get("cols") or [], r.get("rows") or []
    if not cols:
        return [], "cmd"
    return (cols, rows), "rows"


def sql_comment(key):
    lines, kind = result_lines(key)
    if kind == "error":
        return [f"-- {lines[0]}"]
    if kind in ("exec", "cmd"):
        return []
    cols, rows = lines
    if not rows:
        return ["-- 0 qator"]
    if cols == ["QUERY PLAN"]:
        return ["--   " + r[0] for r in rows]
    cells = [[fmt(v) for v in r] for r in rows]
    w = [max(len(c[i]) for c in cells) for i in range(len(cells[0]))]
    out = [f"-- {len(rows)} qator:"] if len(rows) > 1 else []
    shown = cells if len(cells) <= 6 else cells[:4]
    out += ["--   " + " | ".join(c[i].ljust(w[i]) for i in range(len(c))).rstrip() for c in shown]
    if len(cells) > 6:
        out.append("--   …")
    return out


EXEC_NOTE = {"setup1": "-- Messages: INSERT 0 24 (oxirgi buyruq). Ikkinchi marta bajarilsa — relation \"fakultet\" "
                       "already exists.",
             "setup2": "-- Messages: INSERT 0 1. Ikkinchi marta: duplicate key value violates unique constraint "
                       "\"fan_nomi_key\" — demak, avval bajarilgan, hech narsa qilmang.",
             "big": "-- Messages: Query returned successfully in 4 secs … (kompyuterga qarab 3–10 soniya)."}
CMD_NOTE = {"big_set": "-- Messages: SET", "ix": "-- Messages: CREATE INDEX (1–3 soniya)",
            "v_create": "-- Messages: CREATE VIEW", "v_update": "-- Messages: UPDATE 1"}


def slides_of(key):
    sl = sorted(set(USED.get(key, [])))
    return f" (sl. {', '.join(map(str, sl))})" if sl else ""


def write_sql(path):
    L = ["-- MB 4-amaliy · namoyish skripti (PostgreSQL 19, pgAdmin 4 → Query Tool)",
         "-- Baza — kechagi familiya_univer2 (3-amaliy 2-versiya): fakultet, guruh, talaba, fan, baho.",
         "-- Bugun 2-blok bilan 2 ta yangilik qo'shiladi: Dasturlash asoslari (bahosi yo'q) va Usmonov (bahosi yo'q).",
         "--",
         "-- Qanday ishlatiladi:",
         "--   * har so'rovni ALOHIDA bajaring: so'rovni sichqoncha bilan belgilang → F5;",
         "--   * \"XATO\" deb yozilganlari ataylab xato beradi — bu darsning bir qismi;",
         "--   * 6-blokdagi UPDATE'dan keyin Hamidovning MB bahosi 71 bo'ladi (oldin 45).",
         "-- Natija har so'rov ostida izohda, (sl. N) — slayd raqami (4-amaliy/slaydlar.pdf).",
         "-- Fayl make_slides_4amaliy.py dan yasalgan; hamma natija PGlite (PostgreSQL 19.0) chiqargan.",
         ""]
    for title in BLOCK_ORDER:
        keys = [k for k, v in Q.items() if v["block"] == title]
        sl = sorted({n for k in keys for n in USED.get(k, [])})
        rng = f" (sl. {sl[0]}–{sl[-1]})" if len(sl) > 1 else (f" (sl. {sl[0]})" if sl else "")
        L += ["-- =====================================================================", f"-- {title}{rng}",
              "-- ====================================================================="]
        if title.startswith("1-blok"):
            L += ["-- pgAdmin: Databases → o'ng tugma → Create → Database → karimov_univer2 → Save →",
                  "-- shu bazani tanlab → Tools → Query Tool. Keyin shu blokni, so'ng 2-blokni bajaring.", ""]
        for k in keys:
            qq = Q[k]
            L.append(f"-- {qq['comment']}{slides_of(k)}")
            L.append(qq["sql"])
            L += sql_comment(k)
            if k in EXEC_NOTE:
                L.append(EXEC_NOTE[k])
            if k in CMD_NOTE:
                L.append(CMD_NOTE[k])
            L.append("")
        L.append("")
    L += ["-- =====================================================================",
          "-- Darsdan keyin: katta jadvalni o'chirish (67 + 30 MB joy bo'shaydi)",
          "-- DROP TABLE abituriyent;",
          "-- Hamidovning MB bahosini asliga qaytarish (keyingi darslar uchun):",
          "-- UPDATE baho SET ball = 45 WHERE talaba_id = 8 AND fan_id = 1;",
          "-- B reja (Universitet bazasi chalkashib ketsa): DROP VIEW IF EXISTS jurnal;",
          "-- DROP TABLE IF EXISTS baho, talaba, fan, guruh, fakultet;  → keyin 1-blok va 2-blok qaytadan",
          "-- ====================================================================="]
    path.write_text("\n".join(L) + "\n", encoding="utf-8")
    return path


def md_table(cols, rows, limit=None):
    shown = rows if not limit or len(rows) <= limit else rows[:limit]
    out = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    out += ["| " + " | ".join(fmt(v) for v in r) + " |" for r in shown]
    if limit and len(rows) > limit:
        out.append("| … |" + " |" * (len(cols) - 1))
    return out


def write_md(path):
    L = ["# MB 4-amaliy — pgAdmin'da ketma-ket bajarish", "",
         "Slaydlar tartibida. Har so'rovni pgAdmin Query Tool'ga qo'ying (yoki belgilang) → **F5**. Ostida — "
         "chiqishi kerak bo'lgan natija (PostgreSQL 19 da tekshirilgan). \"XATO\" deganlari ataylab xato beradi.", "",
         "**Tayyorlov:** pgAdmin → kechagi `karimov_univer2` → Tools → Query Tool. Kecha bajarilmagan bo'lsa — "
         "Databases → Create → Database → `karimov_univer2` → 1-blok, keyin 2-blok.", ""]
    for title in BLOCK_ORDER:
        keys = [k for k, v in Q.items() if v["block"] == title]
        sl = sorted({n for k in keys for n in USED.get(k, [])})
        rng = f" (sl. {sl[0]}–{sl[-1]})" if len(sl) > 1 else (f" (sl. {sl[0]})" if sl else "")
        L += ["---", "", f"## {title}{rng}", ""]
        for k in keys:
            qq = Q[k]
            sl_k = sorted(set(USED.get(k, [])))
            head = f"sl. {', '.join(map(str, sl_k))} · " if sl_k else ""
            L += [f"### {head}{qq['comment']}", "", "```sql", qq["sql"], "```", ""]
            lines, kind = result_lines(k)
            if kind == "error":
                L += [f"**Natija — xato (ataylab):** `{lines[0]}`", ""]
            elif kind == "exec":
                L += [f"**Natija:** {EXEC_NOTE.get(k, 'Messages: buyruq bajarildi.').lstrip('- ')}", ""]
            elif kind == "cmd":
                L += [f"**Natija:** {CMD_NOTE.get(k, 'Messages: bajarildi.').lstrip('- ')}", ""]
            else:
                cols, rows = lines
                if not rows:
                    L += ["**Natija:** 0 qator (xato yo'q).", ""]
                elif cols == ["QUERY PLAN"]:
                    L += ["**Natija — QUERY PLAN** (vaqtlar sizda boshqacha bo'ladi):", "", "```"] + \
                         [r[0] for r in rows] + ["```", ""]
                else:
                    L += [f"**Natija — {len(rows)} qator:**", ""] + md_table(cols, rows, limit=15) + [""]
    L += ["---", "", "## Darsdan keyin", "", "```sql", "DROP TABLE abituriyent;",
          "UPDATE baho SET ball = 45 WHERE talaba_id = 8 AND fan_id = 1;  -- Hamidov: 71 → 45, asliga", "```", "",
          "B reja (Universitet bazasi chalkashib ketsa):", "", "```sql", "DROP VIEW IF EXISTS jurnal;",
          "DROP TABLE IF EXISTS baho, talaba, fan, guruh, fakultet;", "```", "",
          "Keyin 1-blok va 2-blokni qaytadan bajaring."]
    path.write_text("\n".join(L) + "\n", encoding="utf-8")
    return path


def dump_steps(path):
    Path(path).write_text(json.dumps({"steps": [{"key": k, "sql": s_, "mode": m} for k, s_, m in STEPS]},
                                     ensure_ascii=False, indent=1), encoding="utf-8")
    return path


if __name__ == "__main__":
    if "--dump" in sys.argv:
        print("qadamlar", dump_steps(sys.argv[sys.argv.index("--dump") + 1]), len(STEPS))
        sys.exit(0)
    load_results()
    d = build()
    OUT.mkdir(parents=True, exist_ok=True)
    unused = [k for k in Q if k not in USED and Q[k]["mode"] != "exec" and k not in ("check",)]
    if unused:
        print("slaydda ishlatilmagan so'rovlar:", unused)
    errs = [k for k, v in R.items() if v.get("error") and "XATO" not in Q.get(k, {}).get("comment", "")]
    if errs:
        print("KUTILMAGAN XATOLAR:", errs)
    if SHRUNK:
        print("kod shrifti kichraytirildi (oldin, keyin, belgilar, kenglik):", sorted(set(SHRUNK)))
    print("sql", write_sql(OUT / "namoyish.sql"))
    print("md", write_md(OUT / "pgadmin.md"))
    p = d.save(OUT / "slaydlar.pptx")
    if "--no-pdf" not in sys.argv:
        export_pdf(p, p.with_suffix(".pdf"))
    for i, sl in enumerate(d.prs.slides, 1):
        ttl = next((sh.text_frame.text for sh in sl.shapes if sh.has_text_frame and sh.text_frame.text.strip()), "")
        print(f"{i:2d}  {ttl[:90]}")
    print("ok", p, d.n, "slayd")
