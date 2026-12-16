# -*- coding: utf-8 -*-
"""MB 3-amaliy, 2-versiya (kurs 19, o'zbekcha): SELECT — 2-amaliydagi "Universitet" bazasida.

Hamma misollar bitta bazada: fakultet, guruh, talaba, fan, baho (to'ldirilgan: 12 talaba, 24 ta baho).
Har misol ketma-ket slaydlarda: 1) ma'lumot (kerakli qatorlar sariq), 2) kerakli natija, 3) qanday qilinadi.
Birinchi slayd — savol va kerakli natija (talabalar o'ylaydi), keyingisi — xuddi shu + SQL.

Ishga tushirish:  python MB/onlayn/make_slides_3amaliy_v2.py [--no-pdf] [--checks fayl.json]
Natija: MB/onlayn/3-amaliy/2-versiya/slaydlar.pptx, .pdf va namoyish.sql (so'rovlar + kutilgan natijalar).
--checks: so'rovlar va kutilgan natijalarni JSON'ga yozadi — PGlite (PostgreSQL 19.0) da tekshirish uchun.
Uslub va vositalar: KT/onlayn/pptx_kit.py (oq fon, Calibri, bitta ko'k rang).
Baholash shkalasi va kredit — fan dasturidan: 60–69 → 3, 70–89 → 4, 90–100 → 5; 6 kredit = 180 soat.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "KT" / "onlayn"))
from pptx_kit import (BLUE, CODEBG, DARK, GRAY, LIGHT, NAVY, ORANGE, PALE, RED, WHITE, Deck, _cell, box, code,  # noqa: E402
                      export_pdf, line, poll, rgb, table, text)

OUT = ROOT / "MB/onlayn/3-amaliy/2-versiya"
HINT = "Javobni BBB so'rovnomasida belgilang."
HL = "FFE699"  # sariq marker — kerakli qatorlar

# ======================================================================
# Ma'lumot — 2-amaliydagi jadvallar, to'ldirilgan. Ismlar o'ylab topilgan.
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
]
FAN = [(1, "Ma'lumotlar bazasi", 6), (2, "Kompyuter tarmoqlari", 5), (3, "Oliy matematika", 6)]
D10, D11, D12 = "2026-12-10", "2026-12-11", "2026-12-12"
BAHO = [  # MB imtihoni 10.12 (Yusupova 12.12 da topshirgan), KT — 11.12, Oliy matematika — 12.12
    (1, 1, 86, D10), (2, 1, 92, D10), (3, 1, 58, D10), (4, 1, 77, D12), (5, 1, 64, D10),
    (6, 1, 85, D10), (7, 1, 95, D10), (8, 1, 45, D10), (9, 1, 73, D10), (11, 1, 90, D10),
    (1, 2, 74, D11), (2, 2, 89, D11), (5, 2, 81, D11), (7, 2, 96, D11), (10, 2, 55, D11), (12, 2, 78, D11),
    (1, 3, 94, D12), (3, 3, 65, D12), (4, 3, 70, D12), (7, 3, 91, D12), (8, 3, 60, D12), (9, 3, 62, D12),
    (11, 3, 93, D12), (12, 3, 52, D12),
]

T_COLS = ("talaba_id", "familiya", "ism", "tugilgan_sana", "telefon", "guruh_id")
B_COLS = ("talaba_id", "fan_id", "ball", "sana")
WID = {"talaba_id": 0.95, "familiya": 1.25, "ism": 1.0, "tugilgan_sana": 1.45, "telefon": 1.5, "guruh_id": 0.9,
       "fan_id": 0.75, "ball": 0.6, "sana": 1.15, "baholar": 0.95, "ortacha": 0.95, "eng_past": 1.0,
       "eng_yuqori": 1.1, "talabalar": 1.0, "telefoni_bor": 1.3, "guruhlar": 1.0, "kredit": 0.8, "soat": 0.7,
       "dekan": 1.35, "kurs": 0.6, "fakultet_id": 1.1, "count": 0.8}
CENTER = {"talaba_id", "fan_id", "guruh_id", "ball", "kurs", "kredit", "soat", "fakultet_id", "baholar", "ortacha",
          "eng_past", "eng_yuqori", "talabalar", "telefoni_bor", "guruhlar", "count"}
FAM = {t[0]: f"{t[1]} {t[2][0]}." for t in TALABA}           # 7 → "Ergasheva N."
FAN_Q = {1: "MB", 2: "KT", 3: "Oliy mat."}


def tal(ids, cols=(1, 2)):
    """talaba qatorlaridan ustunlar: tal([1, 2], (1, 2)) → [("Karimov", "Aziz"), ...]."""
    by = {t[0]: t for t in TALABA}
    return [tuple(by[i][c] for c in cols) for i in ids]


def bidx(pred):
    """BAHO'dagi qator raqamlari (0 dan), shart bo'yicha."""
    return {i for i, b in enumerate(BAHO) if pred(*b)}


def tidx(pred):
    return {i for i, t in enumerate(TALABA) if pred(*t)}


# ======================================================================
# So'rovlar va kutilgan natijalar (PGlite'da tekshiriladi: --checks)
# ======================================================================
Q = {}
USED = {}  # kalit → slayd raqamlari


def q(key, comment, sql, cols=None, rows=None, error=None):
    Q[key] = {"comment": comment, "sql": sql.strip("\n"), "cols": cols, "rows": rows, "error": error}


MB_ROWS = [(b[0], b[1], b[2]) for b in BAHO if b[1] == 1]
REYTING = [(7, 3, "94.0"), (11, 2, "91.5"), (2, 2, "90.5"), (6, 1, "85.0"), (1, 3, "84.7"), (4, 2, "73.5"),
           (5, 2, "72.5"), (9, 2, "67.5"), (12, 2, "65.0"), (3, 2, "61.5"), (10, 1, "55.0"), (8, 2, "52.5")]
G13 = [1, 2, 4, 6, 7, 8, 10, 11]

q("check", "Tekshirish: har jadvalda nechta qator", """
SELECT (SELECT COUNT(*) FROM fakultet) AS fakultet, (SELECT COUNT(*) FROM guruh) AS guruh,
       (SELECT COUNT(*) FROM talaba) AS talaba, (SELECT COUNT(*) FROM fan) AS fan,
       (SELECT COUNT(*) FROM baho) AS baho;""", ("fakultet", "guruh", "talaba", "fan", "baho"), [(3, 3, 12, 3, 24)])
q("cols", "Dekanatga ro'yxat: familiya, ism, telefon", """
SELECT familiya, ism, telefon
FROM talaba;""", ("familiya", "ism", "telefon"), [(t[1], t[2], t[4]) for t in TALABA])
q("star", "Hamma ustun", "SELECT * FROM talaba;", T_COLS, TALABA)
q("as", "Har fan necha soat (1 kredit = 30 soat)", """
SELECT nomi, kredit,
       kredit * 30 AS soat
FROM fan;""", ("nomi", "kredit", "soat"),
  [("Ma'lumotlar bazasi", 6, 180), ("Kompyuter tarmoqlari", 5, 150), ("Oliy matematika", 6, 180)])
q("as_noname", "AS'siz — ustun nomi ?column?", "SELECT nomi, kredit * 30 FROM fan;", ("nomi", "?column?"),
  [("Ma'lumotlar bazasi", 180), ("Kompyuter tarmoqlari", 150), ("Oliy matematika", 180)])
q("distinct", "Imtihonlar qaysi kunlarda bo'lgan", """
SELECT DISTINCT sana
FROM baho
ORDER BY sana;""", ("sana",), [(D10,), (D11,), (D12,)])
q("ki25", "KI-25 guruhi ro'yxati", """
SELECT familiya, ism
FROM talaba
WHERE guruh_id = 1;""", ("familiya", "ism"), tal([1, 2, 6, 7, 10]))
q("qarz", "Qarzdorlar: 60 dan past ball", """
SELECT talaba_id, fan_id, ball
FROM baho
WHERE ball < 60;""", ("talaba_id", "fan_id", "ball"), [(3, 1, 58), (8, 1, 45), (10, 2, 55), (12, 3, 52)])
q("qarz_le", "<= 60 bo'lsa — Hamidov (60) ham qo'shilib qoladi",
  "SELECT talaba_id, fan_id, ball FROM baho WHERE ball <= 60;", ("talaba_id", "fan_id", "ball"),
  [(3, 1, 58), (8, 1, 45), (10, 2, 55), (8, 3, 60), (12, 3, 52)])
q("gulomov", "Matn: familiyasi G'ulomov (apostrof — ikki marta)", """
SELECT familiya, ism, guruh_id
FROM talaba
WHERE familiya = 'G''ulomov';""", ("familiya", "ism", "guruh_id"), [("G'ulomov", "Sardor", 2)])
q("gulomov_err", "XATO · apostrof matnni yopib qo'ydi",
  "SELECT * FROM talaba WHERE familiya = 'G'ulomov';", error='syntax error at or near "ulomov"')
q("dq_err", "XATO · qo'sh qo'shtirnoq — ustun nomi deb o'qiladi",
  'SELECT * FROM talaba WHERE familiya = "Karimov";', error='column "Karimov" does not exist')
q("y2007", "Sana: 2007-yilda va undan keyin tug'ilganlar", """
SELECT familiya, ism, tugilgan_sana
FROM talaba
WHERE tugilgan_sana >= '2007-01-01';""", ("familiya", "ism", "tugilgan_sana"), tal([10, 12], (1, 2, 3)))
q("and", "MB fanidan 5 baho (90 va undan yuqori)", """
SELECT talaba_id, ball
FROM baho
WHERE fan_id = 1 AND ball >= 90;""", ("talaba_id", "ball"), [(2, 92), (7, 95), (11, 90)])
q("and_gt", "> 90 bo'lsa — Sobirova (aniq 90) tushib qoladi",
  "SELECT talaba_id, ball FROM baho WHERE fan_id = 1 AND ball > 90;", ("talaba_id", "ball"), [(2, 92), (7, 95)])
q("or", "KI-25 va IQ-24 talabalari: o'zbekchada \"va\", SQL'da OR", """
SELECT familiya, ism, guruh_id
FROM talaba
WHERE guruh_id = 1 OR guruh_id = 3;""", ("familiya", "ism", "guruh_id"), tal(G13, (1, 2, 5)))
q("or_and", "AND bilan — 0 qator: bitta talaba ikki guruhda o'qimaydi", """
SELECT familiya, ism, guruh_id
FROM talaba
WHERE guruh_id = 1 AND guruh_id = 3;""", ("familiya", "ism", "guruh_id"), [])
q("or_in", "IN — qisqasi", """
SELECT familiya, ism, guruh_id
FROM talaba
WHERE guruh_id IN (1, 3);""", ("familiya", "ism", "guruh_id"), tal(G13, (1, 2, 5)))
q("or_not", "<> — \"SI-25 dan boshqa hammasi\"", """
SELECT familiya, ism, guruh_id
FROM talaba
WHERE guruh_id <> 2;""", ("familiya", "ism", "guruh_id"), tal(G13, (1, 2, 5)))
q("or_not2", "NOT — xuddi shu", "SELECT familiya, ism, guruh_id FROM talaba WHERE NOT guruh_id = 2;",
  ("familiya", "ism", "guruh_id"), tal(G13, (1, 2, 5)))
q("qavs_a", "A) qavssiz: AND birinchi bajariladi → MB'ning HAMMA bahosi chiqadi", """
SELECT talaba_id, fan_id, ball
FROM baho
WHERE fan_id = 1 OR fan_id = 2 AND ball < 60;""", ("talaba_id", "fan_id", "ball"), MB_ROWS + [(10, 2, 55)])
q("qavs_b", "B) 0 qator: bitta baho ham MB, ham KT bo'lolmaydi", """
SELECT talaba_id, fan_id, ball
FROM baho
WHERE fan_id = 1 AND fan_id = 2 AND ball < 60;""", ("talaba_id", "fan_id", "ball"), [])
q("qavs_c", "C) to'g'risi — qavs bilan", """
SELECT talaba_id, fan_id, ball
FROM baho
WHERE (fan_id = 1 OR fan_id = 2) AND ball < 60;""", ("talaba_id", "fan_id", "ball"),
  [(3, 1, 58), (8, 1, 45), (10, 2, 55)])
q("qavs_in", "Yoki IN bilan — qavs kerak emas", """
SELECT talaba_id, fan_id, ball
FROM baho
WHERE fan_id IN (1, 2) AND ball < 60;""", ("talaba_id", "fan_id", "ball"), [(3, 1, 58), (8, 1, 45), (10, 2, 55)])
q("qavs2_a", "Yana bir misol, qavssiz: KI-25 ning hammasi chiqadi", """
SELECT familiya, guruh_id, tugilgan_sana
FROM talaba
WHERE guruh_id = 1 OR guruh_id = 2
  AND tugilgan_sana >= '2007-01-01';""", ("familiya", "guruh_id", "tugilgan_sana"),
  tal([1, 2, 6, 7, 10, 12], (1, 5, 3)))
q("qavs2_c", "Qavs bilan: 1-kursdan (KI-25, SI-25) 2007-yilda tug'ilganlar", """
SELECT familiya, guruh_id, tugilgan_sana
FROM talaba
WHERE (guruh_id = 1 OR guruh_id = 2)
  AND tugilgan_sana >= '2007-01-01';""", ("familiya", "guruh_id", "tugilgan_sana"), tal([10, 12], (1, 5, 3)))
q("between", "4 baho: 70 dan 89 gacha (chegaralar ham kiradi)", """
SELECT talaba_id, fan_id, ball
FROM baho
WHERE ball BETWEEN 70 AND 89;""", ("talaba_id", "fan_id", "ball"),
  [(1, 1, 86), (4, 1, 77), (6, 1, 85), (9, 1, 73), (1, 2, 74), (2, 2, 89), (5, 2, 81), (12, 2, 78), (4, 3, 70)])
q("between_date", "2006-yilda tug'ilganlar", """
SELECT familiya, ism, tugilgan_sana
FROM talaba
WHERE tugilgan_sana BETWEEN '2006-01-01' AND '2006-12-31';""", ("familiya", "ism", "tugilgan_sana"),
  tal([1, 3, 5, 7, 9], (1, 2, 3)))
q("like_to", "Familiyasi To bilan boshlanadi", "SELECT familiya, ism FROM talaba WHERE familiya LIKE 'To%';",
  ("familiya", "ism"), tal([3, 12]))
q("like_sardor", "Ismi Sardor", "SELECT familiya, ism FROM talaba WHERE ism = 'Sardor';", ("familiya", "ism"),
  tal([5, 12]))
q("like", "Qidiruv: \"Familiyasi To... edi, ismi Sardor\"", """
SELECT talaba_id, familiya,
       ism, guruh_id
