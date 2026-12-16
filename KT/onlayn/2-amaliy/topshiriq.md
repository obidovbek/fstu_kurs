# 2-amaliy mashg'ulot topshirig'i (2-versiya)

**Mavzu:** IP manzil, mask va gateway: router bilan tarmoqlarni ulash va tarmoqni qutilarga bo'lish
**Muddat:** dushanba, 21-dekabr 2026, 23:59
**Baho:** 100 ball

Topshiriq uch qismdan iborat. Har bir qism darsdagi darajalardan biriga to'g'ri keladi. Avval 1-qismni bajaring: u ishlamasa, keyingilari ham ishlamaydi.

**N** — jurnaldagi tartib raqamingiz. Masalan, N = 7 bo'lsa, quyidagi hamma manzillarda N o'rniga 7 yoziladi.

---

## 1-qism (1–2-daraja): ikki tarmoq, bitta router — 30 ball

**Tarmoqlar:** chap tomonda `10.N.1.0`, o'ng tomonda `10.N.2.0`, mask hamma joyda `255.255.255.0`.

1. Packet Tracer'da quring: router **2911**, ikkita switch **2960**, to'rtta **PC**. Hamma kabel **Copper Straight-Through** bo'ladi.
   - Router G0/0 → SW1 G0/1, Router G0/1 → SW2 G0/1.
   - Familiya-1 va Familiya-2 → SW1 (Fa0/1, Fa0/2); Familiya-3 va Familiya-4 → SW2 (Fa0/1, Fa0/2).
2. Qurilmalarga familiyangiz bilan nom bering (Config → Display Name): `Familiya-R1`, `Familiya-SW1`, `Familiya-SW2`, `Familiya-1` … `Familiya-4`.
3. Quyidagi jadvalni o'z N'ingiz bilan to'ldiring, keyin xuddi shu manzillarni Packet Tracer'da kiriting.

| Qurilma | IP manzil | Mask | Gateway |
|---|---|---|---|
| Router G0/0 | 10.N.1.1 | 255.255.255.0 | — |
| Router G0/1 | 10.N.2.1 | 255.255.255.0 | — |
| Familiya-1 | 10.N.1.10 | 255.255.255.0 | ? |
| Familiya-2 | 10.N.1.11 | 255.255.255.0 | ? |
| Familiya-3 | ? | 255.255.255.0 | ? |
| Familiya-4 | ? | 255.255.255.0 | ? |

4. Routerni sozlash (CLI):

   ```
   enable
   configure terminal
   interface g0/0
    ip address 10.N.1.1 255.255.255.0
    no shutdown
   interface g0/1
    ip address 10.N.2.1 255.255.255.0
    no shutdown
   end
   ```

5. Tekshiring: Familiya-1 → Command Prompt → `ping` Familiya-4 ning manziliga. Javob **Reply** bo'lishi kerak.
6. Saqlang: `Familiya_2-amaliy_1.pkt`.

## 2-qism (3–4-daraja): bitta 192.168.N da ikki tarmoq — 40 ball

Tarmoq `192.168.N.0`. Mask N'ning **oxirgi raqamiga** qarab tanlanadi: N = 17 bo'lsa 7-qator, N = 20 bo'lsa 0-qator, N = 3 bo'lsa 3-qator.

| N ning oxirgi raqami | Mask |
|---|---|
| 0, 6 | 255.255.255.192 |
| 1, 4, 9 | 255.255.255.224 |
| 2, 5, 8 | 255.255.255.240 |
| 3, 7 | 255.255.255.248 |

1. **Quti hajmini toping:** 256 − mask'ning oxirgi soni.
2. Chap tarmoqqa **1-quti**, o'ng tarmoqqa **2-quti** beriladi. Jadvalni to'ldiring:

| | Quti (dan … gacha) | Tarmoq nomi | Router (gateway) | PC-1 | PC-2 | Broadcast |
|---|---|---|---|---|---|---|
| 1-tarmoq (chap) | | | | | | |
| 2-tarmoq (o'ng) | | | | | | |

Qoidalar:
- tarmoq nomi — qutining birinchi soni;
- broadcast — qutining oxirgi soni;
- router — qutining birinchi bo'sh manzili;
- PC-1 — routerdan keyingi manzil;
- PC-2 — qutining oxirgi bo'sh manzili (broadcast'dan bitta oldingi).

Jadval tagiga prefiksni ham yozing (masalan `/28`).

**Namuna (N = 13, oxirgi raqam 3, mask 255.255.255.248, quti 8):**

| | Quti | Tarmoq nomi | Router | PC-1 | PC-2 | Broadcast |
|---|---|---|---|---|---|---|
| 1-tarmoq | 0 … 7 | 192.168.13.0 | 192.168.13.1 | 192.168.13.2 | 192.168.13.6 | 192.168.13.7 |
| 2-tarmoq | 8 … 15 | 192.168.13.8 | 192.168.13.9 | 192.168.13.10 | 192.168.13.14 | 192.168.13.15 |

