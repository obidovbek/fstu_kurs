# 13-amaliy mashg'ulot topshirig'i

LMS: 13-hafta → "13-amaliy mashg'ulot topshirig'i" (onlayn 3-amaliy darsi bo'yicha).

**Mavzu:** Switch va routerni buyruqlar bilan sozlash: parollar, SSH, port security
**Muddat:** seshanba, 22-dekabr 2026, 23:59
**Baho:** 100 ball

Darsdagi tarmoqni o'zingiz qurasiz va sozlaysiz — faqat CLI'da, Config oynasisiz. Ish darsdagi darajalar tartibida boradi. Kerakli buyruqlar darsdagi slaydlarda: 5, 7, 11, 14, 16, 18, 20, 23, 25, 29, 31, 33, 35. Qaysi buyruq qaysi rejimda yozilishi — 39-slaydda.

Darsdagidan uchta farq bor:
- manzillar boshqa — o'z jurnal raqamingiz bilan, mask 255.255.255.192 (2-amaliydagi «quti 64»);
- ikkinchi switch (SW2) ham sozlanadi;
- masofadan faqat SSH — uchala qurilmada.

## Variant

**N** — jurnaldagi tartib raqamingiz. **Familiya** — lotin harflarida, apostrofsiz va bo'sh joysiz: To'xtayev → `Toxtayev`, G'aniyeva → `Ganiyeva`.

Tarmoqlar: **LAN-1 — 192.168.N.0/26**, **LAN-2 — 192.168.N.64/26**. Mask hammasida `255.255.255.192`. Manzillar jadvalda tayyor — hisoblash shart emas.

| Qurilma | Port, ulanish | IP manzil | Gateway |
|---|---|---|---|
| Familiya-R1 (2911) | GigabitEthernet0/0 → SW1 Gig0/1 | 192.168.N.1 | — |
| Familiya-R1 | GigabitEthernet0/1 → SW2 Gig0/1 | 192.168.N.65 | — |
| Familiya-SW1 (2960) | Vlan1 | 192.168.N.2 | 192.168.N.1 |
| Familiya-SW2 (2960) | Vlan1 | 192.168.N.66 | 192.168.N.65 |
| PC0 | → SW1 FastEthernet0/1 | 192.168.N.10 | 192.168.N.1 |
| PC1 | → SW1 FastEthernet0/2 | 192.168.N.11 | 192.168.N.1 |
| PC2 | → SW2 FastEthernet0/1 | 192.168.N.74 | 192.168.N.65 |
| PC3 | → SW2 FastEthernet0/2 | 192.168.N.75 | 192.168.N.65 |
| Laptop0 | faqat sinov uchun (5-qism) | 192.168.N.20 | 192.168.N.1 |

Masalan, N = 7, familiya Karimov: R1 — `Karimov-R1`, G0/0 — 192.168.7.1, SW2 — 192.168.7.66.

Parollar hammada bir xil — o'qituvchi faylingizni ochib tekshira olishi uchun:

| Nima | Qiymat |
|---|---|
| konsol paroli | `cisco` |
| `enable secret` | `class` |
| SSH foydalanuvchisi | familiyangiz kichik harfda (`karimov`), paroli `cisco123` |
| domen | `familiya.uz` (`karimov.uz`) |

## 1-qism. Topologiya

1. Qurilmalar: router **2911**, ikkita switch **2960**, to'rtta **PC**, bitta **Laptop**.
2. Kabellar — **Copper Straight-Through**, jadvaldagidek. Laptop0 ni hozircha ulamang.
3. Display Name (rasm ostidagi nom): `Familiya-R1`, `Familiya-SW1`, `Familiya-SW2`.
4. Kompyuterlar: Desktop → IP Configuration → Static — IP, mask (qo'lda), gateway jadvaldan.

## 2-qism. Uchala qurilmada: nom, parollar, banner (1–2-daraja, sl. 5–16)

1. `hostname` — `Familiya-R1`, `Familiya-SW1`, `Familiya-SW2`.
2. `no ip domain-lookup`.
3. Konsol paroli: `line console 0` → `password cisco` → `login`.
4. `enable secret class`.
5. `service password-encryption`.
6. Banner — ichida ismingiz va familiyangiz: `banner motd #Karimov Aziz: faqat ruxsat etilganlar uchun!#`

## 3-qism. Manzillar (3- va 5-daraja, sl. 18, 23, 25)

1. **R1:** G0/0 va G0/1 ga IP, `no shutdown`. Tekshirish: `show ip interface brief` — ikkala port `up up`.
2. **SW1:** `interface vlan 1` → IP → `no shutdown`; `ip default-gateway 192.168.N.1`.
3. **SW2:** xuddi shunday, o'z manzili va gateway'i bilan (`.66`, `.65`).
4. Tekshirish: PC0 dan SW2 ga (`ping 192.168.N.66`) va PC2 dan SW1 ga (`ping 192.168.N.2`) ping bor. Birinchi javob `Request timed out` bo'lishi mumkin — yana bir marta ping qiling.

## 4-qism. SSH — uchala qurilmada (6-daraja, sl. 29, 31)

Telnet emas, faqat SSH:
1. `ip domain-name familiya.uz`
2. `crypto key generate rsa general-keys modulus 1024`
3. `username familiya secret cisco123`
4. Masofaviy kirish yo'llari — routerda `line vty 0 4`, switch'larda `line vty 0 15`:
   - `login local`
   - `transport input ssh`
5. `ip ssh version 2`

Tekshirish: `show ip ssh` → `SSH Enabled - version 2.0`. PC2 → Command Prompt → `ssh -l familiya 192.168.N.2` → `Password:` → `Familiya-SW1>`.

## 5-qism. Port security — SW1, FastEthernet0/1 va 0/2 (7-daraja, sl. 33, 35)

1. Ikkala portda:
   - `switchport mode access`
   - `switchport port-security`
   - `switchport port-security maximum 1`
   - `switchport port-security mac-address sticky`
   - `switchport port-security violation shutdown`
2. PC0 va PC1 dan `ping 192.168.N.1` — switch ularning MAC manzilini eslab qoladi. `show port-security interface fa0/1` → `Secure-up`.
3. **Sinov:**
   - PC0 kabelini o'chiring, Laptop0 ni SW1 Fa0/1 ga ulang.
   - Laptop0 dan `ping 192.168.N.1` qiling.
   - Port o'chadi: `show port-security interface fa0/1` → `Secure-shutdown`. **Shu yerda 4-skrinshot.**
4. Portni qayta yoqing: Laptop0 ni uzing, PC0 ni Fa0/1 ga qayta ulang, keyin `interface fa0/1` → `shutdown` → `no shutdown`. PC0 dan ping yana ishlashi kerak.

## 6-qism. Saqlash (sl. 16)

1. Uchala qurilmada: `copy running-config startup-config` (Enter).
2. File → Save As → `Familiya_13-amaliy.pkt`.

## Nima topshiriladi (LMS)

LMS bitta fayl qabul qiladi — hammasini bitta ZIP arxivga joylang: `Familiya_13-amaliy.zip`. Ichida:

1. `Familiya_13-amaliy.pkt` fayli.
2. 4 ta skrinshot:
   1. butun topologiya — hamma nomlar ko'rinib tursin;
   2. PC2 → `ssh -l familiya 192.168.N.2`: kirish (`Familiya-SW1>`) va `show ip interface brief` (Vlan1 qatori ko'rinsin);
   3. Familiya-R1 → `show running-config` dan parcha: `hostname`, `enable secret 5 …`, `username`, `line vty` ostidagi `login local` va `transport input ssh`;
   4. Familiya-SW1 → `show port-security interface fa0/1`: `Secure-shutdown`, `Security Violation Count : 1`.

## Baholash

| Mezon | Ball |
|---|---|
| Topologiya, kabellar; nomlar (Display Name va `hostname`) familiya bilan; manzillar variantga mos | 10 |
| Uchala qurilmada: konsol paroli va `login`, `enable secret`, `service password-encryption`, banner | 15 |
| Router portlari `up up`; switch'larda Vlan1 manzili va `ip default-gateway` | 15 |
| SSH uchala qurilmada: domen, kalit 1024, foydalanuvchi, `login local`, `transport input ssh`, `ip ssh version 2` | 25 |
| Port security SW1 Fa0/1 va Fa0/2 da; buzilish sinovi bajarilgan | 15 |
| 4 ta skrinshot talabga mos | 15 |
| Saqlangan: `show startup-config` da sozlamalar bor | 5 |
| **Jami** | **100** |

## Muhim

- Hostname'da familiyangiz bo'lishi shart — u har skrinshotda taklifnomada ko'rinadi (`Karimov-SW1#`). Boshqa familiya yoki boshqa N bilan bajarilgan ish baholanmaydi.
- Parollarni o'zgartirmang: o'qituvchi faylni ochib, shu parollar bilan kiradi. Kira olmasa — tekshirib bo'lmaydi, ball qo'yilmaydi. (Haqiqiy tarmoqda bunday oddiy parol qo'yilmaydi, bu — o'quv ishi.)
- Bir xil .pkt fayl yoki skrinshot topshirgan ikki talabaning ikkalasi ham 0 oladi.
- AI yozgan matn-hisobot va chizilgan sxema qabul qilinmaydi — faqat .pkt va o'z kompyuteringizdagi skrinshot.

## Ko'p uchraydigan xatolar

- **`% Invalid input detected at '^' marker.`** — buyruq boshqa rejimda. Taklifnomaga qarang: `hostname`, `enable secret`, `banner` — `(config)#` da; `ip address`, `switchport` — `(config-if)#` da; `password`, `login` — `(config-line)#` da; `show` — `#` da yoki `do show …`.
- **Parol so'ralmayapti** — `line console 0` ostida `login` yo'q.
- **Router porti qizil** — `no shutdown` yozilmagan.
- **PC2 dan SW1 ga ping yo'q, PC0 dan bor** — SW1 da `ip default-gateway` yo'q.
- **`% Please define a domain-name first.`** — avval `ip domain-name`.
- **`% Connection refused by remote host`** — qurilmada SSH yoqilmagan (domen yoki kalit yo'q) yoki manzil xato.
- **`% Login invalid`** — foydalanuvchi nomi yoki parol xato (katta-kichik harf farq qiladi).
- **`Command rejected: FastEthernet0/1 is a dynamic port.`** — avval `switchport mode access`.
- **Noutbuk ulandi, port o'chmadi** — PC0 dan oldin ping qilinmagan (MAC eslab qolinmagan) yoki noutbukdan ping qilinmagan.
- **Fayl ochilganda `show startup-config` bo'sh** — `copy running-config startup-config` qilinmagan.