FROM talaba
WHERE familiya LIKE 'To%'
  AND ism = 'Sardor';""", ("talaba_id", "familiya", "ism", "guruh_id"), [(12, "Tolipov", "Sardor", 2)])
q("like_ova", "-ova bilan tugaydi (Ergasheva chiqmaydi — u -eva)",
  "SELECT familiya FROM talaba WHERE familiya LIKE '%ova';", ("familiya",),
  [("Rahimova",), ("Yusupova",), ("Nurmatova",), ("Sobirova",)])
q("like_mat", "Ichida \"mat\" bor", "SELECT familiya FROM talaba WHERE familiya LIKE '%mat%';", ("familiya",),
  [("Toshmatov",), ("Nurmatova",)])
q("like__o", "Ikkinchi harfi o (_ — aynan bitta belgi)", "SELECT familiya FROM talaba WHERE familiya LIKE '_o%';",
  ("familiya",), [("Toshmatov",), ("Qodirov",), ("Sobirova",), ("Tolipov",)])
q("like_tel", "Telefoni +99890 bilan boshlanadi",
  "SELECT familiya, telefon FROM talaba WHERE telefon LIKE '+99890%';", ("familiya", "telefon"),
  tal([1, 7, 12], (1, 4)))
q("like_lower", "Kichik harf bilan — 0 qator: PostgreSQL'da LIKE harfni farqlaydi",
  "SELECT familiya FROM talaba WHERE familiya LIKE 'to%';", ("familiya",), [])
q("ilike", "ILIKE farqlamaydi", "SELECT familiya FROM talaba WHERE familiya ILIKE 'to%';", ("familiya",),
  [("Toshmatov",), ("Tolipov",)])
q("null_eq", "So'rovnomadan KEYIN: = NULL hech qachon ishlamaydi (xato ham bermaydi)",
  "SELECT * FROM talaba WHERE telefon = NULL;", T_COLS, [])
q("null", "Telefoni yozilmagan talabalar", """
SELECT familiya, ism, guruh_id
FROM talaba
WHERE telefon IS NULL;""", ("familiya", "ism", "guruh_id"), tal([4, 8], (1, 2, 5)))
q("notnull", "Telefoni borlar", "SELECT COUNT(*) FROM talaba WHERE telefon IS NOT NULL;", ("count",), [(10,)])
q("dekan_a", "NULL tuzog'i: dekani Nazarov B. bo'lmagan fakultetlar. Kutamiz 2 ta — chiqadi 1 ta", """
SELECT nomi, dekan
FROM fakultet
WHERE dekan <> 'Nazarov B.';""", ("nomi", "dekan"), [("Energetika", "Saidova M.")])
q("dekan_c", "To'g'risi", """
SELECT nomi, dekan
FROM fakultet
WHERE dekan <> 'Nazarov B.'
   OR dekan IS NULL;""", ("nomi", "dekan"), [("Iqtisodiyot", None), ("Energetika", "Saidova M.")])
q("order", "KI-25 jurnali: alifbo tartibida", """
SELECT familiya, ism
FROM talaba
WHERE guruh_id = 1
ORDER BY familiya;""", ("familiya", "ism"), tal([10, 7, 1, 6, 2]))
q("order2", "Avval guruh, guruh ichida alifbo", "SELECT guruh_id, familiya, ism FROM talaba ORDER BY guruh_id, familiya;",
  ("guruh_id", "familiya", "ism"), tal([10, 7, 1, 6, 2, 5, 9, 12, 3, 8, 11, 4], (5, 1, 2)))
q("top3", "MB olimpiadasiga eng kuchli 3 talaba", """
SELECT talaba_id, ball
FROM baho
WHERE fan_id = 1
ORDER BY ball DESC
LIMIT 3;""", ("talaba_id", "ball"), [(7, 95), (2, 92), (11, 90)])
q("young", "Eng yosh talaba: sana qancha katta bo'lsa, talaba shuncha yosh → DESC", """
SELECT familiya, ism, tugilgan_sana
FROM talaba
ORDER BY tugilgan_sana DESC
LIMIT 1;""", ("familiya", "ism", "tugilgan_sana"), tal([12], (1, 2, 3)))
q("old", "Eng katta talaba", "SELECT familiya, ism, tugilgan_sana FROM talaba ORDER BY tugilgan_sana LIMIT 1;",
  ("familiya", "ism", "tugilgan_sana"), tal([4], (1, 2, 3)))
q("agg", "MB bo'yicha hisobot: 10 qator → 1 qator", """
SELECT COUNT(*)            AS baholar,
       ROUND(AVG(ball), 1) AS ortacha,
       MIN(ball)           AS eng_past,
       MAX(ball)           AS eng_yuqori
FROM baho
WHERE fan_id = 1;""", ("baholar", "ortacha", "eng_past", "eng_yuqori"), [(10, "76.5", 45, 95)])
q("avg_raw", "ROUND'siz AVG", "SELECT AVG(ball) FROM baho WHERE fan_id = 1;", ("avg",), [("76.5000000000000000",)])
q("count", "COUNT nimani sanaydi: hamma qator, NULL bo'lmagani, har xillari", """
SELECT COUNT(*) AS talabalar,
  COUNT(telefon) AS telefoni_bor,
  COUNT(DISTINCT guruh_id)
    AS guruhlar
FROM talaba;""", ("talabalar", "telefoni_bor", "guruhlar"), [(12, 10, 3)])
q("sum", "Uchala fanning jami krediti","SELECT SUM(kredit) AS jami_kredit FROM fan;", ("jami_kredit",), [(17,)])
q("gb_guruh", "Har guruhda nechta talaba", """
SELECT guruh_id, COUNT(*) AS talabalar
FROM talaba
GROUP BY guruh_id
ORDER BY guruh_id;""", ("guruh_id", "talabalar"), [(1, 5), (2, 4), (3, 3)])
q("gb_fan", "Qaysi fan eng qiyin: har fan bo'yicha o'rtacha ball", """
SELECT fan_id,
       COUNT(*)            AS baholar,
       ROUND(AVG(ball), 1) AS ortacha,
       MIN(ball)           AS eng_past,
       MAX(ball)           AS eng_yuqori
FROM baho
GROUP BY fan_id
ORDER BY ortacha;""", ("fan_id", "baholar", "ortacha", "eng_past", "eng_yuqori"),
  [(3, 8, "73.4", 52, 94), (1, 10, "76.5", 45, 95), (2, 6, "78.8", 55, 96)])
q("reyting", "Talabalar reytingi: har kimning o'rtacha bali", """
SELECT talaba_id,
       COUNT(*)            AS baholar,
       ROUND(AVG(ball), 1) AS ortacha
FROM baho
GROUP BY talaba_id
ORDER BY ortacha DESC;""", ("talaba_id", "baholar", "ortacha"), REYTING)
q("gb_err", "XATO · familiya GROUP BY'da ham, agregat ichida ham emas", """
SELECT guruh_id, familiya, COUNT(*)
FROM talaba
GROUP BY guruh_id;""", error='column "talaba.familiya" must appear in the GROUP BY clause or be used in an aggregate '
                          'function')
q("alo", "A'lochilar: o'rtacha bali 90 va undan yuqori", """
SELECT talaba_id,
       ROUND(AVG(ball), 1) AS ortacha
FROM baho
GROUP BY talaba_id
HAVING AVG(ball) >= 90
ORDER BY ortacha DESC;""", ("talaba_id", "ortacha"), [(7, "94.0"), (11, "91.5"), (2, "90.5")])
q("alo_where", "Taqqoslash: WHERE — kamida bitta 90+ bahosi borlar (Karimov ham — Oliy matematikadan 94)", """
SELECT DISTINCT talaba_id
FROM baho
WHERE ball >= 90
ORDER BY talaba_id;""", ("talaba_id",), [(1,), (2,), (7,), (11,)])
q("alo_err", "XATO · agregat WHERE'da ishlamaydi: WHERE guruhlashdan OLDIN bajariladi", """
SELECT talaba_id, AVG(ball)
FROM baho
WHERE AVG(ball) >= 90
GROUP BY talaba_id;""", error="aggregate functions are not allowed in WHERE")
q("cnt3", "Uchala imtihonni topshirganlar", """
SELECT talaba_id, COUNT(*) AS baholar
FROM baho
GROUP BY talaba_id
HAVING COUNT(*) = 3
ORDER BY talaba_id;""", ("talaba_id", "baholar"), [(1, 3), (7, 3)])
q("guruh4", "4 va undan ko'p talabasi bor guruhlar", """
SELECT guruh_id, COUNT(*) AS talabalar
FROM talaba
GROUP BY guruh_id
HAVING COUNT(*) >= 4
ORDER BY guruh_id;""", ("guruh_id", "talabalar"), [(1, 5), (2, 4)])
q("all", "IT Park amaliyotiga: MB va KT bo'yicha o'rtachasi 85+ talabalar, kuchlisidan", """
SELECT talaba_id,
       ROUND(AVG(ball), 1) AS ortacha
