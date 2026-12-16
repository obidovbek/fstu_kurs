# KT 4-amaliy — Packet Tracer'da namoyish, qadam-baqadam

Bu fayl darsda ekranda nima qilishni ketma-ket beradi: qayerni bosasiz, nima yozasiz, ekranda nima chiqadi va shu payt talabalarga nima deysiz. Buyruqlarning o'zi `buyruqlar.txt` da ham bor. Yozishga ulgurmasangiz, blokni nusxalab, CLI oynasi pastidagi **Paste** tugmasini bosasiz.

Bugungi tarmoq — "fakultet binosi, ikki qavat". Har qavatda bitta switch, har switch'da bitta xodim va bitta talaba kompyuteri. Router 1-qavatdagi switch'ga bitta kabel bilan ulangan.

| Qurilma | Port, ulanish | Bo'lim (VLAN) | IP manzil | Gateway |
|---|---|---|---|---|
| R1 (2911) | GigabitEthernet0/0 → SW1 Gig0/1 | — | darsda: G0/0.10 — 192.168.10.1, G0/0.20 — 192.168.20.1 | — |
| SW1 (2960) | GigabitEthernet0/2 → SW2 Gig0/1 | — | — | — |
| PC0 | → SW1 FastEthernet0/1 | xodimlar (10) | 192.168.10.10 | 192.168.10.1 |
| PC1 | → SW1 FastEthernet0/2 | talabalar (20) | 192.168.20.11 | 192.168.20.1 |
| PC2 | → SW2 FastEthernet0/1 | xodimlar (10) | 192.168.10.12 | 192.168.10.1 |
| PC3 | → SW2 FastEthernet0/2 | talabalar (20) | 192.168.20.13 | 192.168.20.1 |

Maska hammasida `255.255.255.0`. VLAN nomlari: `XODIMLAR`, `TALABALAR`. Bugun parol qo'yilmaydi: 3-amaliydagi parollar darsni sekinlashtiradi.

---

## Kechqurun: boshlang'ich fayl (15 daqiqa)

