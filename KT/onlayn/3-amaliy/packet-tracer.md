# KT 3-amaliy — Packet Tracer'da namoyish, qadam-baqadam

Bu fayl darsda ekranda nima qilishni ketma-ket beradi: qayerni bosasiz, nima yozasiz, ekranda nima chiqadi va shu payt talabalarga nima deysiz. Buyruqlarning o'zi `buyruqlar.txt` da ham bor: yozishga ulgurmasangiz, blokni nusxalab CLI oynasi pastidagi **Paste** tugmasini bosasiz.

Manzillar (2-amaliydagi tarmoq, faqat kompyuterlar manzili boshqa):

| Qurilma | Port | Manzil | Gateway |
|---|---|---|---|
| R1 (2911) | GigabitEthernet0/0 → SW1 Gig0/1 | 192.168.10.1 /26 | — |
| R1 | GigabitEthernet0/1 → SW2 Gig0/1 | 192.168.10.65 /26 | — |
| SW1 (2960) | Vlan1 | 192.168.10.2 /26 | 192.168.10.1 |
| PC0 | → SW1 Fa0/1 | 192.168.10.10 | 192.168.10.1 |
| PC1 | → SW1 Fa0/2 | 192.168.10.11 | 192.168.10.1 |
| PC2 | → SW2 Fa0/1 | 192.168.10.74 | 192.168.10.65 |
| Laptop0 («begona») | avval ulanmagan, keyin SW1 Fa0/1 | 192.168.10.20 | 192.168.10.1 |

Maska hammasida `255.255.255.192`. Parollar: konsol va Telnet — `cisco`, `enable secret` — `class`, SSH foydalanuvchisi — `admin` / `cisco123`.

---

## Kechqurun: boshlang'ich fayl (15 daqiqa)

1. Packet Tracer → **File → New**.
2. **Network Devices → Routers → 2911** — ish maydonining tepasiga, o'rtaga.
3. **Switches → 2960** — ikkita: chapda va o'ngda, routerdan pastroqda.
4. **End Devices → PC** — uchta: ikkitasi chapdagi switch ostiga, bittasi o'ngdagi ostiga. **End Devices → Laptop** — bitta, chetroqqa (hozir ulanmaydi).
5. Nomlar (rasm ostidagi yozuv): qurilmani bosing → **Config** → **Display Name**: router — `R1`, switch'lar — `SW1` (chap), `SW2` (o'ng). Kompyuterlar PC0, PC1, PC2, Laptop0 bo'lib qolaveradi.
   Bu faqat rasmdagi yozuv. Qurilmaning o'z nomini (hostname) darsda CLI'da beramiz — sl. 5–6 aynan shu farq haqida.
6. **Connections → Copper Straight-Through** (qora to'g'ri chiziq) bilan ulang:
   - R1 **GigabitEthernet0/0** → SW1 **GigabitEthernet0/1**
   - R1 **GigabitEthernet0/1** → SW2 **GigabitEthernet0/1**
   - PC0 **FastEthernet0** → SW1 **FastEthernet0/1**
   - PC1 **FastEthernet0** → SW1 **FastEthernet0/2**
   - PC2 **FastEthernet0** → SW2 **FastEthernet0/1**