FROM baho
WHERE fan_id IN (1, 2)
GROUP BY talaba_id
HAVING AVG(ball) >= 85
ORDER BY ortacha DESC;""", ("talaba_id", "ortacha"), [(7, "95.5"), (2, "90.5"), (11, "90.0"), (6, "85.0")])
q("all_where", "Oraliq qadam: WHERE'dan keyin nechta qator qoladi", """
SELECT COUNT(*) AS qatorlar, COUNT(DISTINCT talaba_id) AS talabalar
FROM baho
WHERE fan_id IN (1, 2);""", ("qatorlar", "talabalar"), [(16, 12)])
q("alias_err", "XATO · HAVING'da SELECT'dagi nom (ortacha) hali yo'q", """
SELECT talaba_id, ROUND(AVG(ball), 1) AS ortacha
FROM baho
GROUP BY talaba_id
HAVING ortacha >= 85;""", error='column "ortacha" does not exist')

BLOCKS = [
    ("2-blok. SELECT, AS, DISTINCT", ["cols", "star", "as", "as_noname", "distinct"]),
    ("3-blok. WHERE: qaysi qatorlar?", ["ki25", "qarz", "qarz_le", "gulomov", "gulomov_err", "dq_err", "y2007"]),
    ("4-blok. AND, OR, NOT", ["and", "and_gt", "or", "or_and", "or_in", "or_not", "or_not2"]),
    ("5-blok. Qavs: AND OR'dan oldin bajariladi. So'rovnoma 1 dan KEYIN",
     ["qavs_a", "qavs_b", "qavs_c", "qavs_in", "qavs2_a", "qavs2_c"]),
    ("6-blok. BETWEEN va LIKE", ["between", "between_date", "like_to", "like_sardor", "like", "like_ova", "like_mat",
                                 "like__o", "like_tel", "like_lower", "ilike"]),
    ("7-blok. NULL — \"noma'lum\"", ["null", "null_eq", "notnull", "dekan_a", "dekan_c"]),
    ("8-blok. ORDER BY va LIMIT", ["order", "order2", "top3", "young", "old"]),
    ("9-blok. Agregat funksiyalar: ko'p qator → 1 qator", ["agg", "avg_raw", "count", "sum"]),
    ("10-blok. GROUP BY: uyumlarga ajratib hisoblash", ["gb_guruh", "gb_fan", "reyting", "gb_err"]),
    ("11-blok. HAVING: guruhlardan tanlash", ["alo", "alo_where", "alo_err", "cnt3", "guruh4"]),
    ("12-blok. Hammasi bitta so'rovda. Bajarilish tartibi: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY",
     ["all", "all_where", "alias_err"]),
]


def sql_val(v):
    if v is None:
        return "NULL"
    if isinstance(v, int):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"


def setup_sql():
    """1-blok: 2-amaliydagi jadvallar (xuddi o'sha CREATE TABLE) va to'ldirilgan ma'lumot."""
    ddl = """CREATE TABLE fakultet (
    fakultet_id  INT PRIMARY KEY,
    nomi         VARCHAR(100) NOT NULL UNIQUE,
    dekan        VARCHAR(60)
);
CREATE TABLE guruh (
    guruh_id     INT PRIMARY KEY,
    nomi         VARCHAR(20) NOT NULL UNIQUE,
    kurs         SMALLINT NOT NULL CHECK (kurs BETWEEN 1 AND 4),
    fakultet_id  INT NOT NULL REFERENCES fakultet (fakultet_id)
);
CREATE TABLE talaba (
    talaba_id      INT PRIMARY KEY,
    familiya       VARCHAR(40) NOT NULL,
    ism            VARCHAR(40) NOT NULL,
    tugilgan_sana  DATE,
    telefon        VARCHAR(13) UNIQUE,
    guruh_id       INT NOT NULL REFERENCES guruh (guruh_id)
);
CREATE TABLE fan (
    fan_id  INT PRIMARY KEY,
    nomi    VARCHAR(80) NOT NULL UNIQUE,
    kredit  SMALLINT NOT NULL DEFAULT 6 CHECK (kredit BETWEEN 1 AND 10)
);
CREATE TABLE baho (
    talaba_id  INT REFERENCES talaba (talaba_id) ON DELETE CASCADE,
    fan_id     INT REFERENCES fan (fan_id),
    ball       SMALLINT NOT NULL CHECK (ball BETWEEN 0 AND 100),
    sana       DATE NOT NULL DEFAULT CURRENT_DATE,
    PRIMARY KEY (talaba_id, fan_id)
);
"""

    def ins(name, rows, per_line=1):
        vals = ["(" + ", ".join(sql_val(v) for v in r) + ")" for r in rows]
        lines = [", ".join(vals[i:i + per_line]) for i in range(0, len(vals), per_line)]
        return f"INSERT INTO {name} VALUES\n" + ",\n".join(lines) + ";\n"

    return (ddl + ins("fakultet", FAKULTET, 3) + ins("guruh", GURUH, 3) + ins("talaba", TALABA)
            + ins("fan", FAN, 3) + ins("baho", BAHO, 4))


# ======================================================================
# Slayd vositalari
# ======================================================================
LX, RX, RW = 0.6, 8.0, 4.75
LBL_Y, TBL_Y = 1.36, 1.76


def fmt(v):
    return "[null]" if v is None else str(v)


def fit(cols, widths, size):
    """Sarlavha ikki qatorga bo'linmasin: ustun kengligi kamida sarlavha uzunligicha."""
    widths = list(widths or [WID.get(c, 1.2) for c in cols])
    return [max(w, len(c) * size * 0.0066 + 0.22) for c, w in zip(cols, widths)]


def lbl(s, x, y, t, w=7.0, size=15, color=BLUE):
    text(s, x, y, w, 0.36, [t], size=size, bold=True, color=color, space=0)


def caption(s, x, y, w, t, size=13, color=GRAY, h=0.4):
    text(s, x, y, w, h, [t], size=size, color=color, space=0)


def dtable(s, x, y, cols, rows, widths=None, size=13, row_h=0.34, hl=(), hl_cols=(), fills=None, colors=None,
           bold=(), hl_fill=HL):
    """Jadval pgAdmin natijasidek. hl — sariq qatorlar (0 dan), hl_cols — sariq ustunlar,
    fills {qator: rang}, colors {(qator, ustun): matn rangi}, bold {(qator, ustun)}."""
    widths = fit(cols, widths, size)
    aligns = "".join("c" if c in CENTER else "l" for c in cols)
    disp = [[fmt(v) for v in r] for r in rows]
    gf = table(s, x, y, sum(widths), [list(cols)] + disp, widths, size=size, row_h=row_h, aligns=aligns)
    t = gf.table
    for ci in hl_cols:
        _cell(t.cell(0, ci), HL)
    for ri in range(len(rows)):
        for ci in range(len(cols)):
            fill = (fills or {}).get(ri)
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
    return gf


def side_notes(s, x, y, row_h, notes, w=1.9, size=12, color=GRAY):
    for i, n in enumerate(notes):
        if n:
            text(s, x, y + row_h * (i + 1), w, row_h, [n], size=size, color=color, anchor="middle", space=0)


def src_talaba(s, label="1. Ma'lumot — talaba", rows=TALABA, cols=T_COLS, **kw):
    lbl(s, LX, LBL_Y, label)
    return dtable(s, LX, TBL_Y, cols, rows, **kw)


def halves(s, x, y, cols, rows, widths=None, gap=0.15, hl=(), fills=None, colors=None, bold=(), **kw):
    """Uzun jadval ikki ustunda: 1–12 va 13–24 qatorlar."""
    widths = fit(cols, widths, kw.get("size", 13))
    n = (len(rows) + 1) // 2
    xs = [x, x + sum(widths) + gap]
    for k in range(2):
        lo, hi = k * n, min(len(rows), (k + 1) * n)
        sub = rows[lo:hi]
        dtable(s, xs[k], y, cols, sub, widths, hl={i - lo for i in hl if lo <= i < hi},
               fills={i - lo: f for i, f in (fills or {}).items() if lo <= i < hi},
               colors={(i - lo, c): f for (i, c), f in (colors or {}).items() if lo <= i < hi},
               bold={(i - lo, c) for (i, c) in bold if lo <= i < hi}, **kw)
    return xs


def src_baho(s, label="1. Ma'lumot — baho", rows=BAHO, cols=B_COLS, **kw):
    lbl(s, LX, LBL_Y, label)
    return halves(s, LX, TBL_Y, cols, rows, **kw)


def need(s, key=None, cols=None, rows=None, widths=None, x=RX, y=TBL_Y, size=14, row_h=0.34, notes=None,
         limit=None, label="2. Kerakli natija"):
    """O'ng tomondagi "kerakli natija" jadvali. notes — har qator yonida kulrang izoh (kim, qaysi fan)."""
    if key:
        cols, rows = Q[key]["cols"], Q[key]["rows"]
    lbl(s, x, LBL_Y, label, w=RW)
    shown = rows[:limit] if limit else rows
    widths = fit(cols, widths, size)
    dtable(s, x, y, cols, shown, widths, size=size, row_h=row_h)
    if notes:
        side_notes(s, x + sum(widths) + 0.1, y, row_h, notes[:len(shown)], w=RW - sum(widths) - 0.1)
    bottom = y + row_h * (len(shown) + 1)
    if limit and len(rows) > limit:
        caption(s, x, bottom + 0.02, RW, f"… jami {len(rows)} qator")
        bottom += 0.36
    return bottom


def code_h(n, size):
    return n * size * 1.2 / 72 + 0.22


def sql_lines(key, navy=()):
    return [(ln, NAVY) if i in navy else ln for i, ln in enumerate(Q[key]["sql"].split("\n"))]


def ask(s, y, hint, x=RX, w=RW, h=None):
    lbl(s, x, y, "3. Qanday qilinadi", w=w)
    h = h or min(1.35, 6.75 - y - 0.4)
    box(s, x, y + 0.4, w, h, ["**Qanday yozamiz?**", hint], fill=WHITE, border=BLUE, dash=True, size=15,
        align="left", anchor="middle", margin=0.2, space=4)


def how(s, y, key, navy=(), size=15, notes=None, notes_size=14, x=RX, w=RW):
    lbl(s, x, y, "3. Qanday qilinadi", w=w)
    lines = sql_lines(key, navy)
    h = code_h(len(lines), size)
    code(s, x, y + 0.4, w, h, lines, size=size)
    if notes:
        text(s, x, y + 0.5 + h, w, max(0.4, 6.85 - (y + 0.5 + h)), notes, size=notes_size, space=4)
    return y + 0.4 + h


def sql_steps(s, x, y, w, rows, code_w, size=15, row_h=0.44):
    """Annotatsiyali SQL: chapda qator (Consolas, kulrang fon), o'ngda — nima qiladi."""
    gf = table(s, x, y, w, [[f"`{c}`", n] for c, n in rows], [code_w, w - code_w], size=size, header=False,
               row_h=row_h, aligns="ll")
    t = gf.table
    for ri in range(len(rows)):
        _cell(t.cell(ri, 0), CODEBG)
        _cell(t.cell(ri, 1), WHITE)
        for p in t.cell(ri, 1).text_frame.paragraphs:
            for r in p.runs:
                r.font.color.rgb = rgb(GRAY)
    return y + row_h * len(rows)


def use(d, *keys):
    for k in keys:
        USED.setdefault(k, []).append(d.n)


def code_poll(d, label, question, options, sql=None, notes=None, opt_size=17):
    """So'rovnoma: variantlarda SQL (backtick ichida) — Consolas."""
    s = d.slide(label, notes=notes)
    text(s, 0.8, 1.5, 11.8, 1.2, [question], size=26, bold=True)
    y, step = 2.75, 0.8
    if sql:
        code(s, 0.8, 2.6, 11.8, 0.62, [sql], size=19)
        y, step = 3.5, 0.7
    for o in options:
        letter, rest = o.split(")", 1)
        rest = rest.strip()
        text(s, 1.0, y, 0.6, 0.6, [f"**{letter})**"], size=24, anchor="middle")
        text(s, 1.6, y, 11.1, 0.6, [rest], size=opt_size if rest.startswith("`") else 24, anchor="middle")
        y += step
    text(s, 0.8, 6.45, 11.8, 0.4, [HINT], size=14, color=GRAY)
    return s


def entity(s, x, y, w, name, cols, size=13):
    box(s, x, y, w, 0.42, [name], fill=NAVY, border=NAVY, size=15, bold=True, color=WHITE)
    h = 0.29 * len(cols) + 0.14
    box(s, x, y + 0.42, w, h, cols, fill=WHITE, border=BLUE, size=size, align="left", anchor="top",
        margin=0.12, space=0)
    return y + 0.42 + h


# ======================================================================
# Slaydlar
# ======================================================================
def build():
    d = Deck("Ma'lumotlar bazasi · 3-amaliy mashg'ulot")
    i_ki25 = tidx(lambda *t: t[5] == 1)

    # 1 — sarlavha
    s = d.slide()
    text(s, 0.9, 1.55, 7, 0.5, ["Ma'lumotlar bazasi"], size=20, color=BLUE)
    text(s, 0.9, 2.05, 7.2, 0.9, ["3-amaliy mashg'ulot"], size=40, bold=True, color=NAVY)
    text(s, 0.9, 3.0, 7.2, 0.8, ["SELECT: bazadan javob olamiz"], size=28, space=0)
    line(s, 0.95, 3.95, 7.5, 3.95, color=BLUE, width=2)
    text(s, 0.9, 4.1, 7.2, 0.9, ["2-amaliydagi Universitet bazasi:", "guruhlar, talabalar, baholar"], size=18,
         color=GRAY, space=0)
    code(s, 8.3, 1.7, 4.45, 1.2, ["SELECT familiya, ism", "FROM talaba", "WHERE guruh_id = 1;"], size=15)
    table(s, 8.3, 3.1, 4.45, [["familiya", "ism"], ["Karimov", "Aziz"], ["Rahimova", "Dilnoza"],
                              ["Qodirov", "Bobur"]], [2.4, 2.05], size=15, row_h=0.4, aligns="ll")
    text(s, 8.3, 4.8, 4.45, 0.7, ["… KI-25 guruhining ro'yxati. Bugun bazaga shunday savollar beramiz."],
         size=13, color=GRAY)

    # 2 — baza
    s = d.slide("Bugungi baza: 2-amaliydagi Universitet",
                notes="1-blokni (namoyish.sql) chatga tashlang. Chat qabul qilmasa — BBB'dagi Umumiy qaydlar "
                      "(Shared notes). 2-amaliydagi familiya_univer ga tegmaymiz: u yerda o'tgan darsda "
                      "o'chirilgan-o'zgartirilgan ma'lumot qolgan.")
    use(d, "check")
    ents = [("fakultet", ["fakultet_id (PK)", "nomi", "dekan"], "3 qator"),
            ("guruh", ["guruh_id (PK)", "nomi", "kurs", "fakultet_id (FK)"], "3 qator"),
            ("talaba", ["talaba_id (PK)", "familiya", "ism", "tugilgan_sana", "telefon", "guruh_id (FK)"],
             "12 qator"),
            ("baho", ["talaba_id (FK)", "fan_id (FK)", "ball", "sana"], "24 qator"),
            ("fan", ["fan_id (PK)", "nomi", "kredit"], "3 qator")]
    ew, gap = 2.15, 0.35
    for k, (nm, cols, cnt) in enumerate(ents):
        x = 0.6 + k * (ew + gap)
        bottom = entity(s, x, 1.5, ew, nm, cols)
        text(s, x, bottom + 0.05, ew, 0.4, [cnt], size=15, bold=True, color=NAVY, align="center", space=0)
        if k < len(ents) - 1:
            line(s, x + ew, 1.71, x + ew + gap, 1.71, color=BLUE, width=1.5)
    box(s, 0.6, 4.45, 7.3, 2.05, ["**Birga qilamiz**",
                                  "1. pgAdmin → Databases → Create → Database → `familiya_univer2`",
                                  "2. Tools → **Query Tool**",
                                  "3. Chatdagi **1-blok**ni joylang → **F5** → pastda `INSERT 0 24`",
                                  "4. Tekshiring: `SELECT * FROM baho;` → 24 qator"],
        fill=PALE, border=None, size=16, align="left", anchor="top", margin=0.22, space=6)
    text(s, 8.2, 4.45, 4.55, 2.1, ["Jadvallar o'tgan darsdagidek, faqat to'ldirildi: 12 talaba, 24 ta baho.",
                                   "2-amaliydagi `familiya_univer` ga tegmaymiz.",
                                   "onecompiler'da: 1-blok tepada, so'rov pastida, Run.",
                                   "Ismlar o'ylab topilgan."], size=14, color=GRAY, space=5)

    # 3 — umumiy ma'lumot: talaba, guruh, fakultet
    s = d.slide("Umumiy ma'lumot: talaba, guruh, fakultet")
    src_talaba(s, label="talaba — 12 qator")
    caption(s, LX, 6.25, 7.1, "[null] — qiymat yo'q: Yusupova va Hamidovning telefoni yozilmagan.")
    lbl(s, RX, LBL_Y, "guruh", w=RW)
    dtable(s, RX, TBL_Y, ("guruh_id", "nomi", "kurs", "fakultet_id"), GURUH, [0.95, 1.1, 0.65, 1.15], size=13)
    lbl(s, RX, 3.35, "fakultet", w=RW)
    dtable(s, RX, 3.75, ("fakultet_id", "nomi", "dekan"), FAKULTET, [1.1, 2.15, 1.35], size=13)
    text(s, RX, 5.25, RW, 1.3, ["talaba.guruh_id → guruh, guruh.fakultet_id → fakultet.",
                                "Masalan, Karimov: guruh_id = 1 → KI-25 → Kompyuter injiniringi."],
         size=13, color=GRAY, space=4)

    # 4 — umumiy ma'lumot: baho va fan
    s = d.slide("Umumiy ma'lumot: baho va fan")
    src_baho(s, label="baho — 24 qator")
    caption(s, LX, 6.25, 7.1, "Bitta qator — bitta talabaning bitta fandan bahosi. Kimligini o'ng tomondan qarang.")
    lbl(s, RX, LBL_Y, "fan", w=RW)
    dtable(s, RX, TBL_Y, ("fan_id", "nomi", "kredit"), FAN, [0.8, 2.95, 1.0], size=13)
    lbl(s, RX, 3.25, "talaba_id — kim?", w=RW)
    leg = [[str(i), FAM[i], str(i + 6), FAM[i + 6]] for i in range(1, 7)]
    table(s, RX, 3.62, RW, [["id", "talaba", "id", "talaba"]] + leg, [0.45, 1.9, 0.5, 1.9], size=12, row_h=0.28,
          aligns="clcl")
    box(s, RX, 5.7, RW, 0.85, ["Shkala (fan dasturidan): **90–100 → 5**, **70–89 → 4**, **60–69 → 3**, "
                               "60 dan past — qarzdor"], fill=PALE, border=None, size=14, align="left", margin=0.2)

    # 5 — usul
    s = d.slide("Savoldan so'rovga: 3 qadam")
    steps = [("1. Ma'lumot", "Javob qaysi jadvalda? Qaysi ustunlarda?"),
             ("2. Kerakli natija", "Qaysi ustunlar, qaysi qatorlar, qanday tartibda chiqsin? Natijani avval "
                                   "ko'z oldingizga keltiring."),
             ("3. Qanday qilinadi", "Shundan keyin yozamiz: SELECT … FROM … WHERE … ORDER BY …")]
    for k, (h_, t_) in enumerate(steps):
        x = 0.6 + k * 4.12
        box(s, x, 1.5, 3.9, 1.55, [f"**{h_}**", t_], fill=PALE if k < 2 else WHITE, border=BLUE, size=16,
            align="left", anchor="top", margin=0.2, space=6)
        if k < 2:
            line(s, x + 3.9, 2.27, x + 4.12, 2.27, color=BLUE, width=1.5, end_arrow=True)
    table(s, 0.6, 3.35, 7.4, [["Band", "Nimani so'raydi", "Misol"],
                              ["SELECT", "nimani ko'rsatay?", "`familiya, ism`"],
                              ["FROM", "qaysi jadvaldan?", "`talaba`"],
                              ["WHERE", "qaysi qatorlarni?", "`guruh_id = 1`"],
                              ["GROUP BY", "nima bo'yicha guruhlay?", "darsning oxirida"],
                              ["HAVING", "qaysi guruhlarni?", "darsning oxirida"],
                              ["ORDER BY", "qanday tartibda?", "`familiya`"],
                              ["LIMIT", "nechtasini?", "`3`"]],
          [1.45, 2.85, 3.1], size=15, row_h=0.4, aligns="lll", bold_first_col=True)
    box(s, 8.3, 3.35, 4.45, 3.2, ["**Har misol ikki slaydda**",
                                  "Birinchisida — ma'lumot va kerakli natija. O'ylang, chatga yozing.",
                                  "Ikkinchisida — yechim: SQL.",
                                  "Kerakli qatorlar jadvalda **sariq**."],
        fill=PALE, border=None, size=16, align="left", anchor="top", margin=0.22, space=8)

    # ---------------- SELECT ----------------
    # 6–7 — ustunlar
    title = "Dekanatga ro'yxat kerak: familiya, ism, telefon"
    for st in "AB":
        s = d.slide(title)
        src_talaba(s, hl_cols={1, 2, 4})
        caption(s, LX, 6.25, 7.1, "Qatorlar — hammasi, ustunlar — uchtasi (sariq).")
        y = need(s, "cols", widths=[1.25, 1.05, 1.5], limit=6, row_h=0.32, size=13)
        if st == "A":
            ask(s, y + 0.12, "Chatga yozing: `SELECT … FROM …`")
        else:
            use(d, "cols", "star")
            lbl(s, RX, y + 0.12, "3. Qanday qilinadi", w=RW)
            yy = sql_steps(s, RX, y + 0.52, RW, [("SELECT familiya, ism, telefon", "ustunlar"),
                                                  ("FROM talaba;", "jadval")], 3.55, size=14, row_h=0.42)
            text(s, RX, yy + 0.1, RW, 6.85 - yy - 0.1, ["`SELECT * FROM talaba;` — hamma ustun (`*`).",
                                                        "Ustunlar vergul bilan, oxirgisidan keyin vergul yo'q."],
                 size=14, space=4)

    # 8 — AS
    s = d.slide("Fan necha soat? Hisoblangan ustun va AS")
    use(d, "as", "as_noname")
    lbl(s, LX, LBL_Y, "1. Ma'lumot — fan")
    dtable(s, LX, TBL_Y, ("fan_id", "nomi", "kredit"), FAN, [0.85, 3.0, 1.0], size=15, row_h=0.42, hl_cols={2})
    text(s, LX, 3.65, 6.9, 1.3, ["Fan dasturida: \"6 kredit — jami 180 soat\". Demak, **1 kredit = 30 soat**.",
                                 "Soat jadvalda yo'q — uni hisoblaymiz."], size=16, space=8)
    box(s, LX, 5.1, 6.9, 1.4, ["`soat` bazada saqlanmaydi — har safar hisoblanadi, Excel'dagi formuladek.",
                               "`AS` — natijadagi ustunga nom. AS'siz ustun nomi `?column?` bo'lib chiqadi."],
        fill=PALE, border=None, size=15, align="left", margin=0.22, space=6)
    need(s, "as", widths=[2.6, 1.0, 0.85], size=14, row_h=0.4)
    how(s, 3.65, "as", navy=(1,), size=16)

    # 9 — DISTINCT
    s = d.slide("Imtihonlar qaysi kunlarda bo'lgan? DISTINCT")
    use(d, "distinct")
    src_baho(s, hl_cols={3})
    caption(s, LX, 6.25, 7.1, "24 ta sana, lekin ko'pi takrorlanadi.")
    y = need(s, "distinct", widths=[1.6], size=15, row_h=0.4,
             notes=["MB", "KT", "Oliy mat. (va Yusupovaning MB'si)"])
    how(s, y + 0.15, "distinct", navy=(0,), size=16,
        notes=["`DISTINCT` — bir xil qatorlarni bittaga qisqartiradi: 24 → 3.",
               ("`ORDER BY` — tartib uchun, keyinroq batafsil.", {"color": GRAY})])

    # ---------------- WHERE ----------------
    title = "KI-25 guruhi ro'yxati kerak"
    for st in "AB":
        s = d.slide(title, notes="KI-25 ning raqami guruh jadvalida: guruh_id = 1. Ikkala jadvalni bitta so'rovda "
                                 "ulash — keyingi darsda (JOIN).")
        src_talaba(s, hl=i_ki25, bold={(i, 5) for i in i_ki25})
        caption(s, LX, 6.25, 7.1, "guruh jadvalidan: KI-25 → guruh_id = 1, SI-25 → 2, IQ-24 → 3.")
        y = need(s, "ki25", widths=[1.6, 1.4], size=14)
        if st == "A":
            ask(s, y + 0.15, "Chatga yozing: `SELECT … FROM talaba WHERE …`")
        else:
            use(d, "ki25")
            lbl(s, RX, y + 0.15, "3. Qanday qilinadi", w=RW)
            yy = sql_steps(s, RX, y + 0.55, RW, [("SELECT familiya, ism", "ustunlar"), ("FROM talaba", "jadval"),
                                                  ("WHERE guruh_id = 1;", "qatorlar (sariq)")], 3.0, size=15)
            text(s, RX, yy + 0.12, RW, 6.85 - yy - 0.12,
                 ["WHERE har bir qatorga savol beradi: \"guruh_id 1 mi?\" Ha bo'lsa — natijaga."], size=14)

    # 12–13 — qarzdorlar
    i_q = bidx(lambda t, f, b, sn: b < 60)
    i_60 = [i for i, b in enumerate(BAHO) if b[2] == 60][0]
    title = "Qarzdorlar kerak: 60 dan past ball olganlar"
    nq = [f"{FAM[r[0]]} · {FAN_Q[r[1]]}" for r in Q["qarz"]["rows"]]
    for st in "AB":
        s = d.slide(title)
        src_baho(s, hl=i_q, colors={(i_60, 2): ORANGE}, bold={(i_60, 2)})
        caption(s, LX, 6.25, 7.1, "Hamidov Oliy matematikadan aniq 60 oldi — o'tdi (60–69 → 3), qarzdor emas.",
                color=ORANGE)
        y = need(s, "qarz", widths=[0.95, 0.75, 0.6], notes=nq)
        if st == "A":
            ask(s, y + 0.15, "Qaysi ustunda shart? Belgisi qanday?")
        else:
            use(d, "qarz", "qarz_le")
            yy = how(s, y + 0.15, "qarz", navy=(2,), size=15)
            table(s, RX, yy + 0.12, RW, [["Belgi", "Ma'nosi"], ["`=`   `<>`", "teng, teng emas"],
                                         ["`<`   `>`", "kichik, katta"], ["`<=`   `>=`", "kichik/katta yoki teng"]],
                  [1.6, 3.15], size=13, row_h=0.3, aligns="ll")
            caption(s, RX, yy + 1.35, RW, "`ball <= 60` desangiz — Hamidov ham qarzdor bo'lib qoladi.", size=13,
                    color=DARK)

    # 14 — matn va sana
    s = d.slide("Matn va sana bilan shart: qo'shtirnoq qoidasi")
    use(d, "gulomov", "y2007", "gulomov_err", "dq_err")
    i_g = tidx(lambda *t: t[1] == "G'ulomov")
    i_y = tidx(lambda *t: t[3] >= "2007-01-01")
    src_talaba(s, hl=i_g, fills={i: LIGHT for i in i_y})
    caption(s, LX, 6.25, 7.1, "Sariq — a) misol, ko'k — b) misol.")
    lbl(s, RX, LBL_Y, "a) Familiyasi G'ulomov", w=RW)
    code(s, RX, 1.76, RW, code_h(3, 14), sql_lines("gulomov", navy=(2,)), size=14)
    dtable(s, RX, 2.75, Q["gulomov"]["cols"], Q["gulomov"]["rows"], [1.3, 1.0, 0.9], size=13, row_h=0.3)
    lbl(s, RX, 3.5, "b) 2007-yilda va undan keyin tug'ilganlar", w=RW)
    code(s, RX, 3.9, RW, code_h(3, 14), sql_lines("y2007", navy=(2,)), size=14)
    dtable(s, RX, 4.89, Q["y2007"]["cols"], Q["y2007"]["rows"], [1.35, 1.0, 1.45], size=13, row_h=0.3)
    box(s, RX, 5.9, RW, 0.95, ["Matn va sana — **'bittalik'** qo'shtirnoqda, son — qo'shtirnoqsiz. Apostrof — "
                               "ikki marta: `'G''ulomov'`. Sana — `'yil-oy-kun'`."],
        fill=PALE, border=None, size=13, align="left", margin=0.15)

    # ---------------- AND, OR, NOT ----------------
    i_and = bidx(lambda t, f, b, sn: f == 1 and b >= 90)
    i_sob = [i for i, b in enumerate(BAHO) if b[0] == 11 and b[1] == 1][0]
    title = "MB fanidan 5 baho olganlar kerak (90+)"
    na = [FAM[r[0]] for r in Q["and"]["rows"]]
    for st in "AB":
        s = d.slide(title)
        src_baho(s, hl=i_and, bold={(i_sob, 2)})
        caption(s, LX, 6.25, 7.1, "Ikkita shart: fan — MB (fan_id = 1) va ball — 90 yoki undan yuqori.")
        y = need(s, "and", widths=[0.95, 0.7], notes=na)
        if st == "A":
            ask(s, y + 0.15, "Ikki shartni qanday ulaymiz?")
        else:
            use(d, "and", "and_gt")
            how(s, y + 0.15, "and", navy=(2,), size=15,
                notes=["- `AND` — **ikkala** shart ham bajarilsin.",
                       "- Ergasheva KT'dan 96 oldi — lekin fan boshqa, chiqmaydi.",
                       "- `ball > 90` yozsangiz — Sobirova (aniq 90) tushib qoladi: 2 qator."])

    # 17–18 — OR
    i_or = tidx(lambda *t: t[5] in (1, 3))
    title = "KI-25 va IQ-24 talabalari kerak"
    s = d.slide(title)
    src_talaba(s, hl=i_or, bold={(i, 5) for i in i_or})
    caption(s, LX, 6.25, 7.1, "Ertaga ikki guruh bitta xonada imtihon topshiradi: guruh_id 1 va 3 — 8 kishi.")
    y = need(s, "or", widths=[1.35, 1.2, 0.95], size=13, row_h=0.31)
    ask(s, y + 0.12, "O'zbekchada \"KI-25 **va** IQ-24\". SQL'da ham AND yozamizmi?")
    s = d.slide(title, notes="Avval chatga so'rang: AND yozsak nima chiqadi? Keyin pgAdmin'da or_and so'rovini "
                             "bajaring — 0 qator.")
    use(d, "or", "or_and", "or_in", "or_not", "or_not2")
    code(s, LX, 1.45, 12.15, code_h(3, 16), sql_lines("or", navy=(2,)), size=16)
    table(s, LX, 2.6, 12.15, [["WHERE qismi", "Natija", "Nega"],
                              ["`WHERE guruh_id = 1 AND guruh_id = 3`", "**0 qator**",
                               "bitta talaba bir vaqtda ikki guruhda o'qimaydi"],
                              ["`WHERE guruh_id = 1 OR guruh_id = 3`", "8 qator", "KI-25 dagilar + IQ-24 dagilar"],
                              ["`WHERE guruh_id IN (1, 3)`", "8 qator", "xuddi shu, qisqaroq"],
                              ["`WHERE guruh_id <> 2`", "8 qator", "\"SI-25 dan boshqa hammasi\" (yoki `NOT guruh_id = 2`)"]],
          [5.2, 1.6, 5.35], size=16, row_h=0.52, aligns="lll")
    box(s, LX, 5.4, 12.15, 1.1, ["SQL har bir qatorga alohida savol beradi: \"Bu talaba KI-25 dami **yoki** IQ-24 "
                                 "dami?\" Shuning uchun o'zbekchadagi \"va\" bu yerda — **OR**."],
        fill=PALE, border=None, size=17, align="left", margin=0.25)

    # 19 — so'rovnoma 1
    code_poll(d, "So'rovnoma 1",
              "Kerak: MB yoki KT fanidan qarzdorlar (60 dan past). Qaysi so'rov to'g'ri?",
              ["A) `WHERE fan_id = 1 OR fan_id = 2 AND ball < 60`",
               "B) `WHERE fan_id = 1 AND fan_id = 2 AND ball < 60`",
               "C) `WHERE (fan_id = 1 OR fan_id = 2) AND ball < 60`",
               "D) Uchalasi bir xil natija beradi"],
              notes="Javob: C. A — 11 qator (MB'ning hammasi), B — 0 qator, C — 3 qator. Keyin 5-blokni bajaring.")

    # 20 — qavs
    s = d.slide("Qavs muhim: AND OR'dan oldin bajariladi")
    use(d, "qavs_a", "qavs_b", "qavs_c", "qavs_in")
    lbl(s, LX, LBL_Y, "A — qavssiz: 11 qator", w=5.9, color=NAVY)
    code(s, LX, 1.76, 5.9, code_h(2, 13), ["SELECT talaba_id, fan_id, ball FROM baho",
                                           "WHERE fan_id = 1 OR fan_id = 2 AND ball < 60;"], size=13)
    ra = Q["qavs_a"]["rows"]
    wrong = {i for i, r in enumerate(ra) if r[2] >= 60}
    dtable(s, LX, 2.47, Q["qavs_a"]["cols"], ra, [0.95, 0.75, 0.6], size=12, row_h=0.29,
           colors={(i, 2): RED for i in wrong})
    side_notes(s, LX + 2.4, 2.47, 0.29, [f"{FAM[r[0]]} · {FAN_Q[r[1]]}" for r in ra], w=3.4, size=11)
    caption(s, LX, 2.47 + 0.29 * 12 + 0.05, 5.9, "Qizil — 60 va undan yuqori. Karimov MB'dan 86 oldi — u qarzdormi?",
            size=13, color=RED)
    lbl(s, 6.85, LBL_Y, "C — qavs bilan: 3 qator", w=5.9, color=NAVY)
    code(s, 6.85, 1.76, 5.9, code_h(2, 13), ["SELECT talaba_id, fan_id, ball FROM baho",
                                             "WHERE (fan_id = 1 OR fan_id = 2) AND ball < 60;"], size=13)
    dtable(s, 6.85, 2.47, Q["qavs_c"]["cols"], Q["qavs_c"]["rows"], [0.95, 0.75, 0.6], size=12, row_h=0.29)
    side_notes(s, 6.85 + 2.4, 2.47, 0.29, [f"{FAM[r[0]]} · {FAN_Q[r[1]]}" for r in Q["qavs_c"]["rows"]], w=3.4,
               size=11)
    box(s, 6.85, 3.85, 5.9, 2.65, [
        "Matematikadagidek: 2 + 3 × 4 = 14, 20 emas. SQL'da **AND — ko'paytirish, OR — qo'shish**.",
        "A aslida shunday o'qiladi: `fan_id = 1 OR (fan_id = 2 AND ball < 60)` — MB'ning hamma bahosi + KT'dan "
        "qarzdorlar.",
        "B — 0 qator: bitta baho ham MB, ham KT bo'lolmaydi.",
        "**Qoida:** AND va OR aralashsa — qavs. Yoki: `fan_id IN (1, 2) AND ball < 60`."],
        fill=PALE, border=None, size=14, align="left", anchor="top", margin=0.2, space=6)

    # 21 — qavs, ikkinchi misol
    s = d.slide("Yana bir misol: 1-kursdan 2007-yilda tug'ilganlar")
    use(d, "qavs2_a", "qavs2_c")
    i_q2 = tidx(lambda *t: t[5] in (1, 2) and t[3] >= "2007-01-01")
    src_talaba(s, hl=i_q2)
    caption(s, LX, 6.25, 7.1, "1-kurs — KI-25 va SI-25 (guruh_id 1 yoki 2). Kerakli 2 kishi — sariq.")
    lbl(s, RX, LBL_Y, "Qavssiz: 6 qator — xato", w=RW, color=RED)
    code(s, RX, 1.76, RW, code_h(3, 13), ["WHERE guruh_id = 1 OR guruh_id = 2", "  AND tugilgan_sana",
                                          "      >= '2007-01-01'"], size=13)
    text(s, RX, 2.62, RW, 0.75, ["Chiqadi: KI-25 ning hammasi (5 kishi) + Tolipov. Karimov 2006-yilda "
                                 "tug'ilgan — nega chiqdi?"], size=13, color=DARK)
    lbl(s, RX, 3.45, "Qavs bilan: 2 qator — to'g'ri", w=RW, color=NAVY)
    code(s, RX, 3.85, RW, code_h(3, 13), [("WHERE (guruh_id = 1 OR guruh_id = 2)", NAVY), "  AND tugilgan_sana",
                                          "      >= '2007-01-01'"], size=13)
    dtable(s, RX, 4.75, Q["qavs2_c"]["cols"], Q["qavs2_c"]["rows"], [1.5, 1.0, 1.45], size=13, row_h=0.3)
    caption(s, RX, 5.75, RW, "Yoki: `WHERE guruh_id IN (1, 2) AND …`", size=13, color=DARK)

    # ---------------- BETWEEN, LIKE ----------------
    i_bt = bidx(lambda t, f, b, sn: 70 <= b <= 89)
    i_edge = [i for i, b in enumerate(BAHO) if b[2] in (70, 89)]
    title = "4 baho olganlar kerak: 70 dan 89 gacha"
    for st in "AB":
        s = d.slide(title)
        src_baho(s, hl=i_bt, bold={(i, 2) for i in i_edge}, colors={(i, 2): NAVY for i in i_edge})
        caption(s, LX, 6.25, 7.1, "Chegaradagilar: Rahimova 89 (KT) va Yusupova 70 (Oliy mat.) — ular ham 4 baho.")
        y = need(s, "between", widths=[0.95, 0.75, 0.6], size=12, row_h=0.29,
                 notes=[f"{FAM[r[0]]} · {FAN_Q[r[1]]}" for r in Q["between"]["rows"]])
        if st == "A":
            ask(s, y + 0.1, "Oraliq: \"…dan …gacha\". Ikkita shart bilan ham bo'ladi.", h=1.1)
        else:
            use(d, "between", "between_date")
            how(s, y + 0.1, "between", navy=(2,), size=14,
                notes=["= `ball >= 70 AND ball <= 89`. Chegaralar **kiradi**.",
                       ("Sana bilan: `tugilgan_sana BETWEEN '2006-01-01' AND '2006-12-31'` → 5 talaba.",
                        {"color": GRAY, "size": 12})], notes_size=13)

    # 24–25 — LIKE: qidiruv
    i_tol = tidx(lambda *t: t[1] == "Tolipov")
    i_tosh = tidx(lambda *t: t[1] == "Toshmatov")
    i_gul = tidx(lambda *t: t[1] == "G'ulomov")
    title = "Qidiruv: \"Familiyasi To... edi, ismi Sardor\""
    for st in "AB":
        s = d.slide(title, notes="Hikoya: dekanatga qo'ng'iroq — \"Familiyasini to'liq eslay olmayman, To... bilan "
                                 "boshlanardi, ismi Sardor.\" HEMIS'dagi qidiruv ham shunday ishlaydi.")
        src_talaba(s, hl=i_tol, fills={(list(i_tosh)[0]): LIGHT, (list(i_gul)[0]): LIGHT},
                   bold={(list(i_tosh)[0], 1), (list(i_gul)[0], 2), (list(i_tol)[0], 1), (list(i_tol)[0], 2)})
        caption(s, LX, 6.25, 7.1, "To... — 2 kishi, Sardor — 2 kishi (ko'k). Ikkalasi ham — faqat bittasi (sariq).")
        y = need(s, "like", widths=[0.95, 1.2, 1.0, 0.9])
        if st == "A":
            ask(s, y + 0.15, "\"To bilan boshlanadi\" — qanday yoziladi? `%` belgisini eslang.")
        else:
            use(d, "like", "like_to", "like_sardor")
            how(s, y + 0.15, "like", navy=(3,), size=15,
                notes=["`%` — istalgancha belgi (birorta ham bo'lmasligi mumkin).",
                       "`'To%'` — To bilan boshlanadi, keyin nima bo'lsa ham."], notes_size=14)

    # 26 — LIKE shablonlari
    s = d.slide("LIKE shablonlari — bizning jadvalda")
    use(d, "like_ova", "like_mat", "like__o", "like_tel", "like_lower", "ilike")
    table(s, LX, 1.45, 12.15, [["Shablon", "Ma'nosi", "Topadi", "Nechta"],
                               ["`familiya LIKE 'To%'`", "To bilan boshlanadi", "Toshmatov, Tolipov", "2"],
                               ["`familiya LIKE '%ova'`", "-ova bilan tugaydi",
                                "Rahimova, Yusupova, Nurmatova, Sobirova", "4"],
                               ["`familiya LIKE '%mat%'`", "ichida \"mat\" bor", "Toshmatov, Nurmatova", "2"],
                               ["`familiya LIKE '_o%'`", "ikkinchi harfi o (`_` — bitta belgi)",
                                "Toshmatov, Qodirov, Sobirova, Tolipov", "4"],
                               ["`telefon LIKE '+99890%'`", "+99890 bilan boshlanadi", "Karimov, Ergasheva, Tolipov",
                                "3"]],
          [3.55, 3.4, 4.25, 0.95], size=16, row_h=0.52, aligns="lllc")
    box(s, LX, 4.85, 5.9, 1.65, ["Ergasheva `'%ova'` ga tushmadi — familiyasi **-eva** bilan tugaydi. LIKE "
                                 "harfma-harf qaraydi, ma'noni bilmaydi."],
        fill=PALE, border=None, size=16, align="left", margin=0.22)
    box(s, 6.85, 4.85, 5.9, 1.65, ["PostgreSQL'da LIKE katta-kichik harfni farqlaydi: `LIKE 'to%'` → **0 qator**. "
                                   "`ILIKE 'to%'` → 2 qator.", "MySQL'da oddiy LIKE ham farqlamaydi."],
        fill=PALE, border=None, size=16, align="left", margin=0.22, space=4)

    # ---------------- NULL ----------------
    i_nul = tidx(lambda *t: t[4] is None)
    title = "Telefoni yozilmagan talabalar kerak"
    for st in "AB":
        s = d.slide(title)
        src_talaba(s, hl=i_nul, bold={(i, 4) for i in i_nul})
        caption(s, LX, 6.25, 7.1, "Dekanat ikki talabaga qo'ng'iroq qila olmaydi — raqami yo'q.")
        y = need(s, "null", widths=[1.35, 1.2, 0.95])
        if st == "A":
            ask(s, y + 0.15, "Shart: telefon … ? (Ehtiyot bo'ling — keyingi slaydda so'rovnoma.)")
            code_poll(d, "So'rovnoma 2", "2 ta talabaning telefoni yo'q (NULL). Bu so'rov nechta qator qaytaradi?",
                      ["A) 2 ta", "B) 0 ta", "C) 12 ta", "D) Xato beradi"],
                      sql="SELECT * FROM talaba WHERE telefon = NULL;",
                      notes="Javob: B — 0 qator, xato ham bermaydi. pgAdmin'da bajaring (7-blok, null_eq).")
        else:
            use(d, "null", "null_eq", "notnull")
            yy = how(s, y + 0.15, "null", navy=(2,), size=15)
            table(s, RX, yy + 0.12, RW, [["Shart", "Natija"], ["`telefon = NULL`", "0 qator, xato ham yo'q"],
                                         ["`telefon IS NULL`", "2 ta"], ["`telefon IS NOT NULL`", "10 ta"]],
                  [2.5, 2.25], size=13, row_h=0.3, aligns="ll")
            text(s, RX, yy + 1.4, RW, 6.85 - yy - 1.4, ["NULL — \"noma'lum\": 0 ham emas, bo'sh matn ham emas. "
                                                        "Jurnaldagi bo'sh katak: 0 ball bilan \"hali baholanmagan\" — "
                                                        "boshqa-boshqa narsa."], size=13, color=DARK)

    # 30 — NULL tuzog'i
    s = d.slide("NULL tuzog'i: dekani Nazarov B. bo'lmaganlar",
                notes="Avval so'rang: nechta chiqishi kerak? (2). Bajaring: 1 ta. Pauza. \"Iqtisodiyot qani?\"")
    use(d, "dekan_a", "dekan_c")
    lbl(s, LX, LBL_Y, "1. Ma'lumot — fakultet")
    dtable(s, LX, TBL_Y, ("fakultet_id", "nomi", "dekan"), FAKULTET, [1.1, 2.4, 1.5], size=15, row_h=0.42,
           hl={1, 2}, bold={(1, 2)})
    lbl(s, LX, 3.65, "2. Kerakli natija — 2 qator")
    dtable(s, LX, 4.05, Q["dekan_c"]["cols"], Q["dekan_c"]["rows"], [2.4, 1.5], size=15, row_h=0.42)
    caption(s, LX, 5.4, 5.9, "Iqtisodiyotning dekani noma'lum — demak, Nazarov B. emas. Shundaymi?", size=14,
            color=DARK)
    lbl(s, 7.0, LBL_Y, "3. Qanday qilinadi", w=5.75)
    code(s, 7.0, 1.76, 5.75, code_h(3, 14), sql_lines("dekan_a", navy=(2,)), size=14)
    dtable(s, 7.0, 2.75, Q["dekan_a"]["cols"], Q["dekan_a"]["rows"], [2.4, 1.5], size=13, row_h=0.3)
    caption(s, 7.0, 3.38, 5.75, "1 qator! Iqtisodiyot qani?", size=15, color=RED)
    text(s, 7.0, 3.8, 5.75, 0.8, ["`NULL <> 'Nazarov B.'` — \"noma'lum\". WHERE esa faqat \"ha\" bo'lganini "
                                  "o'tkazadi."], size=14)
    code(s, 7.0, 4.6, 5.75, code_h(2, 14), ["WHERE dekan <> 'Nazarov B.'", ("   OR dekan IS NULL;", NAVY)], size=14)
    caption(s, 7.0, 5.25, 5.75, "→ 2 qator, kutganimizdek.", size=15, color=DARK)
    box(s, LX, 5.95, 12.15, 0.6, ["`<>`, `NOT IN`, `NOT LIKE` NULL qatorlarni o'zi tashlab yuboradi. Kerak bo'lsa — "
                                  "`OR … IS NULL`."], fill=PALE, border=None, size=15, align="left", margin=0.22)

    # ---------------- ORDER BY, LIMIT ----------------
    title = "KI-25 jurnali kerak: alifbo tartibida"
    for st in "AB":
        s = d.slide(title)
        src_talaba(s, hl=i_ki25, bold={(i, 1) for i in i_ki25})
        caption(s, LX, 6.25, 7.1, "Jadvalda tartib — kiritilgan tartib: Karimov, Rahimova, Qodirov…")
        y = need(s, "order", widths=[1.6, 1.4], notes=["A", "E", "K", "Q", "R"])
        if st == "A":
            ask(s, y + 0.15, "WHERE'ni bilamiz. Tartib uchun nima qo'shamiz?")
        else:
            use(d, "order", "order2")
            how(s, y + 0.15, "order", navy=(3,), size=15,
                notes=["`ASC` — A dan Z ga (odatiy), `DESC` — teskari.",
                       "ORDER BY yozilmasa, tartib kafolatlanmaydi.",
                       ("`ORDER BY guruh_id, familiya` — avval guruh, guruh ichida alifbo.",
                        {"color": GRAY, "size": 13})], notes_size=14)

    i_mb = bidx(lambda t, f, b, sn: f == 1)
    i_top = {i for i in i_mb if BAHO[i][2] in (95, 92, 90)}
    title = "MB olimpiadasiga eng kuchli 3 talaba kerak"
    for st in "AB":
        s = d.slide(title)
        src_baho(s, hl=i_top, fills={i: LIGHT for i in i_mb})
        caption(s, LX, 6.25, 7.1, "MB — 10 ta baho (ko'k), eng yuqori 3 tasi — sariq.")
        y = need(s, "top3", widths=[0.95, 0.7], notes=[FAM[r[0]] for r in Q["top3"]["rows"]])
        if st == "A":
            ask(s, y + 0.15, "Avval saralash, keyin 3 tasini olish.")
        else:
            use(d, "top3")
            how(s, y + 0.15, "top3", navy=(3, 4), size=15,
                notes=["Avval saralaydi (`DESC` — kattasidan), keyin kesadi (`LIMIT 3`).",
                       "ORDER BY'siz `LIMIT 3` — tasodifiy 3 ta."], notes_size=14)

    # 35 — eng yosh
    s = d.slide("Eng yosh talaba kim?",
                notes="Avval so'rang: ASC mi, DESC mi? Ko'pchilik ASC deydi. Yoshroq = keyinroq tug'ilgan = "
                      "sanasi kattaroq. Ergasheva — 2006-12-14: bugun tug'ilgan kuni.")
    use(d, "young", "old")
    i_young = tidx(lambda *t: t[1] == "Tolipov")
    src_talaba(s, hl=i_young, bold={(i, 3) for i in range(len(TALABA))})
    caption(s, LX, 6.25, 7.1, "Ergasheva Nodira 2006-12-14 da tug'ilgan: 14-dekabr — uning tug'ilgan kuni, 20 yosh.")
    y = need(s, "young", widths=[1.25, 1.05, 1.45])
    lbl(s, RX, y + 0.15, "3. Qanday qilinadi", w=RW)
    text(s, RX, y + 0.5, RW, 0.75, ["Yoshroq — keyinroq tug'ilgan, ya'ni sanasi **kattaroq**. Demak — DESC."],
         size=15)
    code(s, RX, y + 1.3, RW, code_h(4, 15), sql_lines("young", navy=(2, 3)), size=15)
    caption(s, RX, y + 2.55, RW, "Eng kattasi: `ORDER BY tugilgan_sana LIMIT 1` → Yusupova (2004-01-30).",
            size=13, color=DARK, h=0.6)

    # ---------------- AGREGAT ----------------
    title = "MB fani bo'yicha hisobot kerak"
    for st in "AB":
        s = d.slide(title)
        src_baho(s, hl=i_mb)
        caption(s, LX, 6.25, 7.1, "MB — 10 ta baho (sariq). Kerak: nechta, o'rtacha, eng past, eng yuqori.")
        y = need(s, "agg", widths=[1.0, 1.05, 1.15, 1.35])
        if st == "A":
            ask(s, y + 0.15, "10 qator → 1 qator. Sanash, o'rtacha, eng kichik, eng katta.")
        else:
            use(d, "agg", "avg_raw")
            yy = how(s, y + 0.15, "agg", size=13)
            table(s, RX, yy + 0.12, RW, [["Funksiya", "Nima beradi"], ["`COUNT(*)`", "nechta"],
                                         ["`SUM`", "yig'indi"], ["`AVG`", "o'rtacha"],
                                         ["`MIN`, `MAX`", "eng kichik, eng katta"]],
                  [1.7, 3.05], size=13, row_h=0.29, aligns="ll")
            caption(s, RX, yy + 1.62, RW, "ROUND(…, 1) — 1 xona. ROUND'siz: 76.5000000000000000", size=12)

    # 38 — COUNT turlari
    s = d.slide("COUNT nimani sanaydi?")
    use(d, "count", "sum")
    src_talaba(s, hl_cols={4, 5})
    caption(s, LX, 6.25, 7.1, "telefon ustunida 2 ta [null], guruh_id da faqat 3 xil qiymat.")
    y = need(s, "count", widths=[1.35, 1.75, 1.3])
    yy = how(s, y + 0.15, "count", size=14)
    text(s, RX, yy + 0.1, RW, 6.85 - yy - 0.1, [
        "- `COUNT(*)` — hamma qator: 12",
        "- `COUNT(telefon)` — NULL bo'lmaganlar: 10",
        "- `COUNT(DISTINCT …)` — har xillari: 3",
        ("Yig'indi: `SELECT SUM(kredit) FROM fan;` → 17", {"color": GRAY, "size": 13})], size=14, space=2)

    # ---------------- GROUP BY ----------------
    order_g = [t for g in (1, 2, 3) for t in TALABA if t[5] == g]
    bands = {i: (LIGHT if order_g[i][5] != 2 else WHITE) for i in range(len(order_g))}
    gcols = ("talaba_id", "familiya", "ism", "guruh_id")
    title = "Har guruhda nechta talaba bor?"
    for st in "AB":
        s = d.slide(title)
        lbl(s, LX, LBL_Y, "1. Ma'lumot — talaba, guruh_id bo'yicha uyumlarga ajratilgan")
        dtable(s, LX, TBL_Y, gcols, [(t[0], t[1], t[2], t[5]) for t in order_g], [0.95, 1.3, 1.05, 0.9],
               fills=bands, bold={(i, 3) for i in range(12)})
        y0, rh = TBL_Y + 0.34, 0.34
        start = 0
        for g, nm in ((1, "KI-25"), (2, "SI-25"), (3, "IQ-24")):
            n = sum(1 for t in order_g if t[5] == g)
            top, bot = y0 + rh * start, y0 + rh * (start + n)
            line(s, 4.95, top + 0.04, 4.95, bot - 0.04, color=BLUE, width=2)
            text(s, 5.1, top, 2.6, bot - top, [f"{nm} uyumi" + (f" → **{n} ta**" if st == "B" else "")], size=15,
                 anchor="middle", space=0)
            start += n
        y = need(s, "gb_guruh", widths=[1.0, 1.1], size=15, row_h=0.4,
                 notes=["KI-25", "SI-25", "IQ-24"])
        if st == "A":
            ask(s, y + 0.15, "Sanash — COUNT. Lekin har guruhni **alohida** sanash kerak.")
        else:
            use(d, "gb_guruh")
            how(s, y + 0.15, "gb_guruh", navy=(2,), size=14,
                notes=["`GROUP BY` qatorlarni uyumlarga ajratadi, `COUNT` har uyumni alohida sanaydi.",
                       "12 qator → 3 qator: har uyumga bittadan."], notes_size=14)

    # 41–42 — fan bo'yicha
    title = "Qaysi fan eng qiyin? Fanlar bo'yicha o'rtacha"
    piles = [(f, [(b[0], b[2]) for b in BAHO if b[1] == f]) for f in (1, 2, 3)]
    stats = {r[0]: r for r in Q["gb_fan"]["rows"]}
    for st in "AB":
        s = d.slide(title)
        lbl(s, LX, LBL_Y, "1. Ma'lumot — baho, fan_id bo'yicha uyumlar")
        for k, (f, rows) in enumerate(piles):
            x = LX + k * 2.4
            text(s, x, 1.72, 2.2, 0.35, [f"fan_id = {f} · {FAN_Q[f]}"], size=14, bold=True, color=NAVY, space=0)
            dtable(s, x, 2.08, ("talaba_id", "ball"), rows, [1.05, 0.8], size=13, row_h=0.31,
                   fills={i: LIGHT for i in range(len(rows))} if (f == 3 and st == "B") else None)
            if st == "B":
                r = stats[f]
                text(s, x, 2.08 + 0.31 * 11 + 0.05, 2.25, 0.75,
                     [f"**{r[1]} ta**, o'rtacha **{r[2]}**", f"{r[3]} … {r[4]}"], size=13, space=0)
        y = need(s, "gb_fan", size=13, row_h=0.32, widths=[0.75, 0.95, 0.95, 0.95, 1.15])
        if st == "A":
            ask(s, y + 0.15, "O'tgan misoldagi COUNT o'rniga — bir nechta agregat. Tartib — o'rtacha bo'yicha.")
        else:
            use(d, "gb_fan")
            how(s, y + 0.12, "gb_fan", navy=(6,), size=13,
                notes=["Eng qiyini — Oliy matematika (fan_id = 3): o'rtacha 73.4.",
                       ("Fan nomi o'rniga raqam — nomini keyingi darsda JOIN bilan chiqaramiz.",
                        {"color": GRAY, "size": 12})], notes_size=13)

    # 43–44 — reyting
    sorted_b = sorted(BAHO, key=lambda b: (b[0], b[1]))
    bands_t = {i: (LIGHT if sorted_b[i][0] % 2 else WHITE) for i in range(len(sorted_b))}
    title = "Talabalar reytingi: har kimning o'rtacha bali"
    rnotes = [FAM[r[0]] for r in REYTING]
    for st in "AB":
        s = d.slide(title)
        lbl(s, LX, LBL_Y, "1. Ma'lumot — baho, talaba_id bo'yicha uyumlar (har talaba — bir rang)")
        halves(s, LX, TBL_Y, ("talaba_id", "fan_id", "ball"), [(b[0], b[1], b[2]) for b in sorted_b],
               [0.95, 0.75, 0.6], gap=0.6, fills=bands_t)
        caption(s, LX, 6.25, 7.3, "12 talaba — 12 uyum. Karimov, Ergasheva — 3 tadan baho; Qodirov, Abdullayev — bittadan.")
        y = need(s, "reyting", widths=[0.95, 0.9, 0.9], size=13, row_h=0.31, limit=6, notes=rnotes)
        if st == "A":
            ask(s, y + 0.12, "Uyum — har talaba. Ichida — AVG. Kuchlisi tepada.")
        else:
            use(d, "reyting")
            how(s, y + 0.12, "reyting", navy=(4, 5), size=13,
                notes=["ORDER BY'da AS nomi (ortacha) ishlaydi — ORDER BY eng oxirida bajariladi."],
                notes_size=13)

    # 45 — GROUP BY xatosi
    s = d.slide("Ataylab xato: GROUP BY qoidasi",
                notes="Avval chatga so'rang: nima bo'ladi? Keyin bajaring (10-blok, gb_err).")
    use(d, "gb_err")
    code(s, LX, 1.45, 5.6, code_h(3, 16), sql_lines("gb_err", navy=(0,)), size=16)
    code(s, 6.5, 1.45, 6.25, code_h(3, 14), [("ERROR: column \"talaba.familiya\" must", RED),
                                             ("appear in the GROUP BY clause or be used", RED),
                                             ("in an aggregate function", RED)], size=14)
    lbl(s, LX, 2.65, "KI-25 uyumi", w=3.5)
    dtable(s, LX, 3.0, ("guruh_id", "familiya"), [(1, t[1]) for t in TALABA if t[5] == 1], [0.95, 1.4], size=13,
           row_h=0.3, fills={i: LIGHT for i in range(5)})
    line(s, 3.15, 3.9, 4.0, 3.9, color=BLUE, width=1.5, end_arrow=True)
    lbl(s, 4.1, 2.65, "natijada — bitta qator", w=3.5)
    dtable(s, 4.1, 3.0, ("guruh_id", "familiya", "count"), [(1, "???", 5)], [0.95, 1.0, 0.8], size=13, row_h=0.3,
           colors={(0, 1): RED}, bold={(0, 1)})
    text(s, 7.2, 2.7, 5.55, 2.3, ["5 ta familiya bor, natijada KI-25 ga **bitta** qator tegadi: qaysi familiyani "
                                  "yozay? Baza taxmin qilmaydi — xato beradi.",
                                  "Tarjimasi: \"familiya GROUP BY'da bo'lishi yoki agregat ichida ishlatilishi kerak\"."],
         size=16, space=10)
    box(s, LX, 5.05, 12.15, 0.75, ["**Qoida:** SELECT'dagi har bir ustun yo GROUP BY'da turadi, yo agregat ichida "
                                   "(COUNT, SUM, AVG, MIN, MAX)."],
        fill=PALE, border=None, size=18, align="left", margin=0.25)
    caption(s, LX, 5.95, 12.15, "Tuzatish: familiya kerak bo'lsa — guruhlamang (oddiy WHERE). Son kerak bo'lsa — "
                                "familiyani SELECT'dan olib tashlang.", size=15, h=0.6)

    # ---------------- HAVING ----------------
    title = "A'lochilar kerak: o'rtacha bali 90+"
    top3 = {0, 1, 2}
    for st in "AB":
        s = d.slide(title)
        lbl(s, LX, LBL_Y, "1. Ma'lumot — reyting (oldingi so'rov natijasi)")
        dtable(s, LX, TBL_Y, Q["reyting"]["cols"], REYTING, [0.95, 0.9, 0.9], size=13, row_h=0.34, hl=top3,
               bold={(i, 2) for i in top3})
        side_notes(s, LX + 2.85, TBL_Y, 0.34, rnotes, w=2.2, size=13)
        yc = TBL_Y + 0.34 * 4
        line(s, LX, yc, LX + 5.1, yc, color=RED, width=2, dash=True)
        text(s, LX + 5.2, yc - 0.2, 1.9, 0.4, ["90 chegarasi"], size=13, color=RED, space=0)
        caption(s, LX, 6.25, 7.1, "Endi qatorlarni emas, guruhlarni (uyumlarni) tanlaymiz.")
        y = need(s, "alo", widths=[0.95, 0.95], notes=[FAM[r[0]] for r in Q["alo"]["rows"]])
        if st == "A":
            ask(s, y + 0.15, "Shart o'rtacha ballga: `AVG(ball) >= 90`. Uni qayerga yozamiz?")
            poll(d, "So'rovnoma 3", "O'rtacha bali 90 va undan yuqori talabalarni qoldirish uchun shart qayerga "
                                    "yoziladi?",
                 ["A) WHERE", "B) ORDER BY", "C) GROUP BY", "D) HAVING"], HINT,
                 notes="Javob: D. Guruhning o'rtachasi bo'yicha shart — HAVING.")
        else:
            use(d, "alo")
            how(s, y + 0.15, "alo", navy=(4,), size=14,
                notes=["`HAVING` — guruhlardan tanlaydi, GROUP BY'dan keyin.",
                       ("HAVING'da `ortacha` nomi ishlamaydi — `AVG(ball)` ning o'zi.", {"color": GRAY})],
                notes_size=13)

    # 49 — WHERE yoki HAVING
    s = d.slide("WHERE yoki HAVING? Karimov misoli",
                notes="Karimov: MB 86, KT 74, Oliy mat. 94 → o'rtacha 84.7. WHERE ro'yxatiga tushadi (94 bor), "
                      "HAVING ro'yxatiga — yo'q. O'xshatish: chirigan olmani savatga solmaysiz — WHERE (har olmaga "
                      "qaraysiz). Savatlarni tortib, og'irini olasiz — HAVING (savatga qaraysiz).")
    use(d, "alo_where", "alo_err")
    lbl(s, LX, LBL_Y, "WHERE — har bir bahoga qaraydi", w=5.9, color=NAVY)
    code(s, LX, 1.76, 5.9, code_h(4, 14), sql_lines("alo_where", navy=(2,)), size=14)
    dtable(s, LX, 2.95, ("talaba_id",), Q["alo_where"]["rows"], [1.1], size=13, row_h=0.31, hl={0})
    side_notes(s, LX + 1.2, 2.95, 0.31, ["Karimov — Oliy mat. 94", "Rahimova", "Ergasheva", "Sobirova"], w=3.5, size=13)
    caption(s, LX, 4.5, 5.9, "\"Kamida bitta bahosi 90+\" — 4 kishi.", size=14, color=DARK)
    lbl(s, 6.85, LBL_Y, "HAVING — o'rtachaga qaraydi", w=5.9, color=NAVY)
    code(s, 6.85, 1.76, 5.9, code_h(4, 14), ["SELECT talaba_id, …", "FROM baho", "GROUP BY talaba_id",
                                             ("HAVING AVG(ball) >= 90;", NAVY)], size=14)
    dtable(s, 6.85, 2.95, ("talaba_id", "ortacha"), Q["alo"]["rows"], [1.1, 0.95], size=13, row_h=0.31)
    side_notes(s, 6.85 + 2.15, 2.95, 0.31, ["Ergasheva", "Sobirova", "Rahimova"], w=2.5, size=13)
    caption(s, 6.85, 4.2, 5.9, "Karimov yo'q: o'rtachasi 84.7 (86, 74, 94).", size=14, color=DARK)
    table(s, LX, 4.95, 7.3, [["", "WHERE", "HAVING"], ["Nimani tanlaydi", "qatorlarni", "guruhlarni"],
                             ["Qachon", "guruhlashdan oldin", "guruhlashdan keyin"],
                             ["COUNT, AVG ichida", "bo'lmaydi", "bo'ladi"]],
          [2.3, 2.5, 2.5], size=14, row_h=0.39, aligns="lll", bold_first_col=True)
    code(s, 8.2, 4.95, 4.55, code_h(3, 13), ["WHERE AVG(ball) >= 90   -- xato", ("ERROR: aggregate functions", RED),
                                             ("are not allowed in WHERE", RED)], size=13)

    # 50 — HAVING, yana 2 misol
    s = d.slide("Yana HAVING: imtihonlar va guruhlar")
    use(d, "cnt3", "guruh4")
    lbl(s, LX, LBL_Y, "a) Uchala imtihonni topshirganlar kerak", w=5.9, color=NAVY)
    text(s, LX, 1.75, 5.9, 0.4, ["Ma'lumot — har talabaning baholari soni (43-slayddagi uyumlar):"], size=13,
         color=GRAY, space=0)
    cnt = [(i, sum(1 for b in BAHO if b[0] == i)) for i in range(1, 13)]
    table(s, LX, 2.15, 5.9, [["talaba_id"] + [str(c[0]) for c in cnt], ["baholar"] + [str(c[1]) for c in cnt]],
          [1.3] + [0.38] * 12, size=12, row_h=0.32, aligns="l" + "c" * 12)
    code(s, LX, 2.95, 5.9, code_h(5, 14), sql_lines("cnt3", navy=(3,)), size=14)
    dtable(s, LX, 4.4, Q["cnt3"]["cols"], Q["cnt3"]["rows"], [1.05, 0.95], size=13, row_h=0.31)
    side_notes(s, LX + 2.1, 4.4, 0.31, ["Karimov", "Ergasheva"], w=2.5, size=13)
    lbl(s, 6.85, LBL_Y, "b) 4 va undan ko'p talabali guruhlar kerak", w=5.9, color=NAVY)
    text(s, 6.85, 1.75, 5.9, 0.4, ["Ma'lumot — guruhlardagi talabalar soni (39-slayd):"], size=13, color=GRAY,
         space=0)
    table(s, 6.85, 2.15, 5.9, [["guruh_id", "1", "2", "3"], ["talabalar", "5", "4", "3"]], [1.3, 1.5, 1.5, 1.6],
          size=12, row_h=0.32, aligns="lccc")
    code(s, 6.85, 2.95, 5.9, code_h(5, 14), sql_lines("guruh4", navy=(3,)), size=14)
    dtable(s, 6.85, 4.4, Q["guruh4"]["cols"], Q["guruh4"]["rows"], [1.0, 1.1], size=13, row_h=0.31)
    side_notes(s, 6.85 + 2.2, 4.4, 0.31, ["KI-25", "SI-25"], w=2.5, size=13)
    box(s, LX, 5.6, 12.15, 0.9, ["HAVING'da istalgan agregat: `COUNT(*) = 3`, `AVG(ball) >= 90`, "
                                 "`MIN(ball) >= 60` (qarzi yo'qlar)…"],
        fill=PALE, border=None, size=16, align="left", margin=0.25)

    # ---------------- Hammasi bitta so'rovda ----------------
    i_mbkt = bidx(lambda t, f, b, sn: f in (1, 2))
    title = "IT Park amaliyotiga: MB va KT o'rtachasi 85+"
    s = d.slide(title)
    src_baho(s, hl=i_mbkt)
    caption(s, LX, 6.25, 7.1, "MB va KT — 16 ta baho (sariq). Oliy matematika hisobga olinmaydi.")
    y = need(s, "all", widths=[0.95, 0.95], notes=[FAM[r[0]] for r in Q["all"]["rows"]])
    ask(s, y + 0.15, "Kuchlisidan boshlab. Bugungi hamma band kerak bo'ladi: WHERE, GROUP BY, HAVING, ORDER BY.",
        h=1.6)
    s = d.slide(title, notes="Jadvaldagi raqamlarni yuqoridan pastga o'qing: baza so'rovni FROM'dan boshlaydi, "
                             "SELECT — beshinchi. Karimov MB+KT bo'yicha 80.0 — o'tmadi.")
    use(d, "all", "all_where", "alias_err")
    stages = [("FROM baho", "24 qator"), ("WHERE fan_id IN (1, 2)", "16 qator"), ("GROUP BY talaba_id", "12 uyum"),
              ("HAVING AVG(ball) >= 85", "4 uyum"), ("SELECT talaba_id, ortacha", "4 qator"),
              ("ORDER BY ortacha DESC", "tartiblangan")]
    bw_, g_ = 1.9, 0.15
    for k, (a, b) in enumerate(stages):
        x = LX + k * (bw_ + g_)
        box(s, x, 1.45, bw_, 0.95, [f"`{a}`", f"**{b}**"], fill=PALE if k % 2 == 0 else WHITE, border=BLUE, size=12,
            margin=0.08, space=2)
        if k < len(stages) - 1:
            line(s, x + bw_, 1.92, x + bw_ + g_, 1.92, color=BLUE, width=1.5, end_arrow=True)
    table(s, LX, 2.7, 7.3, [["Bajariladi", "Yoziladi"],
                            ["5", "`SELECT talaba_id,`"], ["", "`       ROUND(AVG(ball), 1) AS ortacha`"],
                            ["1", "`FROM baho`"], ["2", "`WHERE fan_id IN (1, 2)`"], ["3", "`GROUP BY talaba_id`"],
                            ["4", "`HAVING AVG(ball) >= 85`"], ["6", "`ORDER BY ortacha DESC;`"]],
          [1.35, 5.95], size=15, row_h=0.43, aligns="cl")
    lbl(s, 8.25, 2.7, "Natija", w=4.5)
    dtable(s, 8.25, 3.08, Q["all"]["cols"], Q["all"]["rows"], [1.0, 1.0], size=14, row_h=0.36)
    side_notes(s, 8.25 + 2.1, 3.08, 0.36, [FAM[r[0]] for r in Q["all"]["rows"]], w=2.4, size=13)
    text(s, 8.25, 5.0, 4.5, 1.55, ["Karimov — 80.0, o'tmadi: Oliy matematikadagi 94 ni WHERE oldinroq chiqarib "
                                   "tashladi.",
                                   "HAVING'da `ortacha` deb yozsangiz: `column \"ortacha\" does not exist`."],
         size=13, space=6)

    # ---------------- Yakun ----------------
    s = d.slide("Tipik xatolar")
    table(s, LX, 1.4, 12.15, [["Xato", "Nima bo'ladi", "To'g'risi"],
                              ["`telefon = NULL`", "0 qator, xato ham yo'q", "`telefon IS NULL`"],
                              ["`'G'ulomov'`", "syntax error at or near \"ulomov\"", "`'G''ulomov'`"],
                              ["`familiya = \"Karimov\"`", "column \"Karimov\" does not exist",
                               "`'Karimov'` — bittalik qo'shtirnoq"],
                              ["`guruh_id = 1 AND guruh_id = 3`", "0 qator", "`OR` yoki `IN (1, 3)`"],
                              ["`fan_id = 1 OR fan_id = 2 AND ball < 60`", "AND avval bajariladi — 11 qator",
                               "`(… OR …) AND …` yoki `IN`"],
                              ["`dekan <> 'Nazarov B.'`", "NULL qatorlar tushib qoladi", "`… OR dekan IS NULL`"],
                              ["SELECT'da GROUP BY'da yo'q ustun", "must appear in the GROUP BY clause",
                               "GROUP BY'ga qo'shing yoki olib tashlang"],
                              ["`WHERE AVG(ball) >= 90`", "aggregate functions are not allowed in WHERE",
                               "`HAVING AVG(ball) >= 90`"],
                              ["`HAVING ortacha >= 85`", "column \"ortacha\" does not exist", "`HAVING AVG(ball) >= 85`"],
                              ["`familiya LIKE 'to%'`", "0 qator (PostgreSQL)", "`'To%'` yoki `ILIKE`"]],
          [4.25, 4.35, 3.55], size=13, row_h=0.47, aligns="lll")

    poll(d, "So'rovnoma 4 · test uslubida", "SELECT so'rovida bandlar qaysi tartibda yoziladi?",
         ["A) SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY", "B) SELECT, WHERE, FROM, ORDER BY, GROUP BY",
          "C) FROM, WHERE, SELECT, GROUP BY, ORDER BY", "D) SELECT, FROM, GROUP BY, WHERE, HAVING, ORDER BY"], HINT,
         notes="Javob: A. Bajarilish tartibi boshqa (FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY), "
               "lekin savol yozilish tartibi haqida.")

    s = d.slide("Xulosa va uyga vazifa")
    text(s, LX, 1.45, 5.9, 4.1, [
        "# Avval **ma'lumotga** qarang, keyin **natijani** tasavvur qiling, oxirida **yozing**.",
        "# **WHERE** — qatorlar. AND va OR aralashsa — qavs. NULL — faqat **IS NULL**.",
        "# COUNT, SUM, AVG, MIN, MAX — ko'p qatordan bitta javob. **GROUP BY** — har uyumga bittadan.",
        "# **WHERE** qatorlarni, **HAVING** guruhlarni tanlaydi."], size=17, space=12)
    box(s, 6.8, 1.45, 5.95, 4.1, ["**Uyga**", "",
                                  "1. O'z variantingiz jadvallarida (`familiya_db`, Universitet emas) "
                                  "**10 ta so'rov**. Ro'yxat — LMS'da.",
                                  "Har biri ustida savol: `-- Savol: …`", "",
                                  "2. `familiya_3amaliy.sql` + 4 ta skrinshot.", "",
                                  "3. Xohlasangiz: LeetCode SQL 50 — 1757, 584, 620, 1729, 596, 2356 "
                                  "(\"Accepted\" skrinshoti)."],
        fill=PALE, border=None, size=16, align="left", anchor="top", margin=0.25, space=0)
    box(s, LX, 5.75, 12.15, 0.8, ["**Keyingi amaliyot — 15.12, 14:10: JOIN.** `talaba_id = 7` o'rniga — "
                                  "Ergasheva Nodira, `fan_id = 3` o'rniga — Oliy matematika."],
        fill=WHITE, border=BLUE, size=17, align="left", margin=0.25)
    return d


# ======================================================================
# namoyish.sql va tekshiruv
# ======================================================================
def result_comment(qq):
    if qq["error"]:
        return [f"-- ERROR: {qq['error']}"]
    rows = qq["rows"]
    if not rows:
        return ["-- 0 qator"]
    cells = [[fmt(v) for v in r] for r in rows]
    w = [max(len(c[i]) for c in cells) for i in range(len(cells[0]))]
    lines = [" | ".join(c[i].ljust(w[i]) for i in range(len(c))).rstrip() for c in cells]
    out = [f"-- {len(rows)} qator:"] if len(rows) > 1 else []
    shown = lines if len(lines) <= 6 else lines[:4] + ["…"]
    return out + ["--   " + ln for ln in shown]


def write_sql(path):
    L = ["-- MB 3-amaliy, 2-versiya · namoyish skripti (PostgreSQL 19, pgAdmin 4 → Query Tool)",
         "-- \"Universitet\" bazasi — 2-amaliydagi 5 ta jadval (fakultet, guruh, talaba, fan, baho), to'ldirilgan:",
         "-- 3 fakultet, 3 guruh, 12 talaba, 3 fan, 24 ta baho. Ismlar o'ylab topilgan.",
         "--",
         "-- Qanday ishlatiladi:",
         "--   * har so'rovni ALOHIDA bajaring: so'rovni sichqoncha bilan belgilang → F5;",
         "--   * bir nechta SELECT'ni birdan bajarsangiz, pgAdmin faqat oxirgisining natijasini ko'rsatadi;",
         "--   * \"XATO\" deb yozilgan so'rovlar ataylab xato beradi — bu darsning bir qismi.",
         "-- Natija har so'rov ostida izohda, (sl. N) — slayd raqami (2-versiya/slaydlar.pdf).",
         "-- Fayl make_slides_3amaliy_v2.py dan yasalgan; hamma so'rov PGlite (PostgreSQL 19.0) da tekshirilgan.",
         "",
         "-- =====================================================================",
         "-- 0. Baza — alohida. 2-amaliydagi karimov_univer ga tegmaymiz",
         "-- (u yerda o'tgan darsda o'chirilgan-o'zgartirilgan ma'lumot qolgan).",
         "-- pgAdmin: Databases → o'ng tugma → Create → Database → karimov_univer2 → Save.",
         "-- karimov_univer2 ni tanlab → Tools → Query Tool.",
         "-- =====================================================================",
         "",
         "-- =====================================================================",
         "-- 1-blok. Jadvallar va ma'lumot — chatga tashlanadi (sl. 2)",
         "-- =====================================================================",
         setup_sql().rstrip(),
         "-- Messages: INSERT 0 24 (oxirgi buyruq)",
         ""]
    qq = Q["check"]
    L += [f"-- {qq['comment']} (sl. {', '.join(map(str, USED.get('check', [])))})", qq["sql"]]
    L += result_comment(qq) + ["", ""]
    for title, keys in BLOCKS:
        sl = sorted({n for k in keys for n in USED.get(k, [])})
        rng = f" (sl. {sl[0]}–{sl[-1]})" if len(sl) > 1 else (f" (sl. {sl[0]})" if sl else "")
        L += ["-- =====================================================================",
              f"-- {title}{rng}",
              "-- ====================================================================="]
        for k in keys:
            qq = Q[k]
            where = USED.get(k)
            L.append(f"-- {qq['comment']}" + (f" (sl. {', '.join(map(str, sorted(set(where))))})" if where else ""))
            L.append(qq["sql"])
            L += result_comment(qq)
            L.append("")
        L.append("")
    L += ["-- =====================================================================",
          "-- B reja: biror narsa chalkashib ketsa — o'chirib, 1-blokdan qaytadan",
          "-- DROP TABLE IF EXISTS baho, talaba, fan, guruh, fakultet;",
          "-- ====================================================================="]
    path.write_text("\n".join(L) + "\n", encoding="utf-8")
    return path


def write_checks(path):
    spec = {"setup": setup_sql(), "queries": [{"key": k, **{kk: v for kk, v in qq.items() if kk != "comment"}}
                                              for k, qq in Q.items()]}
    for qq in spec["queries"]:
        if qq["rows"] is not None:
            qq["rows"] = [[None if v is None else str(v) for v in r] for r in qq["rows"]]
            qq["cols"] = list(qq["cols"])
    Path(path).write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    return path


if __name__ == "__main__":
    d = build()
    OUT.mkdir(parents=True, exist_ok=True)
    unused = [k for k in Q if k not in USED]
    if unused:
        print("slaydda ishlatilmagan so'rovlar:", unused)
    if "--checks" in sys.argv:
        print("checks", write_checks(sys.argv[sys.argv.index("--checks") + 1]))
    print("sql", write_sql(OUT / "namoyish.sql"))
    p = d.save(OUT / "slaydlar.pptx")
    if "--no-pdf" not in sys.argv:
        export_pdf(p, p.with_suffix(".pdf"))
    for i, sl in enumerate(d.prs.slides, 1):
        ttl = next((sh.text_frame.text for sh in sl.shapes if sh.has_text_frame and sh.text_frame.text.strip()), "")
        print(f"{i:2d}  {ttl[:90]}")
    print("ok", p, d.n, "slayd")
