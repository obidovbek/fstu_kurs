# KT 2-amaliy — o'qituvchi uchun tayyorgarlik matni

Bu matn sizning o'zingiz uchun, talabalarga berilmaydi. Maqsad — ertangi darsda hisoblarni bemalol tushuntirish va router namoyishida nima nega bo'layotganini bilib turish.

Bugun kechqurun shunday qiling:
1. Shu matnni o'qing — 30–40 daqiqa. 4–6-bo'limlardagi misollarni qog'ozda o'zingiz yechib ko'ring.
2. `konspekt.md` dagi 1–4-qadamlarni Packet Tracer'da bir marta bajaring va `namoyish_2-amaliy.pkt` deb saqlang — 25 daqiqa.
3. Sl. 9 dagi jadvalni qog'ozga yozib qo'ying. Ertaga darsdan oldin faqat `yoriqnoma.pdf` ni ko'rib chiqasiz.

Jadvalda shanba 13:00 da kurs 35 (D7, D5, D3, rus tilida) 2-ma'ruzasi ham bor — shu dars bilan ustma-ust. Qaysi birini boshqa vaqtga ko'chirishni oldindan hal qiling.

---

## 1. Bugungi dars nima haqida

Kechagi amaliyotda hamma kompyuter bitta tarmoqda edi: 192.168.1.1 … 192.168.1.4, bitta switch. Bugun ikki qadam oldinga yuramiz:

| Savol | Javob | Darsda qayerda |
|---|---|---|
| IP manzilning qaysi qismi "tarmoq"? | Buni maska (prefiks) aytadi | sl. 4–7 |
| Bitta katta tarmoqni qanday bo'laklarga bo'lamiz? | Blok hajmi bilan qadam tashlab | sl. 8–12 |
| Bir bo'lakdagi kompyuter boshqa bo'lakdagisiga qanday yetadi? | Router orqali; kompyuterda router manzili — gateway | sl. 13–20 |

Vaqtingiz juda kam bo'lsa, mana shu beshta narsani biling — darsni o'tasiz:
1. IPv4 manzil — 4 ta son, har biri 0–255 (8 bit), jami 32 bit.
2. Prefiks — maskadagi birlar soni: /24 = 255.255.255.0, /26 = 255.255.255.192.
3. Blok = 256 − maskaning oxirgi soni. Hostlar (kompyuterlar uchun manzillar) = blok − 2.
4. Qism tarmoqlar blok qadami bilan boshlanadi: /26 da 0, 64, 128, 192. Har blokning birinchi manzili — tarmoq manzili, oxirgisi — broadcast.
5. Boshqa tarmoqqa paket router orqali o'tadi. Kompyuterdagi Default Gateway — routerning shu tarmoqqa qaragan interfeysi manzili.

---

## 2. Ikkilik sanoq — faqat kerakli qismi

Kompyuter IP manzilni to'rtta son sifatida emas, 32 ta nol va bir sifatida ko'radi. Har bir son — 8 ta bit.

Eng oson tushuntirish — **8 ta chiroq**. Har chiroqning o'z qiymati bor: 128, 64, 32, 16, 8, 4, 2, 1. Yongan chiroq — 1, o'chgani — 0. Son — yongan chiroqlar qiymatlarining yig'indisi.
- `11000000` → 128 + 64 = **192**
- `10101000` → 128 + 32 + 8 = **168**
- `11111111` → hammasi yongan = **255**. Shuning uchun IP'dagi son 255 dan oshmaydi.

Teskarisi — o'nlikdan ikkilikka: chapdan boshlab "sig'adimi?" deb so'raymiz. 200 ni olaylik: 128 sig'adi (qoldi 72) → 1; 64 sig'adi (qoldi 8) → 1; 32 sig'maydi → 0; 16 → 0; 8 sig'adi (qoldi 0) → 1; qolganlari 0. Natija: `11001000`.

Darsda chatga beriladigan savollar va javoblari: `11100000` = 128 + 64 + 32 = **224**; 200 = **11001000**.