7. Kompyuterlar: **Desktop → IP Configuration → Static**, jadvaldan IP, maska (`255.255.255.192` — qo'lda, PT o'zi `.0` qo'yadi), Default Gateway. Laptop0 ga ham (`192.168.10.20`, gateway `.1`), garchi ulanmagan bo'lsa ham.
8. Router va switch'larning **CLI** va **Config** oynasiga kirmang — ular toza qolsin.
9. **File → Save As** → `3-amaliy_boshlash.pkt`.

Router bilan switch o'rtasidagi uchlar qizil — bu to'g'ri: router porti o'chiq keladi, darsda uni CLI bilan yoqamiz.

## Kechqurun: bir marta to'liq bajarib ko'ring (25–30 daqiqa)

`3-amaliy_boshlash.pkt` ni oching, quyidagi 1–11-qadamlarni bajaring va oxirida **Save As** → `3-amaliy_tayyor.pkt`. Darsda biror narsa ishlamasa — shu faylni ochasiz. Boshlang'ich faylni ustidan saqlab yubormang.

Mashq paytida ikkita narsani yozib qo'ying: PC0 va Laptop0 ning MAC manzili (PC0 → Config → FastEthernet0 → MAC Address). Sl. 30 dagi MAC'lar namuna, sizda boshqacha bo'ladi.

---

## Darsda

Ekranni ulashing, `3-amaliy_boshlash.pkt` ochiq. CLI oynasini kattaroq qiling: oynaning chetidan torting yoki **Options → Preferences → Font** da CLI shriftini kattalashtiring. Talabalar o'qiy olishi kerak.

### 0-qadam. CLI'ni ochish va rejimlar (sl. 3–4)

1. SW1 ni bosing → **CLI** yorlig'i. Ekranda switch'ning yuklanish matni, oxirida `Press RETURN to get started!`. **Enter** → `Switch>`.
2. `?` yozing (Enter shart emas) — buyruqlar ro'yxati chiqadi. "Bu — switch'ning menyusi. Qayerda bo'lsangiz, `?` shu yerda nima yozish mumkinligini aytadi." `--More--` chiqsa — **Space** yoki **q**.
3. `enable` → `Switch#`. "Belgi `>` dan `#` ga o'zgardi — telefon qulfdan ochildi."
4. `co?` — `configure  connect  copy`. "`co` bilan boshlanadigan uchta buyruq."
5. Ataylab xato: `shw` → Enter. Ekranda `Translating "shw"...domain server (255.255.255.255)` va bir necha soniya kutish, keyin `% Unknown command or computer name, or unable to find computer address`. "Switch xato so'zni kompyuter nomi deb o'yladi va Internetdan izladi. Hozir buni o'chiramiz."

### 1-qadam. Nom — hostname (sl. 5–6)

```
Switch#configure terminal
Enter configuration commands, one per line.  End with CNTL/Z.
Switch(config)#hostname SW1
SW1(config)#no ip domain-lookup
```

Nom Enter bosilishi bilan o'zgaradi: `Switch(config)#` → `SW1(config)#`. "Rasm ostidagi SW1 — bu Display Name, faqat Packet Tracer uchun. Endi switch o'zini ham SW1 deb ataydi."

### 2-qadam. Konsol paroli va enable secret (sl. 7–8)

```
SW1(config)#line console 0
SW1(config-line)#password cisco
SW1(config-line)#login
SW1(config-line)#exit
SW1(config)#enable secret class
SW1(config)#end
SW1#exit
```

`exit` dan keyin: `SW1 con0 is now available` va `Press RETURN to get started.` → **Enter** → `User Access Verification` → `Password:` → `cisco` yozing (ekranda ko'rinmaydi) → `SW1>` → `enable` → `Password:` → `class` → `SW1#`.

"Ikkita qulf: biri eshikda — konsol paroli, ikkinchisi seyfda — enable secret." Keyin: `configure terminal`.

So'rovnoma 1 (sl. 9) — javob **B**.

### 3-qadam. Parollarni yashirish va ogohlantirish (sl. 10–11)

Avval ko'rsating: `do show running-config` (sozlash rejimidan chiqmasdan). **Space** bilan pastga: `enable secret 5 $1$mERr$...` — yashirin, `line con 0` ostida `password cisco` — ochiq.

```
SW1(config)#service password-encryption
SW1(config)#banner motd #Faqat ruxsat etilganlar uchun!#
```

Yana `do show running-config`: endi `password 7 0822455D0A16`. "7 dan keyingi raqamlar — parol, lekin yashirilgan. Bu kuchsiz shifr, faqat yelkadan qarovchidan himoya." Banner'ni ko'rish uchun: `end` → `exit` → Enter.

### 4-qadam. Saqlash (sl. 12–13)

```
SW1#copy running-config startup-config
Destination filename [startup-config]?        ← Enter
Building configuration...
[OK]
```

"Word'da Ctrl+S." `reload` ni darsda ko'rsatmang — switch bir daqiqacha qayta yuklanadi. Faqat aytib bering: saqlamasdan o'chirib-yoqsangiz, `Switch>` — hammasi yo'q.

So'rovnoma 2 (sl. 14) — javob **A**.

### 5-qadam. Router interfeyslari (sl. 15–16)

1. R1 → **CLI**. `Would you like to enter the initial configuration dialog? [yes/no]:` → `no` → Enter. `Press RETURN to get started!` → Enter → `Router>`.
2. `enable` → `show ip interface brief`: G0/0, G0/1 — `unassigned`, `administratively down down`. "Router porti o'chiq keladi — shuning uchun rasmda uchlar qizil."
3. Buyruqlar:

```
Router#configure terminal
Router(config)#hostname R1
R1(config)#no ip domain-lookup
R1(config)#interface g0/0
R1(config-if)#ip address 192.168.10.1 255.255.255.192
R1(config-if)#no shutdown
R1(config-if)#interface g0/1
R1(config-if)#ip address 192.168.10.65 255.255.255.192
R1(config-if)#no shutdown
R1(config-if)#end
R1#show ip interface brief
```

`no shutdown` dan keyin: `%LINK-5-CHANGED: Interface GigabitEthernet0/0, changed state to up` va `%LINEPROTO-5-UPDOWN: ...`. Rasmda uchlar avval to'q sariq, keyin yashil (sekin bo'lsa — pastdagi **Fast Forward Time**).
`show ip interface brief` — ikkala port `up up`. PC0 → Desktop → **Command Prompt** → `ping 192.168.10.1` — javob bor.

"2-amaliyda Config oynasida Port Status: On ni bosganimizda pastda `no shutdown` yozilgan edi. O'sha buyruq."

### 6-qadam. Switch'ga IP — Vlan1 (sl. 17–18)

1. PC0 → `ping 192.168.10.2` → `Request timed out.` "Switch kompyuterlar uchun ishlayapti, lekin o'zi — IP'siz."
2. SW1 → CLI (parol `cisco`, `enable` → `class`):

```
SW1#configure terminal
SW1(config)#interface vlan 1
SW1(config-if)#ip address 192.168.10.2 255.255.255.192
SW1(config-if)#no shutdown
%LINK-5-CHANGED: Interface Vlan1, changed state to up
%LINEPROTO-5-UPDOWN: Line protocol on Interface Vlan1, changed state to up
SW1(config-if)#exit
```

3. PC0 → `ping 192.168.10.2` → `Reply from 192.168.10.2: bytes=32 time<1ms TTL=255` (birinchisi timeout bo'lishi mumkin).

### 7-qadam. Telnet (sl. 19–20)

1. PC0 → `telnet 192.168.10.2` → `Trying 192.168.10.2 ...Open`, keyin `Password required, but none set` va `[Connection to 192.168.10.2 closed by foreign host]`. "Eshik ochildi-yu, darrov yopildi: masofadan kirish uchun parol qo'yilmagan."
2. SW1:

```
SW1(config)#line vty 0 15
SW1(config-line)#password cisco
SW1(config-line)#login
SW1(config-line)#exit
```

3. PC0 → `telnet 192.168.10.2` → (oldin banner chiqishi mumkin) `User Access Verification` → `Password:` `cisco` → `SW1>` → `enable` → `class` → `SW1#`. "Endi PC0 dan, switch oldiga bormasdan, uni boshqaryapmiz." `exit` — Telnet'dan chiqish.

Agar `enable` dan keyin `% No password set.` chiqsa — SW1 da `enable secret` yo'q (2-qadam o'tkazib yuborilgan).

### 8-qadam. Boshqa tarmoqdan — default gateway (sl. 21–22)

1. PC2 → Command Prompt → `ping 192.168.10.1` — javob bor (router). `ping 192.168.10.2` — `Request timed out.` "PC0 dan switch'ga ping bor edi. PC2 dan nega yo'q?" Chatdan javob kuting.
2. SW1:

```
SW1(config)#ip default-gateway 192.168.10.1
```

3. PC2 → `ping 192.168.10.2` → `Reply ... TTL=254` (birinchisi timeout bo'lishi mumkin). "Switch javobni qaytarish yo'lini endi biladi. TTL 254 — javob bitta routerdan o'tdi." Vaqt bo'lsa: PC2 → `telnet 192.168.10.2` — ishlaydi.

So'rovnoma 3 (sl. 23) — javob **D**.

### 9-qadam. SSH (sl. 24–27)

1. PC0 → `ssh -l admin 192.168.10.1` → `% Connection refused by remote host`. "`-l` — kichik L harfi: login, ya'ni foydalanuvchi nomi."
2. R1 (`configure terminal` dan):

```
R1(config)#enable secret class
R1(config)#ip domain-name fstu.uz
R1(config)#crypto key generate rsa general-keys modulus 1024
The name for the keys will be: R1.fstu.uz

% The key modulus size is 1024 bits
% Generating 1024 bit RSA keys, keys will be non-exportable...[OK]
%SSH-5-ENABLED: SSH 1.99 has been enabled
R1(config)#username admin secret cisco123
R1(config)#line vty 0 4
R1(config-line)#login local
R1(config-line)#transport input ssh
R1(config-line)#exit
R1(config)#ip ssh version 2
R1(config)#end
R1#copy running-config startup-config
```

Kalit nomi `R1.fstu.uz` — hostname va domen birlashadi. "Shuning uchun SSH'dan oldin nom kerak edi."
Kalit yaratish bir-ikki soniya oladi. Oddiy `crypto key generate rsa` yozsangiz, so'raydi: `How many bits in the modulus [512]:` → `1024`. Enter bosib yuborsangiz 512 bo'ladi va `ip ssh version 2` xato beradi — buyruqni qayta yozib, 1024 bering (`Do you really want to replace them? [yes/no]:` → `yes`).

3. PC0 → `ssh -l admin 192.168.10.1` → `Password:` `cisco123` → `R1>` → `enable` → `class` → `R1#`. `exit` — chiqish.
4. Vaqt bo'lsa: PC0 → `telnet 192.168.10.1` — kirib bo'lmaydi: `transport input ssh` Telnet'ni yopdi.

### 10-qadam. Port security (sl. 28–30)

1. Holatni ko'rsating: PC0 kabelini o'chiring (o'ngdagi **Delete** asbobi yoki kabelni bosib **Delete** tugmasi). **Copper Straight-Through** bilan Laptop0 **FastEthernet0** → SW1 **FastEthernet0/1**. Uch yashil bo'lishini kuting (Fast Forward Time). Laptop0 → Command Prompt → `ping 192.168.10.1` — javob bor. "Begona noutbuk ishlayapti, switch hech narsa demadi."
2. Laptop0 kabelini o'chiring, PC0 ni yana **Fa0/1** ga ulang.
3. SW1:

```
SW1(config)#interface fa0/1
SW1(config-if)#switchport mode access
SW1(config-if)#switchport port-security
SW1(config-if)#switchport port-security maximum 1
SW1(config-if)#switchport port-security mac-address sticky
SW1(config-if)#switchport port-security violation shutdown
SW1(config-if)#end
```

4. PC0 → `ping 192.168.10.1` (switch PC0 ning MAC'ini shu paytda eslab qoladi). SW1 → `show port-security interface fa0/1`: `Port Status : Secure-up`, `Sticky MAC Addresses : 1`.
5. PC0 kabelini o'chiring, Laptop0 ni **Fa0/1** ga ulang, Laptop0 → `ping 192.168.10.1` → `Request timed out.` SW1 oynasida log chiqadi (taxminan): `%PM-4-ERR_DISABLE: psecure-violation error detected on Fa0/1, putting Fa0/1 in err-disable state` va `%PORT_SECURITY-2-PSECURE_VIOLATION: Security violation occurred, caused by MAC address ... on port FastEthernet0/1.` Uch qizil.
6. SW1 → `show port-security interface fa0/1`: `Port Status : Secure-shutdown`, `Security Violation Count : 1`, `Last Source Address:Vlan` — noutbukning MAC manzili.
7. `show running-config` → `interface FastEthernet0/1` ostida `switchport port-security mac-address sticky 00xx.xxxx.xxxx` — PC0 ning MAC manzili.
8. Qayta yoqish (sl. 30): Laptop0 kabelini o'chiring, PC0 ni Fa0/1 ga ulang, keyin

```
SW1#configure terminal
SW1(config)#interface fa0/1
SW1(config-if)#shutdown
SW1(config-if)#no shutdown
SW1(config-if)#end
```

PC0 → `ping 192.168.10.1` — yana ishlaydi. Oxirida `copy running-config startup-config`.

So'rovnoma 4 (sl. 31) — javob **C**.

---

## Kutilmagan holatlar

| Ekranda | Nima bo'ldi | Nima qilasiz |
|---|---|---|
| `% Invalid input detected at '^' marker.` | Xato yozilgan yoki boshqa rejimda | Taklifnomaga qarang (`>`, `#`, `(config)#`). `(config)#` da `show` ishlamaydi — `do show …` |
| `Translating "..."...domain server` | Xato so'z, `no ip domain-lookup` yo'q | Kuting (bir necha soniya) |
| `% Ambiguous command` | Qisqartma juda qisqa | Yana bir-ikki harf |
| `% Incomplete command.` | Buyruq chala | Davomini yozing (`ip address` + manzil + maska) |
| Paste'dan keyin `Password:` dagi qator ketib qoldi | Nusxalangan qator parol deb olindi | Enter → `% Bad secrets` bo'lsa ham qaytadan `enable` va parolni o'zingiz yozing |
| `[yes/no]` savoli | Routerning birinchi ishga tushishi | `no` |
| Uch to'q sariq, ping yo'q | Switch porti hali tayyorlanyapti | **Fast Forward Time** yoki 30 soniya kuting |
| `% Please define a hostname other than Router.` | SSH'dan oldin hostname berilmagan | `hostname R1`, keyin kalit |
| `% Please define a domain-name first.` | Domen yo'q | `ip domain-name fstu.uz` |
| `%Please create RSA keys (of atleast 768 bits size) to enable SSH v2.` | Kalit 512 bit yoki yo'q | Kalitni 1024 bilan qayta yarating |
| `% Connection refused by remote host` (SSH) | Kalit, domen yoki `transport input ssh` yo'q | 9-qadamni qayta tekshiring |
| `% Login invalid` | Foydalanuvchi nomi yoki parol xato | `admin` / `cisco123` (katta-kichik harf farq qiladi) |
| `Command rejected: FastEthernet0/1 is a dynamic port.` | `switchport mode access` yozilmagan | Avval `switchport mode access` |
| Laptop0 ulanganda ham port o'chmadi | Port security yoqilmagan yoki PC0 dan ping qilinmagan | `show port-security interface fa0/1` |
| Fa0/1 qayta yoqilgach yana o'chdi | Laptop0 hali ulangan | Avval PC0 ni qayta ulang, keyin `shutdown` / `no shutdown` |
| Hech narsa ishlamayapti, vaqt ketyapti | — | `3-amaliy_tayyor.pkt` ni oching va tayyor holatni ko'rsating |
