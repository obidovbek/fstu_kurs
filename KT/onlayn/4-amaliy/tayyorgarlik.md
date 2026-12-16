# KT 4-amaliy — o'qituvchi uchun tayyorgarlik matni

Bu matn sizning o'zingiz uchun, talabalarga berilmaydi. Maqsad — har bir buyruq nima uchun yozilayotganini bilib turish, "nega?" degan savolga bemalol javob berish va Packet Tracer'da kutilmagan narsa chiqsa, sarosimaga tushmaslik.

Darsdan bir kun oldin:
1. Shu matnni o'qing — 40 daqiqa. Buyruqlarni yodlash shart emas: ular slaydlarda, `yoriqnoma.pdf` da va `buyruqlar.txt` da bor. Nima uchun yozilishini tushunsangiz yetadi.
2. `packet-tracer.md` dagi ikki "Kechqurun" bo'limini bajaring — 45 daqiqa. Bu eng muhimi: qo'l bilan bir marta yozgan buyruq ertaga ekranda tanish bo'ladi.
3. `yoriqnoma.pdf` ni chop eting yoki ikkinchi ekranga qo'ying.

Slaydlardagi va shu matndagi buyruqlar Packet Tracer 9.0.1 ning o'z buyruqlar ma'lumotnomasi bo'yicha tekshirilgan (2960 switch va 2911 router). Ekrandagi xabarlar dastur ichidagi matnlar va LMS'dagi eski 7-amaliy skrinshotlari bilan solishtirilgan. Dasturni avtomatik yurgizib bo'lmadi, shuning uchun kechqurungi mashq shart: vaqtlar va ba'zi qatorlarning joylashuvi sizda biroz boshqacha bo'lishi mumkin.

---

## 1. Bugungi dars nima haqida

3-amaliyda switch va routerni buyruq bilan sozlashni o'rgandik: rejimlar, nom, parollar, router porti. Bugun shu buyruqlar bilan tarmoqni **bo'laklarga ajratamiz**.

Darsning hikoyasi bitta binoda o'tadi. Fakultet binosi, ikki qavat. Har qavatda bitta switch, ularga dekanat xodimlari va talabalar kompyuterlari ulangan — hammasi bitta tarmoqda. Bir kuni talaba o'z kompyuteridagi IP manzilni o'zgartiradi va dekanat kompyuteriga bemalol yetib boradi. Dars shu muammoni hal qiladi. Keyin yechimdan chiqqan yangi muammoni ham:

| Savol | Javob | Slaydlar |
|---|---|---|
| Nega bitta tarmoq yomon? | Broadcast hammaga boradi; IP'ni o'zgartirib istalgan joyga kirish mumkin | 3–4 |
| Qanday ajratamiz? | VLAN: switch portlarini guruhlarga bo'lamiz | 5–10 |
| Ikki qavatdagi bitta bo'lim qanday ko'rishadi? | Switch'lar orasida trunk, 802.1Q yorlig'i | 11–15 |
| Ajratilgan bo'limlar qanday gaplashadi? | Router: bitta port, sub-interfeyslar | 16–22 |

Darsning eng muhim lahzasi — **hiyla ishlamay qolgan payt** (9-slayd). 4-slaydda talaba IP'ni o'zgartirib dekanatga yetib boradi. 9-slaydda xuddi o'sha harakat — va javob yo'q. VLAN nima uchun kerakligini talaba aynan shu ikki slayd orasida tushunadi. Shuning uchun 4-slayddan keyin PC1 ni o'zgartirilgan manzil bilan qoldirasiz.

Vaqtingiz juda kam bo'lsa, mana shu beshta narsani biling — darsni o'tasiz:
1. VLAN — switch portlarini alohida tarmoqlarga bo'lish. Bir VLAN'dagi kadr boshqasiga switch orqali o'tmaydi, IP manzil nima bo'lishidan qat'i nazar.
2. VLAN yaratish: `(config)#` da `vlan 10` → `name XODIMLAR`. Portni biriktirish: `interface fa0/1` → `switchport mode access` → `switchport access vlan 10`. Tekshirish: `show vlan brief`.
3. Switch'lar orasidagi kabel bir nechta VLAN'ni tashishi uchun ikkala uchida `switchport mode trunk`. Trunk'da har kadrga VLAN raqami yozilgan yorliq qo'shiladi — 802.1Q.
4. VLAN'lar orasida — router. Bitta portda bir nechta sub-interfeys: `interface g0/0.10` → `encapsulation dot1Q 10` → `ip address …`. Asosiy portga faqat `no shutdown`.
5. Switch'ning routerga qaragan porti ham trunk bo'lishi kerak. Har VLAN — o'z IP tarmog'i. Kompyuterning gateway'i — routerning shu VLAN'dagi manzili.

---

## 2. Broadcast domen: bitta «zal» (sl. 3–4)

**Broadcast nima.** Kompyuter ba'zan kimga yozayotganini bilmaydi va butun tarmoqqa "baqiradi". Eng ko'p uchraydigani — ARP. PC0 PC2 ning IP manzilini biladi (192.168.10.12), lekin kadr yuborish uchun uning MAC manzili kerak. Shuning uchun PC0 qabul qiluvchisi `FFFF.FFFF.FFFF` bo'lgan kadr yuboradi: "192.168.10.12 kimda? MAC manzilingizni ayting". Bu — broadcast, ya'ni hammaga. Switch bunday kadrni kelgan portidan boshqa hamma portiga tarqatadi. Har bir kompyuter uni ochib o'qiydi, kerakli bittasi javob beradi, qolganlari tashlab yuboradi. DHCP ham shunday boshlanadi: yangi ulangan kompyuter "menga manzil beradigan server bormi?" deb hammaga so'raydi.

**Broadcast domen** — bitta broadcast yetib boradigan hudud. Slayddagi taqqoslash — to'yxona: mikrofonda "Oq Malibu egasi, mashinangizni olib qo'ying!" deyishsa, zaldagi 400 kishi eshitadi, kerakli odam esa bitta. Bir-biriga ulangan switch'lar — bitta zal: SW1 dagi PC0 ning e'loni SW2 orqali PC3 gacha boradi. Zalning devori — router: u broadcast'ni boshqa tarmoqqa o'tkazmaydi.