1. Packet Tracer → **File → New**.
2. **Network Devices → Routers → 2911** — ish maydonining chap tepasiga.
3. **Switches → 2960** — ikkita: biri routerning tagiga (SW1), ikkinchisi o'ngroqqa, bir xil balandlikda (SW2).
4. **End Devices → PC** — to'rtta: ikkitasi SW1 ostiga, ikkitasi SW2 ostiga.
5. Nomlar (rasm ostidagi yozuv): qurilmani bosing → **Config** → **Display Name**: router — `R1`, switch'lar — `SW1`, `SW2`. Kompyuterlar PC0–PC3 bo'lib qolaveradi (chapdan o'ngga: PC0, PC1 — SW1 ostida, PC2, PC3 — SW2 ostida).
6. Kabellar:
   - **Copper Straight-Through** (qora to'g'ri chiziq): R1 **GigabitEthernet0/0** → SW1 **GigabitEthernet0/1**
   - **Copper Cross-Over** (qora uzuq-uzuq chiziq): SW1 **GigabitEthernet0/2** → SW2 **GigabitEthernet0/1**
   - **Copper Straight-Through**: PC0 **FastEthernet0** → SW1 **FastEthernet0/1**, PC1 → SW1 **Fa0/2**, PC2 → SW2 **Fa0/1**, PC3 → SW2 **Fa0/2**
7. Kompyuterlar: **Desktop → IP Configuration → Static** — IP, maska, Default Gateway (jadvaldan). IP'ni yozib maska katagini bossangiz, PT o'zi `255.255.255.0` qo'yadi — bugun aynan shu kerak.
8. Ixtiyoriy (2 daqiqa, lekin ko'rgazmali): yuqori paneldagi **Place Note** asbobi bilan PC0 va PC2 ostiga `xodimlar`, PC1 va PC3 ostiga `talabalar` deb yozing.
9. Router va switch'larning **CLI** va **Config** oynasiga kirmang — ular toza qolsin.
10. **File → Save As** → `4-amaliy_boshlash.pkt`.

Tekshirish (fayl to'g'rimi):
- Switch'lar orasidagi uchlar avval to'q sariq, 30 soniyadan keyin yashil bo'ladi (kutmaslik uchun pastdagi **Fast Forward Time**). Router bilan SW1 orasidagi uchlar qizil — bu to'g'ri: router porti o'chiq keladi.
- PC0 → Desktop → **Command Prompt** → `ping 192.168.10.12` (PC2, boshqa qavat) — javob bor. Hozir hamma bitta "zal"da.
- PC0 → `ping 192.168.20.11` — `Request timed out.`: boshqa tarmoq, router hali ishlamaydi.

## Kechqurun: bir marta to'liq bajaring (25–30 daqiqa)

`4-amaliy_boshlash.pkt` ni oching, quyidagi 1–7-qadamlarni bajaring va oxirida **Save As** → `4-amaliy_tayyor.pkt`. Darsda biror narsa ishlamasa, shu faylni ochasiz. Boshlang'ich faylning ustidan saqlab yubormang.

Mashq paytida uch narsaga qarang:
- trunk yoqilgandan keyin ping qancha vaqtda ishlay boshlaydi (5-qadam);
- router sozlangach, SW1 G0/1 trunk bo'lmaguncha gateway'ga ping yo'qligi (6-qadam, oxiri);
- `tracert` qatorlari qanday chiqishi (7-qadam).

---

## Darsda

Ekranni ulashing, `4-amaliy_boshlash.pkt` ochiq. CLI oynasini kattaroq qiling: oynaning chetidan torting yoki **Options → Preferences → Font** da CLI shriftini kattalashtiring.

### 0-qadam. Tarmoq ishlayapti — hamma bitta "zal"da (sl. 2–3)

1. PC0 → Command Prompt → `ping 192.168.10.12` → `Reply from 192.168.10.12: bytes=32 time<1ms TTL=128`. "PC0 1-qavatda, PC2 2-qavatda — ikkalasi xodimlar, bir-birini ko'radi."
2. Vaqt bo'lsa (2 daqiqa), broadcast'ni ko'rsating:
   - PC0 da `arp -d` (eslab qolingan manzillarni o'chiradi);
   - pastdagi **Simulation** → **Edit Filters**: faqat **ARP** va **ICMP**;
   - PC0 → `ping 192.168.10.12` → **Capture / Forward** ni bosib boring.
   - ARP konverti SW1 dan hamma portga ketadi: PC1 ga ham, SW2 orqali PC3 ga ham. "Talabalar kompyuteri xodimlarning e'lonini eshitdi."
   - Keyin **Realtime** ga qayting.

### 1-qadam. Talabaning hiylasi (sl. 4)

1. PC1 → Command Prompt → `ping 192.168.10.10` → `Request timed out.` "Talaba boshqa tarmoqda, router yo'q — yetolmaydi."
2. PC1 → **IP Configuration** → IPv4 Address: `192.168.10.50` (maska va gateway o'zgarmaydi).
3. PC1 → Command Prompt → `ping 192.168.10.10` → `Reply from 192.168.10.10: bytes=32 time<1ms TTL=128`.

"IP manzil — kompyuterdagi yozuv, xolos. Talaba 10 soniyada dekanat tarmog'iga 'ko'chib o'tdi'. Ajratishni switch portida qilish kerak."

PC1 ni **shu holatda qoldiring** — 3-qadamda yana sinaymiz.

### 2-qadam. VLAN yaratish (sl. 6–7)

SW1 ni bosing → **CLI** → Enter → `Switch>`:

```
Switch>enable
Switch#configure terminal
Enter configuration commands, one per line.  End with CNTL/Z.
Switch(config)#hostname SW1
SW1(config)#no ip domain-lookup
SW1(config)#vlan 10
SW1(config-vlan)#name XODIMLAR
SW1(config-vlan)#exit
SW1(config)#vlan 20
SW1(config-vlan)#name TALABALAR
SW1(config-vlan)#exit
SW1(config)#do show vlan brief
```

Taklifnomaga e'tibor qarating: `(config-vlan)#` — "VLAN ichidamiz". `show vlan brief` da:

```
VLAN Name                             Status    Ports
---- -------------------------------- --------- -------------------------------
1    default                          active    Fa0/1, Fa0/2, Fa0/3, Fa0/4
                                                ...
10   XODIMLAR                         active
20   TALABALAR                        active
1002 fddi-default                     active
...
```

"VLAN'lar bor, lekin bo'sh: hamma port hali VLAN 1 da. 1002–1005 — eski texnologiyalar uchun zaxira, ularga tegmaymiz."

### 3-qadam. Portlarni VLAN'ga biriktirish (sl. 8–9)

```
SW1(config)#interface fa0/1
SW1(config-if)#switchport mode access
SW1(config-if)#switchport access vlan 10
SW1(config-if)#interface fa0/2
SW1(config-if)#switchport mode access
SW1(config-if)#switchport access vlan 20
SW1(config-if)#end
SW1#show vlan brief
```

`show vlan brief`: `10 XODIMLAR active Fa0/1`, `20 TALABALAR active Fa0/2`; VLAN 1 ro'yxatidan Fa0/1 va Fa0/2 yo'qoldi.

Sinov:
1. PC1 (hali `192.168.10.50`) → `ping 192.168.10.10` → `Request timed out.` ×4. "Xuddi o'sha hiyla — endi ishlamaydi. PC1 ning porti VLAN 20 da, PC0 niki VLAN 10 da: kadr o'tmaydi."
2. PC1 ga o'z manzilini qaytaring: IP Configuration → `192.168.20.11`, gateway `192.168.20.1` ekanini tekshiring.

So'rovnoma 1 (sl. 10) — javob **B**.

### 4-qadam. SW2 da ham xuddi shunday (sl. 11)

SW2 → CLI → Enter → `buyruqlar.txt` dagi SW2 blokini nusxalab **Paste** (yoki qo'lda — buyruqlar SW1 dagidek, faqat `hostname SW2`). Oxirida `show vlan brief`: Fa0/1 — 10, Fa0/2 — 20.

Keyin PC0 → `ping 192.168.10.12` → `Request timed out.` "Ikkala switch'da VLAN 10 bor, PC0 ham, PC2 ham VLAN 10 da. Nega ko'rmayapti?" Chatdan javob kuting — keyingi slayd.

### 5-qadam. Switch'lar orasida trunk (sl. 12–13)

SW1:

```
SW1#configure terminal
SW1(config)#interface g0/2
SW1(config-if)#switchport mode trunk
SW1(config-if)#end
```

Ekranda port bir lahza o'chib-yonishi mumkin: `%LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet0/2, changed state to down`, keyin `... up`. Normal.

SW2:

```
SW2#configure terminal
SW2(config)#interface g0/1
SW2(config-if)#switchport mode trunk
SW2(config-if)#end
```

Uchlar to'q sariq bo'lsa — **Fast Forward Time**. Keyin:
1. PC0 → `ping 192.168.10.12` → `Reply ... TTL=128` (birinchisi timeout bo'lishi mumkin).
2. PC1 → `ping 192.168.20.13` → javob bor. "Talabalar ham ikki qavatda bir-birini ko'radi."
3. SW1 → `show interfaces trunk`:

```
Port        Mode         Encapsulation  Status        Native vlan
Gig0/2      on           802.1q         trunking      1

Port        Vlans allowed on trunk
Gig0/2      1-1005

Port        Vlans allowed and active in management domain
Gig0/2      1,10,20
...
```

"Bitta kabel — uchta VLAN: 1, 10, 20. 802.1q — yorliq standarti."

Bilib qo'ying: SW1 da `mode trunk` yozilishi bilan SW2 ning porti ham o'zi trunk bo'lib oladi (switch'lar o'zaro "kelishadi" — DTP). Shuning uchun ping SW2 ni sozlamasdan oldin ham ishlab ketishi mumkin. Biz baribir ikkala uchini aniq yozamiz.

Endi `show vlan brief` da `Gig0/2` ko'rinmaydi — trunk port u yerda chiqmaydi. Talaba so'rasa: "xato emas, trunk'ni `show interfaces trunk` ko'rsatadi".

So'rovnoma 2 (sl. 15, 14-slayddan keyin) — javob **C**.

### 6-qadam. Router: sub-interfeyslar (sl. 17–18)

1. PC0 → `ping 192.168.20.11` → `Request timed out.` "Xodim talabalar kompyuteriga yetolmayapti — o'rtada router kerak."
2. R1 → **CLI** → `Would you like to enter the initial configuration dialog? [yes/no]:` → `no` → Enter → Enter → `Router>` → `enable` → `configure terminal`.
3. Buyruqlar:

```
Router(config)#hostname R1
R1(config)#no ip domain-lookup
R1(config)#interface g0/0
R1(config-if)#no shutdown
%LINK-5-CHANGED: Interface GigabitEthernet0/0, changed state to up
%LINEPROTO-5-UPDOWN: Line protocol on Interface GigabitEthernet0/0, changed state to up
R1(config-if)#interface g0/0.10
R1(config-subif)#encapsulation dot1Q 10
R1(config-subif)#ip address 192.168.10.1 255.255.255.0
R1(config-subif)#interface g0/0.20
R1(config-subif)#encapsulation dot1Q 20
R1(config-subif)#ip address 192.168.20.1 255.255.255.0
R1(config-subif)#end
R1#show ip interface brief
```

Sub-interfeyslar uchun ham `%LINK-5-CHANGED: Interface GigabitEthernet0/0.10, changed state to up` kabi xabarlar chiqishi mumkin.

Taklifnoma: `(config-subif)#` — "sub-interfeys ichidamiz". "Nuqtadan keyingi raqam — shunchaki tartib raqami, lekin qulay bo'lishi uchun VLAN raqamini yozamiz."

`show ip interface brief`: `GigabitEthernet0/0` — `unassigned up up`, `GigabitEthernet0/0.10` — `192.168.10.1 up up`, `GigabitEthernet0/0.20` — `192.168.20.1 up up`.

4. PC0 → `ping 192.168.10.1` (o'z gateway'i) → `Request timed out.` "Router tayyor, lekin ping yo'q. Nega?" — keyingi slayd.

Agar tartib buzilib, `ip address` `encapsulation` dan oldin yozilsa:
```
% Configuring IP routing on a LAN subinterface is only allowed if that
subinterface is already configured as part of an IEEE 802.10, IEEE 802.1Q,
or ISL vLAN.
```
Bu xatoni bila turib bir marta ko'rsatsangiz ham bo'ladi — talabalar uyda albatta duch keladi.

### 7-qadam. Routerga qaragan port ham trunk (sl. 19–20)

SW1:

```
SW1#configure terminal
SW1(config)#interface g0/1
SW1(config-if)#switchport mode trunk
SW1(config-if)#end
```

"Router DTP'ni bilmaydi: switch tomonida trunk'ni albatta qo'lda yozamiz." Uchlar yashil bo'lishini kuting (Fast Forward Time).

1. PC0 → `ping 192.168.10.1` → `Reply from 192.168.10.1: bytes=32 time<1ms TTL=255`.
2. PC0 → `ping 192.168.20.11` → birinchisi `Request timed out.` bo'lishi mumkin, keyin `Reply from 192.168.20.11: bytes=32 time<1ms TTL=127`. "TTL 127: Windows 128 bilan yuboradi, router bittasini ayirdi."
3. PC0 → `tracert 192.168.20.11`:

```
Tracing route to 192.168.20.11 over a maximum of 30 hops: 

  1   0 ms      0 ms      0 ms      192.168.10.1
  2   0 ms      0 ms      0 ms      192.168.20.11

Trace complete.
```

"1-qadam — gateway, ya'ni R1 ning G0/0.10 si. 2-qadam — PC1." (Vaqtlar sizda boshqacha bo'lishi mumkin.)

4. PC0 → `ping 192.168.20.13` (PC3, 2-qavat, talabalar) — javob bor: paket SW1 → R1 → SW1 → SW2 → PC3.
5. R1 → `show ip route` (sl. 21): `C 192.168.10.0/24 is directly connected, GigabitEthernet0/0.10`, `C 192.168.20.0/24 is directly connected, GigabitEthernet0/0.20` (va ikkita `L` qatori).

So'rovnoma 3 (sl. 22) — javob **A**.

Oxirida har uchala qurilmada: `end` → `write memory`.

### 8-qadam. Vaqt bo'lsa: yorliqni ko'z bilan ko'rish (3 daqiqa)

1. **Simulation** → **Edit Filters**: faqat **ICMP**.
2. PC0 → `ping 192.168.20.11`.
3. **Capture / Forward** ni bosib boring. Konvert SW1 dan R1 ga ketayotganda uni bosing — PDU oynasi ochiladi.
4. SW1 yoki R1 da kiruvchi/chiquvchi kadr tafsilotlarida 802.1q sarlavhasi va VLAN raqami (10) ko'rinadi. Izohlarda: `The frame is an IEEE 802.1q frame.`
5. R1 dan SW1 ga qaytayotgan konvertni bosing — endi VLAN 20.

"Mana o'sha yorliq: borishda 10, qaytishda 20. Kabel bitta."

So'ng **Realtime** ga qayting.

---

## Kutilmagan holatlar

| Ekranda | Nima bo'ldi | Nima qilasiz |
|---|---|---|
| `% Invalid input detected at '^' marker.` | Xato yozilgan yoki boshqa rejimda | Taklifnomaga qarang: `vlan` — `(config)#` da, `switchport` — `(config-if)#` da, `encapsulation` — `(config-subif)#` da |
| `% Access VLAN does not exist. Creating vlan 30` | Port yaratilmagan VLAN'ga berildi | Switch VLAN'ni o'zi yaratdi (nomsiz). Raqam xato bo'lsa: `switchport access vlan 10`, keyin `no vlan 30` |
| Paste'dan keyin bir qator "yo'qoldi" | Nusxalangan matn `--More--` yoki savolga tushdi | Blokni qism-qism qo'ying, oxirida `show` bilan tekshiring |
| Uchlar to'q sariq, ping yo'q | Port tayyorlanyapti (STP, ~30 soniya) | **Fast Forward Time** yoki kuting |
| PC0 → PC2 ping yo'q (5-qadamdan keyin ham) | Trunk bir tomonda yo'q yoki SW2 da VLAN yaratilmagan | SW1 va SW2 da `show interfaces trunk`, `show vlan brief` |
| `Gig0/2` `show vlan brief` dan yo'qoldi | Trunk port u yerda ko'rsatilmaydi | Normal — `show interfaces trunk` |
| `% Configuring IP routing on a LAN subinterface…` | `ip address` `encapsulation` dan oldin | Avval `encapsulation dot1Q 10`, keyin `ip address` |
| `%Configuration of multiple subinterfaces of the same main interface with the same VID (10) is not permitted.` | Ikki sub-interfeysga bir xil VLAN | `.20` ichida `encapsulation dot1Q 20` |
| Sub-interfeyslar `down`, R1 uchi qizil | G0/0 da `no shutdown` yo'q | `interface g0/0` → `no shutdown` |
| Routerda hammasi `up`, gateway'ga ping yo'q | SW1 G0/1 trunk emas | 7-qadam |
| O'z VLAN'iga ping bor, boshqa VLAN'ga yo'q | Kompyuter gateway'i xato yoki yo'q | IP Configuration → gateway `.1` |
| `%CDP-4-NATIVE_VLAN_MISMATCH: …` | Trunk uchlarida native VLAN har xil | Bugun native VLAN o'zgartirilmaydi — kimdir `switchport trunk native vlan` yozgan bo'lsa, olib tashlang |
| Hech narsa ishlamayapti, vaqt ketyapti | — | `4-amaliy_tayyor.pkt` ni oching va tayyor holatni `show` bilan ko'rsating |
