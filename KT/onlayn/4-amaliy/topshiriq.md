# 4-amaliy topshirig'i: VLAN va VLAN'lar orasida marshrutlash

LMS: 13-hafta, 16.12 dagi onlayn 4-amaliy darsi bo'yicha (topshiriq hali joylanmagan).

**Mavzu:** VLAN, trunk va VLAN'lar orasida marshrutlash (router-on-a-stick)
**Muddat:** juma, 18-dekabr 2026, 23:59
**Baho:** 100 ball

Darsdagi tarmoqni o'zingiz qurasiz va unga uchinchi bo'lim — mehmonlar tarmog'ini qo'shasiz. Hammasi CLI'da, Config oynasisiz. Kerakli buyruqlar darsdagi slaydlarda: 7, 9, 13, 18, 20. Hammasi bir sahifada — 24-slayd.

## Variant

**N** — jurnaldagi tartib raqamingiz. **Familiya** — lotin harflarida, apostrofsiz va bo'sh joysiz: To'xtayev → `Toxtayev`, G'aniyeva → `Ganiyeva`.

| Bo'lim | VLAN raqami | VLAN nomi | Tarmoq | Gateway (R1) |
|---|---|---|---|---|
| xodimlar | 100 + N | `XODIMLAR` | 10.N.1.0/24 | 10.N.1.1 |
| talabalar | 200 + N | `TALABALAR` | 10.N.2.0/24 | 10.N.2.1 |
| mehmonlar | 300 + N | `MEHMONLAR` | 10.N.3.0/24 | 10.N.3.1 |

Maska hammasida `255.255.255.0`.

| Qurilma | Port, ulanish | Bo'lim | IP manzil | Gateway |
|---|---|---|---|---|
| Familiya-R1 (2911) | GigabitEthernet0/0 → SW1 Gig0/1 | trunk | sub-interfeyslarda (3-qism) | — |
| Familiya-SW1 (2960) | GigabitEthernet0/2 → SW2 Gig0/1 | trunk | — | — |
| Familiya-SW2 (2960) | GigabitEthernet0/1 → SW1 Gig0/2 | trunk | — | — |
| PC0 | → SW1 FastEthernet0/1 | xodimlar | 10.N.1.10 | 10.N.1.1 |
| PC1 | → SW1 FastEthernet0/2 | talabalar | 10.N.2.11 | 10.N.2.1 |
| PC2 | → SW2 FastEthernet0/1 | xodimlar | 10.N.1.12 | 10.N.1.1 |
| PC3 | → SW2 FastEthernet0/2 | talabalar | 10.N.2.13 | 10.N.2.1 |
| Laptop0 | → SW2 FastEthernet0/3 | mehmonlar | 10.N.3.14 | 10.N.3.1 |

Masalan, N = 7, familiya Karimov: VLAN'lar — 107, 207, 307; PC0 — 10.7.1.10, gateway 10.7.1.1; routerda `interface g0/0.107`.

## 1-qism. Topologiya

1. Qurilmalar: router **2911**, ikkita switch **2960**, to'rtta **PC**, bitta **Laptop**.
2. Kabellar: switch'lar orasida — **Copper Cross-Over**, qolganlari — **Copper Straight-Through**, jadvaldagidek.
3. Display Name (rasm ostidagi nom): `Familiya-R1`, `Familiya-SW1`, `Familiya-SW2`.
4. Kompyuterlar: Desktop → IP Configuration → Static — IP, maska, gateway jadvaldan.

## 2-qism. Switch'lar (SW1 va SW2)

1. `hostname Familiya-SW1` (ikkinchisida `Familiya-SW2`), `no ip domain-lookup`.
2. **Uchala VLAN — ikkala switch'da**, raqami va nomi bilan. N = 7 uchun:
   ```
   vlan 107
    name XODIMLAR
   vlan 207
    name TALABALAR
   vlan 307
    name MEHMONLAR
   ```
   SW1 ga mehmon kompyuteri ulanmagan, lekin mehmonlar VLAN'i unda ham bo'lishi shart. Laptop0 ning paketlari routerga SW1 orqali boradi, switch esa o'zida yo'q VLAN'ning kadrini o'tkazmaydi.
3. Access portlar (`switchport mode access` + `switchport access vlan …`):
   - SW1: Fa0/1 — xodimlar, Fa0/2 — talabalar;
   - SW2: Fa0/1 — xodimlar, Fa0/2 — talabalar, Fa0/3 — mehmonlar.
4. Trunk (`switchport mode trunk`): SW1 da — G0/1 va G0/2; SW2 da — G0/1.
5. Tekshirish: `show vlan brief` — har port o'z VLAN'ida; SW1 da `show interfaces trunk` — ikkala port `trunking`.

## 3-qism. Router

1. `hostname Familiya-R1`, `no ip domain-lookup`.
2. `interface g0/0` → `no shutdown`. Bu portning o'ziga IP berilmaydi.
3. Uchta sub-interfeys. Nuqtadan keyingi raqam = VLAN raqami. N = 7 uchun:
   ```
   interface g0/0.107
    encapsulation dot1Q 107
    ip address 10.7.1.1 255.255.255.0
   interface g0/0.207
    encapsulation dot1Q 207
    ip address 10.7.2.1 255.255.255.0
   interface g0/0.307
    encapsulation dot1Q 307
    ip address 10.7.3.1 255.255.255.0
   ```
   Tartib muhim: avval `encapsulation`, keyin `ip address`.