1-amaliyda Simulation rejimida ARP'ni ko'rgan edik: konvert hamma kompyuterga borgan edi. Talabalarga shuni eslating. Vaqt bo'lsa, `packet-tracer.md` dagi 0-qadamda buni bugungi tarmoqda ham ko'rsatasiz.

**Bitta katta zalning uchta kamchiligi:**
- **Shovqin.** Kompyuter qancha ko'p bo'lsa, e'lon shuncha ko'p. 500 kompyuterli tarmoqda har bir kompyuter boshqalarning yuzlab keraksiz e'lonini ochib ko'radi.
- **Xavfsizlik.** Talaba kompyuteri dekanat bilan bitta zalda: e'lonlarni eshitadi va dekanatga to'g'ridan-to'g'ri yoza oladi. 4-slayddagi hiyla shunga asoslangan.
- **Bitta nosoz kompyuter hammani to'xtatadi.** Tarmoq kartasi buzilib, to'xtovsiz broadcast yubora boshlasa (broadcast bo'roni), zaldagi hamma kompyuter sekinlashadi. Zal kichik bo'lsa, zarar ham kichik.

**Hiyla nima uchun ishlaydi (sl. 4).** PC1 talabalar tarmog'ida, manzili 192.168.20.11. Dekanatdagi PC0 ga (192.168.10.10) ping qilsa — javob yo'q. Kompyuter bu manzilni boshqa tarmoq deb biladi va paketni gateway'ga beradi, router esa hali sozlanmagan. Talaba IP Configuration'da manzilini 192.168.10.50 ga o'zgartiradi. Endi PC1 o'zini xodimlar tarmog'ida deb hisoblaydi va PC0 ga to'g'ridan-to'g'ri ARP so'rovi yuboradi. Switch esa IP manzillarga umuman qaramaydi — u faqat MAC manzillar bilan ishlaydi (2-sath qurilmasi). Uning uchun hamma bitta zalda: so'rov PC0 ga yetib boradi, PC0 javob beradi.

Slayddagi xulosa: **IP manzil — kompyuterdagi yozuv**, uni kompyuter egasi o'zgartiradi. Ajratishni kompyuterga ishonib bo'lmaydi, u switch'ning portida bo'lishi kerak: "bu rozetka — talabalar tarmog'i, unga nima ulansa ham".

Talaba so'rashi mumkin: "Windows'da IP'ni o'zgartirishni taqiqlab qo'ysa-chi?" Javob: talaba o'z noutbukini olib kelsa-chi? Yotoqxonadagi rozetkaga o'z routerini ulasa-chi? Kompyuter — talabaniki, switch — universitetniki. Nazorat universitetning qurilmasida bo'lishi kerak.

---

## 3. VLAN nima (sl. 5)

**VLAN** (Virtual Local Area Network — virtual lokal tarmoq) — switch portlarini guruhlarga bo'lish. Har guruh o'zini alohida switch'dek tutadi: kadr, jumladan broadcast ham, faqat o'z guruhidagi portlarga boradi. "Virtual" degani: tashqaridan switch bitta, ichidan bir nechta.

Slayddagi taqqoslash — Telegram guruhlari: telefon bitta, guruhlar ko'p; «Dekanat xodimlari» guruhidagi xabarni «Talabalar» guruhi ko'rmaydi. Yana bir misol — ko'p qavatli uy: bino bitta, podyezdlar alohida. Bir podyezddan ikkinchisiga ichkaridan o'tib bo'lmaydi — tashqariga, hovliga chiqish kerak. Hovli — router. Bu misol 16-slaydda ham asqotadi: "podyezdlar orasida yurish uchun hovli kerak".

**VLAN raqamlari:**
- 1–4094 — ishlatiladi. Raqam 12 bitda yoziladi (14-slayd): 2¹² = 4096, ikkita chekka qiymat (0 va 4095) band.
- **VLAN 1** — standart (default). Yangi switch'da hamma port shu yerda. Uni o'chirib ham, nomini o'zgartirib ham bo'lmaydi.
- 1002–1005 — eski texnologiyalar (FDDI, Token Ring) uchun zaxira. `show vlan brief` da ko'rinadi, ularga tegmaymiz.
- 1006–4094 — "kengaytirilgan" diapazon. Packet Tracer'dagi 2960 faqat 1–1005 ni qabul qiladi. Shuning uchun uy vazifasida raqamlar 100+N, 200+N, 300+N — har qanday jurnal raqamida 1005 dan oshmaydi.

**Har VLAN — o'z IP tarmog'i.** VLAN 2-sathda ishlaydi, lekin amalda har VLAN'ga alohida IP tarmoq beriladi: VLAN 10 — 192.168.10.0/24, VLAN 20 — 192.168.20.0/24. Uchinchi raqamni VLAN raqami bilan bir xil qilish — adminlarning eski odati: manzilga qarab bo'limni darrov bilasiz.

**Hayotda qayerda.** Katta tashkilotda odatda o'qituvchilar, talabalar, buxgalteriya, videokuzatuv kameralari, IP-telefonlar va mehmonlar Wi-Fi'i — har biri alohida VLAN'da. Bankda kassa kompyuterlari va bankomatlar mijozlar Wi-Fi'idan VLAN bilan ajratilgan. Kafedagi "Guest" Wi-Fi ham odatda alohida VLAN. Talabalarga shunday ayting: "Ko'p universitetlarda Wi-Fi'ga ulangan talaba serverlarni ko'rmaydi — chunki u boshqa VLAN'da."

VLAN — xavfsizlikning birinchi pog'onasi, oxirgisi emas. U bo'limlarni ajratadi, lekin bo'lim ichidagi talabani boshqa talabadan himoya qilmaydi. Bu ish uchun boshqa vositalar bor (3-amaliydagi port security, 6-amaliydagi ACL).

---

## 4. VLAN yaratish va access portlar (sl. 6–10)

**VLAN yaratish:**
```
SW1(config)#vlan 10
SW1(config-vlan)#name XODIMLAR
SW1(config-vlan)#exit
```
`vlan 10` global sozlash rejimida yoziladi. Taklifnoma `(config-vlan)#` bo'ladi: "VLAN ichidamiz". `name` ixtiyoriy, lekin `show vlan brief` da `VLAN0010` dan ko'ra `XODIMLAR` tushunarliroq. Nomda bo'sh joy bo'lmasin.

`show vlan brief` ning ustunlari: VLAN raqami, nomi, holati (`active`) va unga biriktirilgan **access** portlar. 6-slaydda hamma port VLAN 1 da, 7-slaydda VLAN'lar bor, lekin bo'sh. Bu — talabalar ko'p chalkashtiradigan joy: VLAN yaratish portni hech qayerga ko'chirmaydi. VLAN yaratish va portni biriktirish — ikki alohida qadam.

**VLAN ro'yxati qayerda saqlanadi.** Switch VLAN'larni flash xotiradagi alohida faylda — `vlan.dat` da saqlaydi, running-config'da emas. Shuning uchun `show running-config` da `vlan 10` qatori ko'rinmasligi mumkin. Tekshirish uchun doim `show vlan brief` — uy vazifasini tekshirganda ham.

**VLAN'ni o'chirish:** `no vlan 10`. Ehtiyot bo'ling: shu VLAN'dagi portlar VLAN 1 ga qaytmaydi. Ular o'chirilgan VLAN'da qolib ketadi va ishlamaydi, toki ularni boshqa VLAN'ga biriktirmaguningizcha. Talaba "VLAN'ni o'chirib qayta yaratdim, endi port ishlamayapti" desa — portga `switchport access vlan` ni qayta yozsin. VLAN 1 ni o'chirishga switch ruxsat bermaydi ("default VLAN may not be deleted" mazmunidagi xabar).

**Access port:**
```
SW1(config)#interface fa0/1
SW1(config-if)#switchport mode access
SW1(config-if)#switchport access vlan 10
```
- `switchport mode access` — "bu port faqat bitta VLAN'niki, unga kompyuter ulanadi". 3-amaliyda port security'dan oldin ham shu buyruqni yozgan edik.
- `switchport access vlan 10` — "o'sha bitta VLAN — 10".

Talaba so'raydi: "Birinchi buyruqsiz ham ishlaydi-ku?" To'g'ri, ko'pincha ishlaydi. 2960 ning porti standart holatda **dynamic auto**: qarshi tomon trunk so'rasa — trunk bo'lib qoladi, so'ramasa — access bo'lib ishlaydi. Kompyuter trunk so'ramaydi, shuning uchun port access bo'ladi. Lekin kimdir shu rozetkaga trunk so'raydigan qurilma ulasa, port trunk bo'lib, hamma VLAN'ga yo'l ochiladi. Bu — "VLAN hopping" hujumining bir turi. Shuning uchun foydalanuvchi portlarida `switchport mode access` ni doim aniq yozish — yaxshi odat. Tekshirish: `show interfaces fa0/1 switchport` → `Administrative Mode: static access`.

**`% Access VLAN does not exist. Creating vlan 30`.** Portga hali yaratilmagan VLAN berilsa, switch ogohlantiradi va VLAN'ni o'zi, nomsiz (`VLAN0030`) yaratadi. Raqamni adashtirgan talaba uchun bu tuzoq: port "ishlaydi", lekin boshqa VLAN'da. `show vlan brief` da nomsiz VLAN ko'rinsa — sabab shu.

**Hiyla endi nega ishlamaydi (sl. 9).** PC1 hali 192.168.10.50 bilan. U PC0 ga ARP so'rovi yuboradi. So'rov Fa0/2 dan kiradi, Fa0/2 esa VLAN 20 da. Switch so'rovni faqat VLAN 20 portlariga tarqatadi. PC0 ning porti VLAN 10 da — so'rov unga yetmaydi. IP manzil nima bo'lishidan qat'i nazar, javob yo'q. Talaba endi IP'ni emas, kabelni boshqa rozetkaga ulashi kerak. Buning uchun esa dekanat xonasiga kirish kerak.

Sinovdan keyin PC1 ga o'z manzilini qaytarishni unutmang (192.168.20.11): darsning qolgan qismida PC1 — talabalar tarmog'ining oddiy kompyuteri.

**So'rovnoma 1 (sl. 10).** To'g'ri javob — B. A ni tanlaganlar "manzillar bitta tarmoqda" deb o'ylaydi — bu VLAN'siz to'g'ri edi. C ni tanlaganlar 3-amaliydagi port security'ni eslaydi: u begona MAC uchun portni o'chiradi. VLAN esa hech narsani o'chirmaydi, shunchaki kadrni boshqa VLAN'ga o'tkazmaydi.

---

## 5. Trunk va 802.1Q (sl. 11–15)

**VLAN'lar har switch'da alohida (sl. 11).** SW1 da yaratilgan VLAN 10 haqida SW2 hech narsa bilmaydi. Shuning uchun ikkinchi switch'da ham xuddi o'sha buyruqlar yoziladi. Raqamlar bir xil bo'lishi shart: switch'lar VLAN'ni raqami bo'yicha taniydi, nomi bo'yicha emas. Nomlar har xil bo'lsa ham ishlaydi, lekin chalkashtiradi.

Talaba so'rashi mumkin: "50 ta switch bo'lsa, 50 marta yozamizmi?" Cisco'da VLAN ro'yxatini switch'lar orasida tarqatadigan protokol bor — **VTP**. Lekin ko'p adminlar uni o'chirib qo'yadi: noto'g'ri sozlangan bitta switch butun tarmoqdagi VLAN'larni o'chirib yuborishi mumkin. Amalda buyruqlar fayldan nusxalanadi yoki maxsus dasturlar bilan avtomatlashtiriladi. Darsda biz ham shunday qilamiz — SW2 ga Paste.

**Muammo (sl. 12).** Ikkala switch'da VLAN bor, PC0 ham, PC2 ham VLAN 10 da, lekin ping yo'q. Sabab — switch'lar orasidagi kabel. SW1 ning G0/2 porti hech qayerga biriktirilmagan, demak u VLAN 1 dagi oddiy port: faqat VLAN 1 kadrlarini o'tkazadi. VLAN 10 kadri G0/2 ga umuman chiqmaydi.

Birinchi yechim — har VLAN uchun switch'lar orasiga alohida kabel: biri VLAN 10 da, biri VLAN 20 da. Ishlaydi, lekin 20 VLAN — 20 kabel va har switch'da 20 port. Ikkinchi yechim — **trunk**.

**Trunk** — bir nechta VLAN kadrlarini o'tkazadigan port (va kabel). Trunk'dan o'tayotgan har kadrga yorliq qo'shiladi: "bu kadr — VLAN 10 dan". Qabul qilgan switch yorliqqa qarab kadrni kerakli VLAN'ga chiqaradi.
```
SW1(config)#interface g0/2
SW1(config-if)#switchport mode trunk
```
SW2 da — `interface g0/1`, xuddi shu buyruq.

**Yorliq — 802.1Q (sl. 14).** IEEE 802.1Q — VLAN yorlig'ining standarti ("dot-bir-ku" yoki "dot1q" deb o'qiladi). Yorliq 4 bayt bo'lib, Ethernet kadrining ichiga, jo'natuvchining MAC manzilidan keyin qo'shiladi:
- birinchi 2 bayt — "bu kadrda yorliq bor" belgisi (0x8100);
- 3 bit — ustuvorlik: masalan, IP-telefon ovozi oddiy fayl yuklashdan oldin o'tsin;
- 1 bit — xizmat biti;
- **12 bit — VLAN raqami.** VLAN'lar soni 4094 ta bo'lishining sababi shu.