3. `Familiya_2-amaliy_1.pkt` dan nusxa oling va `Familiya_2-amaliy_2.pkt` deb saqlang. Manzillarni o'zgartiring:
   - routerda G0/0 ga 1-tarmoq routeri, G0/1 ga 2-tarmoq routeri beriladi, mask — variantingizdagi;
   - Familiya-1 va Familiya-2 ga 1-tarmoqning PC-1 va PC-2 manzillari, Familiya-3 va Familiya-4 ga 2-tarmoqniki;
   - mask'ni **qo'lda yozing**, chunki Packet Tracer o'zi 255.255.255.0 qo'yadi;
   - gateway — o'z tarmog'idagi router.
4. Tekshiring: Familiya-1 dan Familiya-4 ga `ping`.

## 3-qism (5–6-daraja): fakultet binosi, VLSM — 30 ball

Bu qism faqat jadvaldan iborat, Packet Tracer shart emas.

Tarmoq `172.16.N.0/24`. Uchta xonadagi kompyuterlar soni N'ning **oxirgi raqamiga** qarab olinadi:

| N ning oxirgi raqami | A xona | B xona | C xona |
|---|---|---|---|
| 0 | 100 | 50 | 20 |
| 1 | 60 | 25 | 12 |
| 2 | 45 | 12 | 5 |
| 3 | 100 | 55 | 40 |
| 4 | 55 | 28 | 5 |
| 5 | 90 | 50 | 12 |
| 6 | 25 | 20 | 10 |
| 7 | 70 | 26 | 13 |
| 8 | 50 | 40 | 20 |
| 9 | 120 | 10 | 5 |

Darsdagi uch qoida:
1. **Kattasidan** boshlang: A, keyin B, keyin C.
2. Kerak = kompyuterlar + 3 (router, tarmoq nomi, broadcast). Shuning uchun **eng kichik mos** qutini oling: 4, 8, 16, 32, 64, 128.
3. **Ketma-ket** bering: har bir keyingi xona oldingisi tugagan joydan boshlanadi.

| Xona | Kompyuter | Kerak | Quti | Mask (prefiks) | Tarmoq nomi | Router (gateway) | Broadcast |
|---|---|---|---|---|---|---|---|
| A | | | | | | | |
| B | | | | | | | |
| C | | | | | | | |

Namuna darsning 7-misolida bor (192.168.20.0/24: 50, 25, 10).

---

## Nima topshiriladi (LMS)

1. `Familiya_2-amaliy_1.pkt` va `Familiya_2-amaliy_2.pkt`.
2. To'ldirilgan jadvallar: 1, 2 va 3-qism. Daftarga qo'lda yozib rasmga olsangiz ham bo'ladi, Word yoki Excel'da qilsangiz ham.
3. Ikkita skrinshot: 1-qismdagi va 2-qismdagi `ping` natijasi (Familiya-1 → Familiya-4). Skrinshotda topologiya va nomlar ham ko'rinib tursin.

Fayllarni alohida-alohida yoki bitta ZIP qilib yuklasangiz bo'ladi.

## Baholash

| Mezon | Ball |
|---|---|
| 1-qism: topologiya, kabellar, nomlarda familiya | 10 |
| 1-qism: IP, mask, gateway jadvalga mos (.pkt faylda) | 10 |
| 1-qism: ping Familiya-1 → Familiya-4 ishlaydi (skrinshot) | 10 |
| 2-qism: quti hajmi, prefiks, tarmoq nomi va broadcast to'g'ri | 20 |
| 2-qism: router va PC manzillari jadvalga mos, ping ishlaydi | 20 |
| 3-qism: qutilar va mask'lar to'g'ri | 15 |
| 3-qism: tarmoq nomi, router, broadcast to'g'ri, ketma-ket berilgan | 15 |
| **Jami** | **100** |

## Muhim

- Manzillarda N — o'zingizning jurnal raqamingiz bo'lsin. Boshqa N bilan bajarilgan ish baholanmaydi.
- Ikki talaba aynan bir xil `.pkt` fayl yoki skrinshot topshirsa, ikkalasi ham 0 ball oladi.

## Ko'p uchraydigan xatolar

- **Router porti qizil.** `no shutdown` yozilmagan (yoki Config'da Port Status: On belgilanmagan).
- **O'z tarmog'iga ping o'tadi, boshqasiga o'tmaydi.** Gateway bo'sh yoki boshqa tarmoqdagi router yozilgan.
- **2-qismda umuman ping o'tmaydi.** Mask 255.255.255.0 bo'lib qolgan. Uni har bir kompyuterda va routerda qo'lda o'zgartiring.
- **Router "overlaps" deb xato beradi.** Ikkala port bitta qutiga tushib qolgan. 2-tarmoq 2-qutidan boshlanishi kerak.
- **Kompyuterga manzil bermayapti.** Unga qutining birinchi (tarmoq nomi) yoki oxirgi (broadcast) manzili berilgan.
- **3-qismda qutilar ustma-ust tushgan.** Kichigidan boshlangan. Kattasidan boshlang: shunda har bir quti o'z o'lchamiga karrali sondan boshlanadi.
- **Birinchi ping "Request timed out".** Bu normal holat: kompyuter avval qo'shnisining MAC manzilini so'raydi. Ping'ni yana bir marta qiling.