Talabalarni ikkilikda uzoq ushlab turmang. Ular bitta narsani tushunsa yetarli: maskadagi 128, 192, 224, 240, 248, 252 sonlari qayerdan keladi — bu chapdan ketma-ket yongan chiroqlar:

| Chiroqlar | Son | Prefiks (to'rtinchi sonda nechta bir + 24) |
|---|---|---|
| 10000000 | 128 | /25 |
| 11000000 | 192 | /26 |
| 11100000 | 224 | /27 |
| 11110000 | 240 | /28 |
| 11111000 | 248 | /29 |
| 11111100 | 252 | /30 |

---

## 3. Maska va prefiks

Kechagi darsda o'xshatish bor edi: IP manzilning boshi — mahalla nomi, oxiri — uy raqami. Maska shu ikkisining **chegarasi qayerda** ekanini aytadi. Maskadagi birlar — tarmoq (mahalla) qismi, nollar — kompyuter (uy) qismi.

- `255.255.255.0` — 24 ta bir, keyin 8 ta nol. Chegara uchinchi sondan keyin. Qisqa yozuvi **/24**.
- `255.255.255.192` — 26 ta bir. Chegara to'rtinchi sonning ichida: uning chapdagi 2 biti ham tarmoqqa tegishli. Qisqa yozuvi **/26**.

Prefiks (/26) va maska (255.255.255.192) — bitta narsaning ikki xil yozuvi. Hujjatlarda va testlarda prefiks ishlatiladi, Packet Tracer va Windows'da esa maska yoziladi.

**Hostlar soni.** Kompyuter qismida n ta bit bo'lsa, 2ⁿ xil manzil bor. Ulardan ikkitasi band: hammasi nol — tarmoq manzili, hammasi bir — broadcast. Shuning uchun kompyuterlarga **2ⁿ − 2** ta manzil qoladi, n = 32 − prefiks.
- /24: n = 8 → 256 − 2 = 254
- /26: n = 6 → 64 − 2 = 62
- /30: n = 2 → 4 − 2 = 2 (ikki router orasidagi ulanish uchun — 5-amaliyda)

Hayotiy o'xshatish talabalar uchun: **ko'p qavatli uy**. 256 xonadonli uyni 4 ta podyezdga bo'ldik — har birida 64 ta xonadon. Podyezd — qism tarmoq. Har podyezdning birinchi raqami — podyezdning nomi (tarmoq manzili), oxirgisi — podyezddagi e'lonlar taxtasi, hammaga xabar (broadcast). Odamlar (kompyuterlar) orasidagi raqamlarda yashaydi.

---

## 4. Jadval va hisoblash usuli

Darsdagi hamma hisob sl. 9 dagi jadvaldan qilinadi:

| Prefiks | Maska | Blok | Hostlar |
|---|---|---|---|
| /24 | 255.255.255.0 | 256 | 254 |
| /25 | 255.255.255.128 | 128 | 126 |
| /26 | 255.255.255.192 | 64 | 62 |
| /27 | 255.255.255.224 | 32 | 30 |
| /28 | 255.255.255.240 | 16 | 14 |
| /29 | 255.255.255.248 | 8 | 6 |
| /30 | 255.255.255.252 | 4 | 2 |

Ikkita qoida: **blok = 256 − maskaning oxirgi soni** va **hostlar = blok − 2**. Jadvalni yodlash shart emas — bitta qatordan qolganini topish mumkin, blok har qatorda ikki marta kichrayadi.

**"Bu manzil qaysi tarmoqda?" degan savol** — yakuniy testning sevimli savoli. Usul doim bir xil:
1. Prefiksdan blokni toping.
2. Blokka karrali sonlarni yozing: 0, blok, 2 × blok, …
3. IP'ning oxirgi sonidan kichik yoki teng bo'lgan eng kattasi — tarmoq manzili.
4. Tarmoq + blok − 1 — broadcast. Orasidagilar — hostlar.

Misollar (o'zingiz yechib, keyin tekshiring):
- 192.168.10.100/26 → blok 64 → 0, 64, 128 → **tarmoq .64**, broadcast .127, hostlar .65–.126.
- 192.168.5.200/28 → blok 16 → … 176, 192, 208 → **tarmoq .192**, broadcast .207, hostlar .193–.206.
- 10.0.0.45/27 → blok 32 → 0, 32, 64 → **tarmoq 10.0.0.32**, broadcast 10.0.0.63.
- 172.16.1.130/25 → blok 128 → 0, 128 → **tarmoq 172.16.1.128**, broadcast 172.16.1.255.

Bizning hamma masalalarda prefiks /24 dan katta, ya'ni faqat to'rtinchi son o'zgaradi. Talaba /20 haqida so'rasa: g'oya xuddi shu, faqat hisob uchinchi sonda bo'ladi (/20 da uchinchi sonda blok 16). Darsda bunga kirmang.

---

## 5. Teng qismlarga bo'lish

Darsdagi misol: 192.168.10.0/24 ni 4 ta teng qismga bo'lamiz.
1. 256 : 4 = 64 → har qismda 64 ta manzil.
2. Jadvalda blok 64 — **/26**, maska 255.255.255.192.
3. Qismlar 64 qadam bilan: .0, .64, .128, .192.
4. Har qismning broadcast'i — keyingi qism boshidan bitta kam: .63, .127, .191, .255.

| Qism | Tarmoq manzili | Hostlar | Broadcast |
|---|---|---|---|
| 1 | 192.168.10.0/26 | .1 – .62 | .63 |
| 2 | 192.168.10.64/26 | .65 – .126 | .127 |
| 3 | 192.168.10.128/26 | .129 – .190 | .191 |
| 4 | 192.168.10.192/26 | .193 – .254 | .255 |

Qismlar soni doim 2 ning darajasi bo'ladi: 2, 4, 8, 16. Talaba "3 ta teng qism kerak" desa: "4 ga bo'lamiz, bittasi zaxirada qoladi." Har qo'shimcha bit qismlar sonini ikki barobar oshiradi: /25 — 2 ta, /26 — 4 ta, /27 — 8 ta, /28 — 16 ta.

---

## 6. VLSM — har bo'limga keragicha

Teng bo'lishning kamchiligi: bo'limlar har xil bo'ladi. Birida 50 kishi, birida 10 — ikkalasiga 64 tadan bersak, kichigida 50 ta manzil bekor turadi. VLSM (Variable Length Subnet Mask — o'zgaruvchan uzunlikdagi maska) — har bo'limga o'ziga yetadigan blok berish.

Uch qoida:
1. **Kattasidan boshlang.** Bo'limlarni kompyuterlar soni bo'yicha kamayish tartibida yozing.
2. **Jadvaldan blok tanlang:** kompyuterlar + 1 (router ham manzil oladi) sig'adigan eng kichik blok.
3. **Manzillarni ketma-ket bering:** har keyingi bo'lim oldingisi tugagan joydan boshlanadi.

Darsdagi misol — 192.168.20.0/24, A bo'limda 50, B da 25, C da 10 ta kompyuter:
- A: 50 + 1 = 51 → 64 lik blok (/26) → .0 – .63
- B: 25 + 1 = 26 → 32 lik blok (/27) → .64 – .95
- C: 10 + 1 = 11 → 16 lik blok (/28) → .96 – .111
- .112 dan .255 gacha bo'sh — kelajakdagi bo'limlar uchun.

**Nega kattasidan?** Har blok faqat o'z hajmiga karrali sondan boshlanishi mumkin: 64 lik blok — 0, 64, 128, 192 dan; 32 lik — 0, 32, 64, 96 … dan. Kattasidan boshlasangiz, keyingi kichik blok doim to'g'ri joyga tushadi. Kichigidan boshlasangiz (masalan, 16 lik blok .0 – .15), keyingi 64 lik blok .16 dan boshlana olmaydi — .64 gacha sakrash kerak bo'ladi va orada joy bekor qoladi. Talabalar shu xatoni ko'p qiladi.

Topshiriqdagi bitta variantni o'zingiz yechib ko'ring. N = 17 (oxirgi raqam 7): 70, 26, 13 ta kompyuter.
- A: 71 → 128 (/25) → 192.168.17.0/25, router .1, oxirgi host .126, broadcast .127
- B: 27 → 32 (/27) → 192.168.17.128/27, router .129, oxirgi .158, broadcast .159
- C: 14 → 16 (/28) → 192.168.17.160/28, router .161, oxirgi .174, broadcast .175

Hamma 10 qatorning kaliti `yoriqnoma.pdf` 2-betida va shu matnning 10-bo'limida.

---

## 7. Klasslar va xususiy manzillar (test uchun)

1981-yilda manzillar qat'iy klasslarga bo'lingan edi — tarmoq hajmi birinchi songa qarab aniqlanardi:

| Klass | Birinchi son | Odatiy maska | Bir tarmoqda hostlar |
|---|---|---|---|
| A | 1 – 126 | 255.0.0.0 (/8) | 16 777 214 |
| B | 128 – 191 | 255.255.0.0 (/16) | 65 534 |
| C | 192 – 223 | 255.255.255.0 (/24) | 254 |
| D | 224 – 239 | — | multicast (guruhga yuborish) |
| E | 240 – 255 | — | tajriba uchun |

127 hech qaysi klassga kirmaydi: 127.0.0.1 — kompyuterning o'zi (localhost). Klasslar isrofgar edi (100 kishilik firmaga 254 yoki 65 534 manzil), shuning uchun 1993-yildan beri **klasssiz manzillash (CIDR)** ishlatiladi — prefiks istalgan uzunlikda bo'ladi. Bugun biz aynan shuni qilamiz: C klassdagi 192.168.10.0 ni /26 larga bo'lamiz. Packet Tracer esa maskani hali ham eski klass qoidasi bilan avtomatik qo'yadi (192 → /24) — darsdagi asosiy tuzoq shu.

**Xususiy manzillar** — uy, ofis, universitet ichida ishlatish uchun ajratilgan, Internetda yo'q:
- 10.0.0.0 – 10.255.255.255
- 172.16.0.0 – 172.31.255.255
- 192.168.0.0 – 192.168.255.255

Uydagi Wi-Fi router hamma telefonlarga xususiy manzil beradi, Internetga esa bitta umumiy (tashqi) manzil bilan chiqaradi. Bu almashtirish NAT deyiladi (6-amaliyda). Talaba 169.254.x.x manzilni ko'rsa — kompyuter DHCP'dan manzil ololmagan va o'ziga o'zi vaqtinchalik manzil bergan.

---

## 8. Router va default gateway

**Kompyuter qanday qaror qiladi.** Paket jo'natishdan oldin kompyuter o'z IP va maskasiga qarab tekshiradi: qabul qiluvchi mening tarmog'imdami?
- **Ha** — kechagidek: ARP bilan uning MAC manzilini so'raydi va switch orqali to'g'ridan-to'g'ri yuboradi.
- **Yo'q** — paketni Default Gateway'ga, ya'ni routerga beradi. Buning uchun ARP bilan routerning MAC manzilini so'raydi.

Router paketni oladi, qabul qiluvchi IP'ga qaraydi, o'z jadvalidan qaysi interfeysi orqasida shu tarmoq borligini topadi va o'sha interfeysdan chiqaradi. Kerak bo'lsa, u tomonda ham ARP qiladi.

O'xshatish: **mahalla darvozasi**. Bir mahalla ichida qo'shningiznikiga to'g'ridan-to'g'ri borasiz. Boshqa mahallaga borish uchun darvozadan chiqasiz — darvozaning qayerdaligini bilmasangiz, mahalladan chiqolmaysiz. Gateway — o'sha darvoza. Talabalar uchun yana biri: **pochta bo'limi**. Xatni boshqa shaharga o'zingiz olib bormaysiz, pochtaga topshirasiz.

**Gateway qanday manzil?** Routerning **shu tarmoqqa qaragan** interfeysi manzili. Chap tarmoqdagi kompyuterlar uchun — 192.168.10.1, o'ng tarmoqdagilar uchun — 192.168.10.65. Odatda tarmoqning birinchi host manzili beriladi — bu qoida emas, odat, lekin hamma shunday qilgani uchun adashish kamayadi. Eng ko'p xato: o'ng tarmoqdagi kompyuterga .1 ni yozish. .1 boshqa tarmoqda — kompyuter unga yeta olmaydi.

**TTL.** Kechagi darsda ping TTL=128 ko'rsatgan edi. Har bir router paketni uzatishdan oldin TTL'dan 1 ayiradi. Bugun PC2 dan qaytgan javob bitta routerdan o'tadi — TTL=127. Bu "paket router orqali o'tdi" degan isbot, talabalarga albatta ko'rsating.

**MAC va IP.** Router orqali o'tganda paketning IP manzillari (kimdan, kimga) o'zgarmaydi, MAC manzillar esa har tarmoqda yangilanadi: chap tarmoqda "PC0 → router", o'ng tarmoqda "router → PC2". O'xshatish: xat (IP) bir xil, lekin har shaharda uni boshqa pochtachi (MAC) olib boradi. Vaqt ortsa Simulation'da ko'rsatish mumkin.

**Nega router portlari o'chiq keladi?** Switch bitta tarmoq ichida ishlaydi, portini darhol yoqsa xavf yo'q. Router esa tarmoqlarni bir-biriga ulaydi — sozlanmagan holda ulab yuborishi xavfli. Shuning uchun uning portlari `shutdown` holatida keladi va ularni ataylab yoqish kerak (`no shutdown` yoki Port Status: On).

**2911 nima?** Cisco'ning ofislar uchun routeri. Unda uchta GigabitEthernet port bor: Gig0/0, Gig0/1, Gig0/2. Namoyishda ikkitasini, topshiriqda uchalasini ishlatamiz. 1941 da faqat ikkita port bor — talabalar topshiriqda 1941 olsa, uchinchi LAN'ga port yetmaydi.

Kabel: router — switch **to'g'ri** (Straight-Through), chunki ular har xil guruhda (kechagi qoida). Router — kompyuter bevosita ulansa, kross bo'lardi.

---

## 9. Namoyish — har qadam nega shunday

**Config yorlig'i yoki CLI?** Bugun routerni Config yorlig'i (grafik oyna) orqali sozlaymiz — bu oson va xato kam. Pastdagi **Equivalent IOS Commands** oynasi biz bosgan har narsani router buyrug'i sifatida ko'rsatadi:

```
Router(config)#interface GigabitEthernet0/0
Router(config-if)#no shutdown
Router(config-if)#ip address 192.168.10.1 255.255.255.192
```

Bu 3-amaliyga ko'prik: o'sha darsda shu buyruqlarni CLI'da qo'lda yozamiz. Talaba so'rasa, CLI'dagi to'liq yo'l:

```
Router>enable
Router#configure terminal
Router(config)#interface g0/0
Router(config-if)#ip address 192.168.10.1 255.255.255.192
Router(config-if)#no shutdown
Router(config-if)#exit
```

**Maska tuzog'i.** Subnet Mask katagini bosganda Packet Tracer 192.168… uchun 255.255.255.0 ni o'zi qo'yadi. Routerda ham, kompyuterda ham uni o'chirib 255.255.255.192 yozish kerak. Talabalarning yarmi shu yerda xato qiladi. Qizig'i, ba'zan noto'g'ri maska bilan ham ping o'tib ketadi (router qo'shni tarmoq nomidan ARP'ga javob beradi — buni proxy ARP deyiladi). Shuning uchun natijaga emas, sozlamaga qarab tekshiring: topshiriqni baholashda .pkt fayldagi maskani ko'ring.

**Gateway'siz ping — ataylab.** PC0 ga avval gateway yozmaymiz. `ping 192.168.10.3` (o'z tarmog'i) ishlaydi, `ping 192.168.10.66` (boshqa tarmoq) — `Request timed out`. Chatga so'rang: "Kabel bor, IP bor, router yoniq — nega ishlamayapti?" Bir-ikki kishi "gateway" deb yozadi. Keyin gateway'ni yozib, qayta ping qilasiz — ishlaydi. Bu darsning eng esda qoladigan joyi, uni shoshirmang.

**Birinchi ping'dagi timeout.** Gateway yozilgandan keyingi birinchi ping'da 1–2 qator `Request timed out` bo'lishi mumkin: avval PC0 routerning MAC manzilini, keyin router PC2 ning MAC manzilini so'raydi. Ikkinchi marta ping — 4 tadan 4.

**tracert** — paket yo'lidagi har bir routerni ko'rsatadi. 1-qator — 192.168.10.1 (router), 2-qator — 192.168.10.66 (manzilning o'zi). Ichida nima bo'ladi: kompyuter TTL=1 bilan paket yuboradi, birinchi router uni tashlab "vaqti tugadi" degan javob qaytaradi — shunday qilib u o'zini tanitadi; keyin TTL=2 bilan va hokazo. Darsda "tracert har bekatni ko'rsatadi" deyish yetarli. Windows'da xuddi shunday: `tracert google.com` — uydan Google'gacha 10–15 bekat chiqadi, talabalarga uyda sinab ko'rishni taklif qiling.

**CLI'ga kirish.** Router → CLI yorlig'i. "Would you like to enter the initial configuration dialog? [yes/no]:" chiqsa — `no`, Enter. "Press RETURN to get started" — Enter. `Router>` — oddiy rejim, `enable` dan keyin `Router#` — imtiyozli rejim (3-amaliyda batafsil).

**`show ip interface brief`** ustunlari: Interface (port), IP-Address, OK?, Method (manual — qo'lda berilgan, unset — berilmagan), Status va Protocol. `up up` — port yoqilgan va ishlayapti. `administratively down` — port o'chirilgan (shutdown), Gig0/2 ni ishlatmadik. `down` — port yoqilgan, lekin kabel yo'q yoki narigi tomoni o'chiq. Pastda `Vlan1` qatori ham chiqishi mumkin — e'tibor bermang.

**`show ip route`** — routerning yo'llar jadvali. Boshida uzun "Codes" ro'yxati chiqadi (harflar ma'nosi) — o'tkazib yuboring. "Gateway of last resort is not set" — routerning o'zida "default gateway" yo'q, ya'ni Internetga chiqish yo'li yo'q. Keyin:
- **C** (connected) — routerga bevosita ulangan tarmoq: 192.168.10.0/26 va 192.168.10.64/26.
- **L** (local) — routerning o'z manzili, /32 bitta manzil degani.

Asosiy fikr: router o'ziga ulangan tarmoqlarni o'zi biladi, biz unga hech narsa o'rgatmadik. Uzoqdagi tarmoqlarni (boshqa router orqasidagi) o'rgatish — marshrutlash, 5-amaliyning mavzusi.

---

## 10. Mustaqil ish va topshiriq

**Variant mantig'i.** Tarmoq — 192.168.N.0/24, N — jurnal raqami (har kimniki boshqa). Kompyuterlar soni — N ning oxirgi raqamiga qarab 10 qatorli jadvaldan. 10 qatorning hammasi har xil tuzilishda, ya'ni qo'shni raqamli ikki talabaning javobi bir-biriga o'xshamaydi.

**Kalit** (N o'rniga talabaning raqami qo'yiladi; manzillar to'rtinchi son bo'yicha):

| Oxirgi raqam | Kerak (A, B, C) | LAN-A | LAN-B | LAN-C |
|---|---|---|---|---|
| 0 | 100, 50, 20 | .0/25 · router .1 · br .127 | .128/26 · .129 · br .191 | .192/27 · .193 · br .223 |
| 1 | 60, 25, 12 | .0/26 · .1 · br .63 | .64/27 · .65 · br .95 | .96/28 · .97 · br .111 |
| 2 | 45, 12, 5 | .0/26 · .1 · br .63 | .64/28 · .65 · br .79 | .80/29 · .81 · br .87 |
| 3 | 100, 55, 40 | .0/25 · .1 · br .127 | .128/26 · .129 · br .191 | .192/26 · .193 · br .255 |
| 4 | 55, 28, 5 | .0/26 · .1 · br .63 | .64/27 · .65 · br .95 | .96/29 · .97 · br .103 |
| 5 | 90, 50, 12 | .0/25 · .1 · br .127 | .128/26 · .129 · br .191 | .192/28 · .193 · br .207 |
| 6 | 25, 20, 10 | .0/27 · .1 · br .31 | .32/27 · .33 · br .63 | .64/28 · .65 · br .79 |
| 7 | 70, 26, 13 | .0/25 · .1 · br .127 | .128/27 · .129 · br .159 | .160/28 · .161 · br .175 |
| 8 | 50, 40, 20 | .0/26 · .1 · br .63 | .64/26 · .65 · br .127 | .128/27 · .129 · br .159 |
| 9 | 120, 10, 5 | .0/25 · .1 · br .127 | .128/28 · .129 · br .143 | .144/29 · .145 · br .151 |

Oxirgi host = broadcast − 1. Maskalar: /25 — .128, /26 — .192, /27 — .224, /28 — .240, /29 — .248. Hammasi Python'dagi `ipaddress` moduli bilan tekshirilgan.

**Tekshirganda nimaga qarash kerak:** avval prefikslar (A, B, C ustunlari) — ular to'g'ri bo'lsa, manzillar odatda to'g'ri chiqadi. Keyin .pkt faylda: router interfeyslarining IP va maskasi, kompyuterlardagi gateway.

**Ko'chirmani sezish:** N boshqa (boshqa talabaning tarmog'i); prefikslar boshqa qatorniki; ikki ishda kompyuterlarning MAC manzillari bir xil (har kompyuter Packet Tracer'da tasodifiy MAC oladi — bir xil bo'lsa, bitta fayldan); nomlarda familiya yo'q.

LMS'ga topshiriq hali joylanmagan (matni — `topshiriq.md`). Siz ruxsat bersangiz, 12-hafta bo'limiga joylanadi. 1-amaliy topshirig'i ham shu haftada — ikkalasini alohida qo'yish yoki bitta topshiriqqa birlashtirishni siz hal qilasiz.

---

## 11. Talabalar beradigan savollar va javoblar

**"Nega 256 dan ayiramiz?"** — To'rtinchi son 0 dan 255 gacha, ya'ni 256 xil qiymat. Maska shuning bir qismini tarmoqqa oladi, qolgani — blok.

**"Nega 2 ta manzil ayriladi?"** — Birinchisi tarmoqning nomi, oxirgisi — hammaga xabar (broadcast). Ularni kompyuterga berib bo'lmaydi.

**"/31 va /32 bormi?"** — /32 — bitta manzil (show ip route'dagi L qatorlari shunday). /31 — ikki router orasidagi maxsus ulanish, kam ishlatiladi. Router–router ulanishiga odatda /30 beriladi (2 ta manzil) — 5-amaliyda.

**"Router o'rniga switch qo'ysak bo'lmaydimi?"** — Oddiy switch IP manzilga qaramaydi, faqat MAC bilan bitta tarmoq ichida ishlaydi. Tarmoqlarni ulash — routerning ishi. (Uchinchi sathli switch'lar ham bor, ular router vazifasini ham bajaradi — bu boshqa mavzu.)

**"Gateway albatta .1 bo'lishi kerakmi?"** — Yo'q, istalgan host manzil bo'lishi mumkin. Muhimi — kompyuterdagi gateway routerning shu tarmoqdagi manzili bilan bir xil bo'lsin. .1 — hamma qiladigan odat.

**"Uydagi gateway qanday?"** — Kompyuterda `ipconfig` yozing: Default Gateway odatda 192.168.1.1 yoki 192.168.0.1 — uydagi Wi-Fi router.

**"Nega VLSM kerak, hammaga /24 bersak bo'lmaydimi?"** — Xususiy manzillar ko'p, uyda bo'ladi. Lekin Internet provayderlarida haqiqiy (tashqi) manzillar juda kam va qimmat — har bittasi hisobda. Bundan tashqari, tarmoq qancha katta bo'lsa, broadcast shuncha ko'p odamga boradi.

**"Kompyuterga tarmoq manzilini bersak nima bo'ladi?"** — Packet Tracer xato oynasi chiqaradi yoki ping ishlamaydi. Haqiqiy Windows ham bunday manzilni qabul qilmaydi.

**"Packet Tracer nega maskani o'zi noto'g'ri qo'yadi?"** — U eski klass qoidasi bilan qo'yadi: 192 bilan boshlangan manzil — C klass, /24. Biz esa bo'ldik.

**"tracert nima uchun kerak?"** — Ulanish qayerda uzilganini topish uchun. Masalan, ikkinchi bekatdan keyin javob yo'q bo'lsa, muammo o'sha yerda.

**"IPv6 da ham shundaymi?"** — IPv6 128 bitli, unda manzil juda ko'p va bo'lish boshqacha. 3-ma'ruzada qisqacha ko'ramiz.

**"Hamma kompyuterlarga IP'ni qo'lda yozish shartmi?"** — Haqiqiy tarmoqda buni DHCP avtomatik qiladi (6-amaliy). Bugun qo'lda, nima bo'layotganini tushunish uchun.

Javobini bilmagan savolga: "Yaxshi savol. Hozir Packet Tracer'da sinab ko'ramiz" yoki "Aniq javobni keyingi darsda aytaman, eslatib qo'ying." Bu mutlaqo normal.

---

## 12. Biror narsa ishlamay qolsa

- **Namoyishda ping ishlamasa**, shu tartibda tekshiring: 1) router portlari yashilmi (Port Status: On); 2) routerda maska .192 mi; 3) PC'larda maska .192 mi; 4) PC0 da gateway .1, PC2 da .65 mi. Hech narsa topilmasa — zaxira faylni oching.
- **Packet Tracer qotsa** — qayta oching, File → Open → zaxira fayl.
- **Talabalar ikkilikda adashib qolsa** — to'xtamang, jadvalga o'ting: "Jadval bilan ishlash yetarli, ikkilik — jadval qayerdan kelganini tushunish uchun."
- **Vaqt yetmasa** — klasslar slaydini (sl. 6) bir og'iz gap bilan o'ting, `show ip route` ni o'tkazib yuboring, mustaqil ishni uyga qoldiring. Router namoyishini (gateway'siz va gateway bilan ping) qisqartirmang.
- **Ekran ulashish ishlamasa** — slaydlar bilan davom eting (sl. 15–19 da hamma qadam va kutilgan natijalar bor).

---

## Lug'at: o'zbekcha — inglizcha — ruscha

| O'zbekcha | Inglizcha | Ruscha |
|---|---|---|
| qism tarmoq | subnet | подсеть |
| tarmoqni bo'lish | subnetting | разбиение на подсети |
| maska | subnet mask | маска подсети |
| prefiks | prefix (CIDR) | префикс |
| tarmoq manzili | network address | адрес сети |
| broadcast manzil | broadcast address | широковещательный адрес |
| host (kompyuter manzili) | host | узел, хост |
| blok | block size | размер блока |
| ikkilik sanoq | binary | двоичная система |
| oktet (8 bit) | octet | октет |
| klassli manzillash | classful addressing | классовая адресация |
| klasssiz manzillash | classless (CIDR) | бесклассовая адресация |
| o'zgaruvchan uzunlikdagi maska | VLSM | маски переменной длины |
| xususiy manzil | private address | частный адрес |
| router, marshrutizator | router | маршрутизатор |
| asosiy shlyuz | default gateway | основной шлюз |
| interfeys | interface | интерфейс |
| marshrutlash jadvali | routing table | таблица маршрутизации |
| bevosita ulangan | directly connected | непосредственно подключённая |
| paket umri | TTL | время жизни (TTL) |