Yorliq qo'shilgach, kadr 4 baytga uzayadi va oxiridagi tekshiruv yig'indisi (FCS) qayta hisoblanadi.

Slayddagi taqqoslash — aeroportdagi bagaj lentasi. Bitta lentada har xil reys chamadonlari ketadi, har biriga reys raqami yozilgan yorliq ilingan. Yuk tashuvchi chamadonni yorliqqa qarab o'z samolyotiga qo'yadi. Trunk — lenta, 802.1Q — yorliq. Yo'lovchi yorliq bilan ishlamaydi: uni aeroport xodimi ilib, aeroport xodimi yechadi.

Kompyuter ham VLAN'dan bexabar. PC0 oddiy kadr yuboradi. SW1 kadrni trunk'ga chiqarishda yorliq qo'shadi. SW2 kadrni PC2 ning access portiga berishda yorliqni olib tashlaydi, PC2 ham oddiy kadr oladi. Qisqasi: access portda yorliq yo'q, trunk'da — bor.

**Native VLAN.** Trunk'da bitta VLAN yorliqsiz yuradi — native VLAN, standart holatda VLAN 1. Trunk'ka yorliqsiz kadr kelsa, switch uni native VLAN'niki deb hisoblaydi. Asosiy qoida: trunk'ning ikkala uchida native VLAN bir xil bo'lishi kerak. Aks holda bir tomondagi VLAN 1 kadri ikkinchi tomonda boshqa VLAN'ga tushib qoladi — VLAN'lar aralashib ketadi. Cisco qurilmalari buni sezadi va ogohlantiradi: `%CDP-4-NATIVE_VLAN_MISMATCH: Native VLAN mismatch discovered on …`. Haqiqiy tarmoqlarda native VLAN xavfsizlik uchun ishlatilmaydigan raqamga o'zgartiriladi (`switchport trunk native vlan 999`). Bugun native VLAN'ga tegmaymiz — talabalarga bitta jumla yetadi.

