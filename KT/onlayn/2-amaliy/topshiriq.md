# 2-amaliy mashg'ulot topshirig'i

**Mavzu:** IP manzillash, tarmoqni bo'lish (VLSM) va router bilan tarmoqlarni ulash
**Muddat:** dushanba, 14-dekabr 2026, 23:59
**Baho:** 100 ball

## Variant

**N** — jurnaldagi tartib raqamingiz. Tarmog'ingiz: **192.168.N.0/24**. Masalan, N = 7 bo'lsa — 192.168.7.0/24.

Har LAN'dagi kompyuterlar soni N ning **oxirgi raqamiga** qarab olinadi: N = 17 → 7-qator, N = 20 → 0-qator, N = 3 → 3-qator.

| N ning oxirgi raqami | LAN-A | LAN-B | LAN-C |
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

## 1-qism. Hisob

1. Har LAN uchun blok tanlang: kompyuterlar va router (+1) sig'adigan **eng kichik** blok. Darsdagi jadval:

   | Prefiks | Maska | Blok (manzillar) | Hostlar |
   |---|---|---|---|
   | /25 | 255.255.255.128 | 128 | 126 |
   | /26 | 255.255.255.192 | 64 | 62 |
   | /27 | 255.255.255.224 | 32 | 30 |
   | /28 | 255.255.255.240 | 16 | 14 |
   | /29 | 255.255.255.248 | 8 | 6 |

2. Manzillarni 192.168.N.0 dan boshlab **ketma-ket** bering: avval LAN-A, keyin LAN-B, keyin LAN-C. Har keyingi LAN oldingisi tugagan joydan boshlanadi.
3. Jadvalni to'ldiring:

| LAN | Kompyuterlar | Prefiks | Maska | Tarmoq manzili | Router manzili (birinchi host) | Oxirgi host | Broadcast |
|---|---|---|---|---|---|---|---|
| A | | | | | | | |
| B | | | | | | | |
| C | | | | | | | |

Jadvalni daftarga qo'lda yozib rasmga olsangiz ham, Word yoki Excel'da qilsangiz ham bo'ladi.

## 2-qism. Packet Tracer

1. Qurilmalar: router **2911**, 3 ta switch **2960**, 6 ta **PC**.
2. Nomlar (Config → Display Name): router — `Familiya-R1`, switch'lar — `Familiya-SW1`, `-SW2`, `-SW3`, kompyuterlar — `Familiya-1` … `Familiya-6`. Routerda Config → Settings → **Hostname** ni ham o'zgartiring.
3. Ulanish — hammasi **Copper Straight-Through**:

   | LAN | Router porti | Switch | Kompyuterlar |
   |---|---|---|---|
   | A | GigabitEthernet0/0 | SW1 Gig0/1 | Familiya-1, Familiya-2 → SW1 Fa0/1, Fa0/2 |
   | B | GigabitEthernet0/1 | SW2 Gig0/1 | Familiya-3, Familiya-4 → SW2 Fa0/1, Fa0/2 |
   | C | GigabitEthernet0/2 | SW3 Gig0/1 | Familiya-5, Familiya-6 → SW3 Fa0/1, Fa0/2 |

4. Router: Config → har bir interfeys → **Port Status: On**, IP — shu LAN'ning **birinchi host** manzili, maska — jadvaldan.
5. Kompyuterlar: Desktop → IP Configuration → Static. IP — shu LAN'ning 2- va 3-host manzili. Maska — jadvaldan, **qo'lda yozing** (Packet Tracer o'zi 255.255.255.0 qo'yadi, u noto'g'ri). Default Gateway — routerning **shu LAN'dagi** manzili.
6. Tekshiring: Familiya-1 → Command Prompt → `ping <Familiya-6 IP>` va `tracert <Familiya-6 IP>`. Router → CLI → `enable` → `show ip interface brief`.
7. Faylni saqlang: `Familiya_2-amaliy.pkt`.

## Nima topshiriladi (LMS)

1. Hisob jadvali (rasm, PDF yoki Excel).
2. `Familiya_2-amaliy.pkt` fayli.
3. 3 ta skrinshot:
   - butun topologiya, hamma nomlar ko'rinib tursin;
   - Familiya-1 dagi `ping` va `tracert` natijasi (Familiya-6 ga);
   - routerdagi `show ip interface brief` natijasi.

Fayllarni alohida yoki bitta ZIP arxivda yuklashingiz mumkin.

## Baholash

| Mezon | Ball |
|---|---|
| Hisob jadvali: prefiks va maskalar to'g'ri | 15 |
| Hisob jadvali: tarmoq, router, oxirgi host, broadcast manzillari to'g'ri | 15 |
| Topologiya: router, 3 switch, 6 PC, kabellar, nomlarda familiya | 15 |
| Router interfeyslari jadvalga mos (`show ip interface brief`) | 20 |
| Kompyuterlar: IP, maska, gateway jadvalga mos (.pkt faylda) | 15 |
| `ping` va `tracert` boshqa LAN'ga muvaffaqiyatli (skrinshot) | 20 |
| **Jami** | **100** |

## Muhim

- Tarmoq manzilida N — o'z jurnal raqamingiz bo'lsin. Boshqa N bilan bajarilgan ish baholanmaydi.
- Bir xil .pkt fayl yoki skrinshot topshirgan ikki talabaning ikkalasi ham 0 oladi.
- AI yozgan matn-hisobot va chizilgan sxema qabul qilinmaydi — faqat jadval, .pkt va o'z kompyuteringizdagi skrinshot.

## Ko'p uchraydigan xatolar

- **Router porti qizil** — Port Status: On belgilanmagan.
- **O'z LAN'iga ping bor, boshqasiga yo'q** — Default Gateway bo'sh yoki boshqa LAN'niki yozilgan.
- **Hech qayerga ping yo'q** — maska 255.255.255.0 bo'lib qolgan yoki IP boshqa LAN'dan.
- **Blok noto'g'ri joydan boshlangan** — /27 blok faqat 0, 32, 64, 96, 128 … dan, /26 — 0, 64, 128, 192 dan, /28 — 16 ga karrali sondan boshlanadi. Kattasidan boshlasangiz, bu xato chiqmaydi.
- **Birinchi ping "Request timed out"** — normal, kompyuter avval MAC manzilni so'raydi. Yana bir marta ping qiling.