4. Tekshirish: `show ip interface brief` — uchala sub-interfeys `up up`; `show ip route` — uchta `C` qatori.

## 4-qism. Tekshirish

1. PC0 → `ping 10.N.1.12` (PC2: boshqa qavat, o'z bo'limi) — javob bor.
2. PC0 → `ping 10.N.2.13` (PC3) va `ping 10.N.3.14` (Laptop0) — javob bor, `TTL=127`. Birinchi javob `Request timed out` bo'lishi mumkin — yana bir marta ping qiling.
3. PC0 → `tracert 10.N.3.14`: 1-qadam — `10.N.1.1`, 2-qadam — `10.N.3.14`.

## 5-qism. Saqlash

1. Uchala qurilmada: `copy running-config startup-config` (yoki `write memory`).
2. File → Save As → `Familiya_VLAN.pkt`.

## Nima topshiriladi (LMS)

LMS bitta fayl qabul qiladi — hammasini bitta ZIP arxivga joylang: `Familiya_VLAN.zip`. Ichida:

1. `Familiya_VLAN.pkt` fayli.
2. 5 ta skrinshot:
   1. butun topologiya — hamma nomlar ko'rinib tursin;
   2. Familiya-SW2 → `show vlan brief`: uchala VLAN raqami va nomi, Fa0/1, Fa0/2, Fa0/3 o'z VLAN'ida;
   3. Familiya-SW1 → `show interfaces trunk`: Gig0/1 va Gig0/2 `trunking`, pastda uchala VLAN raqami;
   4. Familiya-R1 → `show ip interface brief`: uchala sub-interfeys manzili bilan, `up up`;
   5. PC0 → Command Prompt: `ping 10.N.3.14` va `tracert 10.N.3.14`.

## Baholash

| Mezon | Ball |
|---|---|
| Topologiya, kabellar; nomlar (Display Name va `hostname`) familiya bilan; manzillar variantga mos | 10 |
| Ikkala switch'da uchala VLAN — raqami va nomi variantga mos | 15 |
| Access portlar to'g'ri VLAN'da (SW1: Fa0/1, Fa0/2; SW2: Fa0/1, Fa0/2, Fa0/3) | 15 |
| Trunk'lar: SW1 G0/2 — SW2 G0/1 va SW1 G0/1 — R1 | 15 |
| R1: G0/0 yoqilgan, uchta sub-interfeys (`encapsulation dot1Q` + IP) | 20 |
| VLAN'lar orasida ping va tracert ishlaydi | 10 |
| 5 ta skrinshot talabga mos | 10 |
| Saqlangan: `show startup-config` da sozlamalar bor | 5 |
| **Jami** | **100** |

## Muhim

- Hostname'da familiyangiz bo'lishi shart — u har skrinshotda taklifnomada ko'rinadi (`Karimov-SW1#`). Boshqa familiya yoki boshqa N bilan bajarilgan ish baholanmaydi.
- Qurilmalarga parol qo'ymang: o'qituvchi faylni ochib tekshiradi. Baribir qo'ysangiz — faqat 3-amaliydagilar: konsol `cisco`, enable `class`.
- Bir xil .pkt fayl yoki skrinshot topshirgan ikki talabaning ikkalasi ham 0 oladi.
- AI yozgan matn-hisobot va chizilgan sxema qabul qilinmaydi — faqat .pkt va o'z kompyuteringizdagi skrinshot.

## Ko'p uchraydigan xatolar

- **`% Invalid input detected at '^' marker.`** — buyruq boshqa rejimda. `vlan`, `hostname` — `(config)#` da; `switchport` — `(config-if)#` da; `encapsulation` — `(config-subif)#` da; `show` — `#` da yoki `do show …`.
- **`% Access VLAN does not exist. Creating vlan …`** — portga hali yaratilmagan VLAN berildi. Switch uni nomsiz yaratadi: `vlan …` → `name …` bilan nom bering.
- **Bir qavat ichida ping bor, boshqa qavatga yo'q** — switch'lar orasida trunk yo'q yoki VLAN ikkinchi switch'da yaratilmagan.
- **Laptop0 ga hech kim yetmaydi** — mehmonlar VLAN'i SW1 da yaratilmagan (kadr trunk'dan o'tolmaydi) yoki R1 da shu VLAN'ning sub-interfeysi yo'q.
- **`% Configuring IP routing on a LAN subinterface is only allowed if…`** — avval `encapsulation dot1Q …`, keyin `ip address`.
- **Sub-interfeyslar `down`** — `interface g0/0` da `no shutdown` yo'q.
- **Routerda hammasi `up`, lekin gateway'ga ping yo'q** — SW1 ning routerga qaragan porti (G0/1) trunk emas.
- **O'z bo'limiga ping bor, boshqasiga yo'q** — kompyuterda gateway yozilmagan yoki xato.
- **Switch'lar orasidagi uchlar qizil** — kabel Straight-Through bo'lishi mumkin, Cross-Over qo'ying.
- **Fayl ochilganda `show startup-config` bo'sh** — `copy running-config startup-config` qilinmagan.