**DTP — switch'lar kelishib oladi.** 2960 ning porti standart holatda **dynamic auto**: o'zi trunk taklif qilmaydi, lekin qarshi tomon taklif qilsa, rozi bo'ladi. Cisco'ning bu kelishuv protokoli — DTP (Dynamic Trunking Protocol). Shuning uchun SW1 da `switchport mode trunk` yozilishi bilan SW2 ning porti ham trunk bo'lib oladi. Ping SW2 sozlanmasdan oldin ham ishlab ketishi mumkin.

| Bir uchi | Ikkinchi uchi | Natija |
|---|---|---|
| `trunk` | dynamic auto (standart) | trunk |
| `trunk` | `trunk` | trunk |
| dynamic auto | dynamic auto | access — trunk bo'lmaydi |
| `access` | `trunk` | noto'g'ri ishlaydi — rejimlar mos emas |

Yana bir rejim bor — dynamic desirable: o'zi trunk taklif qiladi. Bugun kerak emas.

Qoida: trunk'ni ikkala uchida ham aniq yozing, kelishuvga ishonmang. Router esa DTP'ni umuman bilmaydi — 19-slayddagi muammo shundan.

**`show interfaces trunk`** to'rt bo'limdan iborat:
1. `Port  Mode  Encapsulation  Status  Native vlan` → `Gig0/2  on  802.1q  trunking  1`: rejim `on` (qo'lda yoqilgan), standart 802.1q, holat `trunking`, native VLAN 1.
2. `Vlans allowed on trunk` — trunk'dan o'tishiga ruxsat berilgan VLAN'lar. Standart holatda — hammasi (Packet Tracer'da `1-1005`).
3. `Vlans allowed and active in management domain` — ulardan shu switch'da haqiqatan mavjudlari: `1,10,20`. Switch o'zida yo'q VLAN'ning kadrini trunk'dan o'tkazmaydi. Uy vazifasida bu muhim: mehmonlar VLAN'i SW1 da ham yaratilishi kerak, garchi unga mehmon kompyuteri ulanmagan bo'lsa ham.
4. `Vlans in spanning tree forwarding state and not pruned` — hozir haqiqatan kadr uzatilayotgan VLAN'lar. Bugun 3-bo'lim bilan bir xil.

Trunk port `show vlan brief` da ko'rinmaydi — u yerda faqat access portlar. "Gig0/2 yo'qoldi" degan talabaga: "xato emas, trunk'ni `show interfaces trunk` ko'rsatadi".

**So'rovnoma 2 (sl. 15).** To'g'ri javob — C, yorliqdan. B access portda to'g'ri: u yerda kadr qaysi portdan kirsa, o'sha portning VLAN'iga tegishli. Trunk portda esa bitta portdan har xil VLAN kadrlari kiradi — shuning uchun yorliq kerak. A va D ni tanlaganlarga: switch IP manzilga qaramaydi, MAC manzil esa kompyuterniki, VLAN'niki emas.

---

## 6. VLAN'lar orasida: uch yo'l (sl. 16)

Ajratdik. Endi xodim talabalar sinfidagi printerga chop eta olmaydi, talaba dekanat saytiga kira olmaydi. Lekin ba'zi aloqalar kerak. VLAN'lar — har xil IP tarmoqlar, tarmoqlar orasida paketni esa **router** o'tkazadi (3-sath). Oddiy switch buni qila olmaydi.

Router "kimni o'tkazish"ni ham hal qiladi: talabalar dekanat saytiga kirsin, lekin buxgalteriya serveriga emas. Bu — ACL, 6-amaliyda.

Uch yo'l:
1. **Har VLAN'ga alohida router porti.** Routerning G0/0 si switch'ning VLAN 10 dagi portiga, G0/1 si VLAN 20 dagi portiga ulanadi. 2-amaliydagi kabi oddiy. Kamchiligi: 2911 da uchta port bor, 20 VLAN uchun esa 20 port va 20 kabel kerak.
2. **Router-on-a-stick ("tayoqdagi router").** Router bitta kabel bilan switch'ning trunk portiga ulanadi, routerning shu bitta portida har VLAN uchun alohida sub-interfeys ochiladi. Arzon, kichik tarmoq yoki filial uchun yetarli. Kamchiligi: VLAN'lar orasidagi hamma trafik bitta kabeldan ikki marta o'tadi. Router buzilsa, VLAN'lar orasidagi aloqa uziladi. Bugun shu yo'lni qilamiz.
3. **L3 switch** — marshrutlay oladigan switch. Har VLAN'ga virtual interfeys (`interface vlan 10`) va IP beriladi, `ip routing` yoqiladi. Paketlar switch ichida, apparat darajasida, juda tez o'tadi. Katta binolar va universitet tarmoqlari shunday quriladi. Packet Tracer'da — 3560 (Ilova C).

Slayddagi taqqoslash — ikki SIM-kartali telefon: telefon bitta, raqam ikkita, har biri o'z operatoriga. Router porti bitta, sub-interfeys ikkita. Har biri o'z VLAN'iga xizmat qiladi va har birining o'z IP manzili bor — o'z VLAN'ining gateway'i.

---

## 7. Router-on-a-stick: sub-interfeyslar (sl. 17–18)

```
R1(config)#interface g0/0
R1(config-if)#no shutdown
R1(config-if)#interface g0/0.10
R1(config-subif)#encapsulation dot1Q 10
R1(config-subif)#ip address 192.168.10.1 255.255.255.0
R1(config-subif)#interface g0/0.20
R1(config-subif)#encapsulation dot1Q 20
R1(config-subif)#ip address 192.168.20.1 255.255.255.0
```

**Asosiy port (G0/0).** Unga IP berilmaydi, faqat yoqiladi. Router porti o'chiq keladi (3-amaliy), sub-interfeyslar esa asosiy port bilan birga yonadi va o'chadi. `no shutdown` ni har sub-interfeysga yozish shart emas. Asosiy port o'chiq bo'lsa, `show ip interface brief` da sub-interfeyslar ham `down`.

**Sub-interfeys (`g0/0.10`)** — fizik port ichidagi mantiqiy port. Taklifnoma `(config-subif)#`. Nuqtadan keyingi raqam — shunchaki tartib raqami, uni istalgancha tanlash mumkin. Qulay bo'lishi uchun VLAN raqami bilan bir xil qilinadi: `g0/0.10` — VLAN 10, uy vazifasida `g0/0.107` — VLAN 107. VLAN'ni esa nuqtadan keyingi raqam emas, keyingi buyruq belgilaydi.

**`encapsulation dot1Q 10`** — "VLAN 10 yorlig'i bilan kelgan kadr — shu sub-interfeysniki; shu sub-interfeysdan chiqadigan kadrga VLAN 10 yorlig'ini qo'y". Router qaysi kadr qaysi tarmoqdan kelganini shu yorliqdan biladi. Buyruqdagi katta Q — odat, `dot1q` ham qabul qilinadi.

**Tartib muhim.** Avval `encapsulation`, keyin `ip address`. Teskarisi bo'lsa, router rad etadi:
```
% Configuring IP routing on a LAN subinterface is only allowed if that
subinterface is already configured as part of an IEEE 802.10, IEEE 802.1Q,
or ISL vLAN.
```
Ma'nosi: "avval bu sub-interfeys qaysi VLAN'niki ekanini ayt". Bu xabarni darsda bir marta ataylab ko'rsatish foydali — talabalar uyda albatta duch keladi.

Ikki sub-interfeysga bir xil VLAN berilsa, boshqa xabar chiqadi:
```
%Configuration of multiple subinterfaces of the same main interface with the same VID (10) is not permitted.
```
Odatda nusxalab qo'yishda `.20` ichida `dot1Q 10` qolib ketganda shunday bo'ladi.

**IP manzil — gateway.** Sub-interfeysning manzili o'z VLAN'ining tarmog'ida bo'lishi shart: `g0/0.10` — 192.168.10.1, `g0/0.20` — 192.168.20.1. Kompyuterlarda gateway sifatida aynan shu manzillar yozilgan (2-slayddagi jadval). Darsning boshida "gateway hozircha ishlamaydi" degan edik — endi ishlay boshlaydi.

**Tekshirish** — `show ip interface brief`. G0/0 — `unassigned`, `up up` (IP yo'q, lekin yoqiq). G0/0.10 va G0/0.20 — manzili bilan, `up up`.

Talaba so'rashi mumkin: "Sub-interfeys nechta bo'lishi mumkin?" Ko'p — yuzlab. Cheklov — portning tezligi: hammasi bitta kabelni bo'lishib ishlatadi.

---

## 8. Routerga qaragan trunk va paketning yo'li (sl. 19–22)

**Muammo (sl. 19).** Router sozlandi, sub-interfeyslar `up`, lekin PC0 o'z gateway'iga ham ping qila olmaydi. Sabab — SW1 ning routerga qaragan porti (G0/1). U hali VLAN 1 dagi access port. PC0 ning VLAN 10 dagi kadri G0/1 ga umuman chiqmaydi. Router yuborgan yorliqli kadrlarni esa access port qabul qilmaydi. Packet Tracer Simulation'da buni ochiq yozadi: `The receiving port is an access port but the receiving frame is an IEEE 802.1q frame.`

Nega G0/2 dagidek o'zi trunk bo'lmadi? Router DTP'ni bilmaydi, trunk taklif qilmaydi. Switch porti dynamic auto: taklif bo'lmasa, access bo'lib qoladi. Shuning uchun **switch'ning routerga qaragan porti doim qo'lda trunk qilinadi**:
```
SW1(config)#interface g0/1
SW1(config-if)#switchport mode trunk
```

**Paketning yo'li PC0 → PC1 (sl. 21).** Talabalarga slayddagi 5 ta raqam yetadi. Siz uchun to'liqrog'i:
1. PC0 qarab chiqadi: 192.168.20.11 — mening tarmog'im emas (buni maska bo'yicha hisoblaydi). Demak, paketni gateway'ga — 192.168.10.1 ga beraman.
2. Gateway'ning MAC manzili kerak — ARP: "192.168.10.1 kimda?" So'rov VLAN 10 bo'ylab tarqaladi va trunk orqali routerga VLAN 10 yorlig'i bilan yetadi. G0/0.10 javob beradi. Birinchi ping'ning ko'pincha `Request timed out` bo'lishi shundan: vaqt ARP'ga ketadi.
3. PC0 kadrni routerning MAC manziliga yuboradi. SW1 uni G0/1 dan **VLAN 10 yorlig'i bilan** chiqaradi.
4. Router yorliqqa qarab kadr G0/0.10 niki ekanini biladi va marshrut jadvaliga qaraydi: 192.168.20.0/24 — G0/0.20 orqali, bevosita ulangan (`C`).
5. Router PC1 ning MAC manzilini ARP bilan topadi va kadrni G0/0.20 dan **VLAN 20 yorlig'i bilan** SW1 ga qaytaradi.
6. SW1 yorliqni olib tashlab, kadrni PC1 ning access portiga beradi. Javob xuddi shu yo'l bilan teskari qaytadi.

Kabel bitta, paket undan ikki marta o'tadi: borishda VLAN 10, qaytishda VLAN 20. Nomi shundan — tayoqdagi router.

**TTL (sl. 20).** Ping natijasida `TTL=127`. TTL — paketning "yashash muddati": har router uni bittaga kamaytiradi, 0 ga tushsa, paket tashlanadi. Shunday qilib, xato marshrutga tushgan paket tarmoqda abadiy aylanib qolmaydi. Windows (va PT'dagi PC) paketni 128 bilan yuboradi. PC1 ning javobi 127 bilan keldi — demak, bitta routerdan o'tdi. Routerning o'ziga ping'da `TTL=255`: Cisco 255 bilan yuboradi. Bitta tarmoq ichida — 128. TTL'ga qarab "orada nechta router bor?" degan savolga javob berish mumkin.

**`tracert`** yo'ldagi routerlarni ko'rsatadi. U paketlarni ataylab kichik TTL bilan yuboradi. Avval TTL=1: birinchi router uni 0 ga tushiradi, paketni tashlaydi va "vaqt tugadi" degan xabar qaytaradi — shunda birinchi router ma'lum bo'ladi. Keyin TTL=2 va hokazo. Bizda: `1 — 192.168.10.1` (R1, aniqrog'i uning PC0 ga qaragan G0/0.10 manzili), `2 — 192.168.20.11` (PC1). Oxirida `Trace complete.`

**`show ip route` (sl. 21)** — routerning marshrut jadvali. `C` — bevosita ulangan tarmoq (connected): router unga o'z portlaridan biri bilan ulangan. Ikkala tarmoq `C`, har biri o'z sub-interfeysida. Slaydda qisqartirilgan `L` qatorlari — routerning o'z manzillari (/32). Talaba "router marshrutni qayerdan bildi, biz yozmadik-ku?" desa: "portga manzil berganingizda router shu tarmoqqa ulanganini o'zi biladi. Uzoqdagi tarmoqlarni o'rgatish — 5-amaliyda".

**So'rovnoma 3 (sl. 22).** PC3 da gateway yozilmagan. To'g'ri javob — A: PC1 ga ping bor, PC0 ga yo'q. Gateway faqat boshqa tarmoqqa chiqishda kerak. PC3 PC1 ga yozganda manzilni o'z tarmog'i deb biladi va to'g'ridan-to'g'ri ARP qiladi — VLAN 20 ichida, routersiz. PC0 ga esa paketni berish uchun gateway kerak, u yo'q. Hayotiy misol: uyda xonadan xonaga bemalol o'tasiz, ko'chaga chiqish uchun esa eshik kerak.

**So'rovnoma 4 (sl. 25).** Mehmonlar uchun VLAN 30. To'g'ri javob — D. Kerak bo'ladi:
1. ikkala switch'da `vlan 30` → `name MEHMONLAR` — mehmon kompyuterlari faqat bitta switch'da bo'lsa ham, kadr ikkinchisidan o'tadi;
2. mehmonlar portlarida `switchport mode access` va `switchport access vlan 30`;
3. R1 da `interface g0/0.30` → `encapsulation dot1Q 30` → `ip address 192.168.30.1 255.255.255.0`;
4. mehmon kompyuterlariga 192.168.30.x manzil va gateway 192.168.30.1.

Trunk'larga hech narsa qo'shilmaydi — ular standart holatda hamma VLAN'ni o'tkazadi. Uy vazifasi aynan shu.

---

## 9. Ko'p uchraydigan xatolar (sl. 23–25)

Slayddagi jadval talaba uyda duch keladigan xatolarni qamraydi. Siz uchun muhimrog'i — **qidirish tartibi**. Talaba "ishlamayapti" deb yozsa, pastdan yuqoriga tekshiring, har qadamda bitta buyruq:

1. **Kabellar.** Uchlar yashilmi? Switch'lar orasida Cross-Over kabelmi? R1 uchi qizil bo'lsa — G0/0 da `no shutdown` yo'q.
2. **Portlar to'g'ri VLAN'dami?** Ikkala switch'da `show vlan brief`: VLAN'lar nomi bilan bor; kompyuter ulangan port kerakli VLAN qatorida. Kabel qaysi portga ulangan — sichqonchani kabel uchida ushlab turing yoki Port Labels'ni yoqing.
3. **Trunk'lar.** `show interfaces trunk`: SW1 da ikkita port (G0/1 va G0/2), SW2 da bitta (G0/1). Pastki qatorlarda kerakli VLAN raqamlari bormi?
4. **Router.** `show ip interface brief`: sub-interfeyslar `up up`, manzillari to'g'rimi? `show running-config`: har sub-interfeysda `encapsulation dot1Q` raqami VLAN raqamiga mosmi?
5. **Kompyuter.** IP Configuration: manzil, maska, gateway — o'z VLAN'ining `.1` manzili.

Shu tartib bilan deyarli har qanday xato 2–3 daqiqada topiladi. Tartibni talabalarga ham ayting: kerakli buyruqlar 24-slayddagi «Tekshirish» jadvalida.

Eng ko'p uchraydigan uchtasi:
- **`encapsulation` va `ip address` tartibi.** Xabar uzun va qo'rqinchli, lekin ma'nosi oddiy (7-bo'lim).
- **Routerga qaragan port trunk emas.** Routerda hammasi `up`, lekin gateway'ga ping yo'q. Talaba routerni qayta-qayta tekshiradi, xato esa switch'da.
- **Uy vazifasida mehmonlar VLAN'i SW1 da yo'q.** Laptop0 SW2 da, lekin uning kadrlari routerga SW1 orqali boradi. SW1 o'zida yo'q VLAN'ni trunk'dan o'tkazmaydi: `show interfaces trunk` ning 3-bo'limida bu VLAN ko'rinmaydi.

---

## 10. Uy vazifasini tekshirish

**Faylni qanday tez tekshirasiz** (bir ishga 3–4 daqiqa):
1. `.pkt` ni oching. Rasmda nomlar: `Familiya-R1`, `-SW1`, `-SW2`; Laptop0 SW2 ga ulangan.
2. SW2 → CLI → Enter → `enable` → `show vlan brief`: uchta VLAN (100+N, 200+N, 300+N) nomi bilan; Fa0/1, Fa0/2, Fa0/3 — o'z VLAN'larida. Parol bo'lmasligi kerak; qo'yilgan bo'lsa — `cisco` va `class`.
3. SW1 → `show vlan brief` (mehmonlar VLAN'i bu yerda ham bormi?) va `show interfaces trunk`: Gig0/1 va Gig0/2 `trunking`.
4. R1 → `show ip interface brief`: uchta sub-interfeys — `10.N.1.1`, `10.N.2.1`, `10.N.3.1`, hammasi `up up`. Shubha bo'lsa, `show running-config` dan `encapsulation dot1Q` raqamlarini ko'ring.
5. PC0 → Command Prompt → `ping 10.N.3.14` (Laptop0) va `ping 10.N.2.13` (PC3). Javob bo'lsa, butun zanjir ishlayapti: VLAN'lar, ikkala trunk, router, gateway.
6. Istalgan qurilmada `show startup-config` — bo'sh bo'lmasin (5 ball).

**Ko'chirmani bilish.** Packet Tracer har yangi qurilmaga o'z MAC manzilini beradi. Kimdir boshqaning `.pkt` faylini olib, nomlar va raqamlarni o'zgartirsa, MAC manzillar o'zgarmaydi. Eng oson solishtirish — R1 da `show interfaces g0/0`: `address is …` qatori. Yoki PC0 → `ipconfig /all` → `Physical Address`. Ikki ishda bir xil bo'lsa — bitta fayl. Ikki talaba bir xil N bilan topshirsa (VLAN raqamlari bir xil bo'ladi), jurnalni tekshiring.

**AI va "chizilgan" ish belgilari:**
- Skrinshot o'rniga matn: CLI natijasi Word'ga terilgan, taklifnomada familiya yo'q yoki `Familiya-SW1` so'zma-so'z qolgan (shablon almashtirilmagan).
- Packet Tracer'da bo'lmaydigan natija: 1005 dan katta VLAN raqami; 2960 da `switchport trunk encapsulation dot1q` xatosiz qabul qilingan (bu buyruq 2960 da yo'q, u 3560 niki).
- `.pkt` umuman yo'q, faqat hisobot — topshiriq bo'yicha baholanmaydi.

Xato bilan topshirilgan ishga darrov 0 qo'ymang: baholash jadvali qismlarga bo'lingan. Masalan, router umuman sozlanmagan, lekin VLAN'lar va trunk'lar to'g'ri — 60 ballga yaqin chiqadi. Izohga nima yetishmasligini yozing (konspektdagi xatolar jadvalidan).

---

## Ilova A · Lug'at

| O'zbekcha | Inglizcha | Ruscha |
|---|---|---|
| virtual lokal tarmoq | virtual LAN (VLAN) | виртуальная локальная сеть |
| hammaga yuborish | broadcast | широковещательная рассылка |
| broadcast domen | broadcast domain | широковещательный домен |
| standart VLAN | default VLAN | VLAN по умолчанию |
| access port | access port | порт доступа |
| trunk port | trunk port | транковый (магистральный) порт |
| yorliq | tag | тег (метка) |
| yorliqli kadr | tagged frame | тегированный кадр |
| yorliqsiz kadr | untagged frame | нетегированный кадр |
| native VLAN | native VLAN | native VLAN (собственная VLAN) |
| trunk'ni dinamik kelishish protokoli | Dynamic Trunking Protocol (DTP) | протокол динамического транкинга |
| VLAN'larni tarqatish protokoli | VLAN Trunking Protocol (VTP) | протокол VTP |
| boshqaruv VLAN'i | management VLAN | VLAN управления |
| VLAN'lar orasida marshrutlash | inter-VLAN routing | маршрутизация между VLAN |
| tayoqdagi router | router-on-a-stick | «маршрутизатор на палочке» |
| sub-interfeys | subinterface | подынтерфейс (сабинтерфейс) |
| inkapsulyatsiya | encapsulation | инкапсуляция |
| L3 switch, ko'p sathli switch | Layer 3 (multilayer) switch | коммутатор 3-го уровня |
| switch'ning virtual interfeysi | switch virtual interface (SVI) | виртуальный интерфейс коммутатора |
| marshrut jadvali | routing table | таблица маршрутизации |
| bevosita ulangan tarmoq | directly connected network | непосредственно подключённая сеть |
| MAC manzillar jadvali | MAC address table | таблица MAC-адресов |
| paketning yashash muddati | time to live (TTL) | время жизни (TTL) |
| yo'lni kuzatish | traceroute (`tracert`) | трассировка маршрута |

## Ilova B · Yakuniy test uchun 15 fakt

1. VLAN — switch portlarini mantiqiy guruhlarga bo'lish; har VLAN alohida broadcast domen.
2. VLAN 2-sathda (kanal sathi) ishlaydi; VLAN'lar orasidagi aloqa uchun 3-sath qurilmasi — router yoki L3 switch kerak.
3. VLAN raqami 12 bitda yoziladi: 1–4094 ishlatiladi; VLAN 1 — standart, uni o'chirib bo'lmaydi.
4. 1002–1005 — FDDI va Token Ring uchun zaxira; 1006–4094 — kengaytirilgan diapazon.
5. Access port bitta VLAN'ga tegishli va yorliqsiz kadrlar bilan ishlaydi.
6. Trunk port bir nechta VLAN kadrlarini bitta kanal orqali o'tkazadi.
7. IEEE 802.1Q — VLAN yorlig'ining standarti; yorliq 4 bayt, Ethernet kadriga jo'natuvchining MAC manzilidan keyin qo'shiladi.
8. 802.1Q yorlig'ida 3 bitli ustuvorlik maydoni bor (802.1p, QoS uchun).
9. Native VLAN kadrlari trunk orqali yorliqsiz o'tadi; standart native VLAN — 1; ikkala uchida bir xil bo'lishi kerak.
10. ISL — Cisco'ning eski, o'ziga xos trunk protokoli; hozir 802.1Q ishlatiladi.
11. DTP — trunk'ni avtomatik kelishadigan Cisco protokoli; ikkala uch dynamic auto bo'lsa, trunk hosil bo'lmaydi.
12. Router-on-a-stick: bitta fizik port, har VLAN uchun sub-interfeys va `encapsulation dot1Q <VLAN>`.
13. Har VLAN'ga alohida IP tarmoq beriladi; kompyuterning default gateway'i — routerning shu VLAN'dagi manzili.
14. L3 switch'da VLAN'lar orasida marshrutlash SVI (`interface vlan N`) va `ip routing` orqali bajariladi.
15. `show vlan brief` — VLAN'lar va access portlar; `show interfaces trunk` — trunk portlar va ulardan o'tadigan VLAN'lar.

## Ilova C · Vaqt ortsa

Hammasi Packet Tracer ma'lumotnomasida bor (2960 va 2911).

**Yorliqni ko'z bilan ko'rish** — `packet-tracer.md`, 8-qadam: Simulation'da SW1 dan R1 ga ketayotgan kadrda 802.1q sarlavhasi va VLAN raqami.

**MAC jadvali:** bir necha ping'dan keyin SW1 → `show mac address-table`. Har qatorda VLAN, MAC manzil va port. "Switch har VLAN uchun alohida jadval tutadi. Trunk port orqali ko'rilgan MAC'lar ham shu yerda — Gig0/2 qatorida SW2 dagi kompyuterlar."

**Ko'p port bitta buyruqda:** `interface range fa0/3 - 12` → `switchport mode access` → `switchport access vlan 10` → `do show vlan brief`. "48 portli haqiqiy switch'da portlar shunday sozlanadi."

**Trunk'ni cheklash:** SW1 G0/2 → `switchport trunk allowed vlan 10,20` → `do show interfaces trunk`: `Vlans allowed on trunk` endi `10,20`. LMS'dagi eski 7-amaliyda shunday qilingan. Ogohlantirish: keyin yangi VLAN qo'shish uchun `switchport trunk allowed vlan add 30` yoziladi. `add` siz yozilsa, ro'yxat butunlay almashtiriladi va qolgan VLAN'lar uziladi — haqiqiy tarmoqlardagi mashhur avariya sababi.

**Port rejimini ko'rish:** `show interfaces fa0/1 switchport` → `Administrative Mode: static access`. G0/2 da — trunk. Hech narsa yozilmagan portda (masalan, Fa0/10) — dynamic auto. Talabalarga DTP'ni shu yerda ko'rsatish oson.

**L3 switch (5 daqiqa, yangi faylda):** 3560 switch, ikkita PC (biri Fa0/1 ga, biri Fa0/2 ga), routersiz:
```
Switch(config)#vlan 10
Switch(config-vlan)#exit
Switch(config)#vlan 20
Switch(config-vlan)#exit
Switch(config)#interface fa0/1
Switch(config-if)#switchport mode access
Switch(config-if)#switchport access vlan 10
Switch(config-if)#interface fa0/2
Switch(config-if)#switchport mode access
Switch(config-if)#switchport access vlan 20
Switch(config-if)#interface vlan 10
Switch(config-if)#ip address 192.168.10.1 255.255.255.0
Switch(config-if)#no shutdown
Switch(config-if)#interface vlan 20
Switch(config-if)#ip address 192.168.20.1 255.255.255.0
Switch(config-if)#no shutdown
Switch(config-if)#exit
Switch(config)#ip routing
```
PC'lar orasida ping ishlaydi — routersiz. 3560 da trunk qilishdan oldin `switchport trunk encapsulation dot1q` yozish kerak, aks holda: `Command rejected: An interface whose trunk encapsulation is "Auto" can not be configured to "trunk" mode.` (2960 faqat 802.1Q ni biladi, shuning uchun unda bu buyruq yo'q.)

## Ilova D · Bilmagan savolga

- "Yaxshi savol. Keling, qurilmaning o'zidan so'raymiz" — `?` bilan buyruq va uning davomi topiladi. Masalan, "VLAN raqami qanchagacha bo'ladi?" → `vlan ?` → `<1-1005>`.
- "Keling, hozir Packet Tracer'da sinab ko'ramiz" — ko'p savolga javob ikki buyruqda chiqadi.
- "Keyingi darsda javob beraman" yoki "LMS forumiga yozing" — va haqiqatan javob bering.
- Taxmin qilib javob bermang: noto'g'ri javob keyin talabaning boshida qoladi.
