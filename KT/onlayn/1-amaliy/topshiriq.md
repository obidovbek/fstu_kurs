# 1-amaliy mashg'ulot topshirig'i

**Mavzu:** Packet Tracer'da birinchi lokal tarmoq
**Muddat:** yakshanba, 13-dekabr 2026, 23:59
**Baho:** 100 ball

## Variant

Variantingiz — jurnaldagi tartib raqamingiz. Uni **N** deb belgilaymiz: jurnalda 7-raqam bo'lsangiz, N = 7.

| Nima | Qiymat |
|---|---|
| Tarmoq | 192.168.N.0, maska 255.255.255.0 |
| Kompyuterlar | 192.168.N.1 dan 192.168.N.6 gacha |
| Kompyuter nomlari | Familiya-1 … Familiya-6 (masalan, Karimov-1) |
| Switch nomlari | Familiya-SW1, Familiya-SW2 |

## Nima qilish kerak

1. Packet Tracer'da 2 ta switch (2960) va 6 ta kompyuter (PC) qo'ying.
2. Har bir switch'ga 3 tadan kompyuter ulang: kompyuterning FastEthernet0 portidan switch'ning Fa0/1, Fa0/2, Fa0/3 portlariga, **Copper Straight-Through** kabeli bilan.
3. Ikki switch'ni GigabitEthernet0/1 portlari orqali **Copper Cross-Over** kabeli bilan ulang.
4. Nomlarni o'zgartiring: qurilmani bosing → **Config** → **Display Name**. Switch'larda **Hostname** ni ham o'zgartiring.
5. Har bir kompyuterga IP manzil bering: **Desktop** → **IP Configuration** → **Static**. IP — variant bo'yicha, maska 255.255.255.0, Default Gateway bo'sh qoladi.
6. Familiya-1 dan tekshiring: **Desktop** → **Command Prompt** → `ping 192.168.N.6`. Javob kelishi kerak (Reply from ...).
7. **Simulation** rejimiga o'ting, filtrda faqat ARP va ICMP qolsin. **Add Simple PDU** bilan Familiya-1 dan Familiya-6 ga paket yuboring va **Capture / Forward** bilan oxirigacha kuzating. Bitta konvertni bosib, **OSI Model** yorlig'ini oching.
8. Familiya-SW1 da: **CLI** → `show mac address-table`.
9. Faylni saqlang: `Familiya_1-amaliy.pkt`.

## Nima topshiriladi (LMS)

1. `Familiya_1-amaliy.pkt` fayli.
2. 4 ta skrinshot (PNG yoki JPG):
   - butun topologiya, hamma nomlar ko'rinib tursin;
   - Familiya-1 dagi ping natijasi;
   - Simulation: Event List'da ARP va ICMP, ochiq PDU oynasi (OSI Model);
   - Familiya-SW1 dagi `show mac address-table` natijasi.

Fayllarni alohida yoki bitta ZIP arxivda yuklashingiz mumkin.

## Baholash

| Mezon | Ball |
|---|---|
| Topologiya: 2 switch, 6 PC, kabel turlari to'g'ri | 20 |
| IP manzillar variantga mos | 20 |
| Ping muvaffaqiyatli (skrinshot) | 20 |
| Simulation: ARP va ICMP, OSI oynasi (skrinshot) | 20 |
| MAC jadvali (skrinshot) | 10 |
| Nomlarda familiya, fayl nomi to'g'ri | 10 |
| **Jami** | **100** |

## Muhim

- Skrinshotlar o'z kompyuteringizdan bo'lsin, nomlarda familiyangiz ko'rinsin.
- Boshqa talabadan ko'chirilgan ish va AI yozgan matn-hisobot baholanmaydi.
- Packet Tracer yo'q bo'lsa: netacad.com → ro'yxatdan o'ting → Resources → Packet Tracer.

## Ko'p uchraydigan xatolar

- **Kabel uchi qizil** — kabel turi noto'g'ri. Kompyuter va switch: Straight-Through. Switch va switch: Cross-Over.
- **Hamma qatorlar "Request timed out"** — IP manzilda xato (birinchi uchta son bir xil emas) yoki maska yozilmagan.
- **Birinchi qator "Request timed out", qolgan uchtasi "Reply"** — bu normal, kompyuter avval qo'shnisining MAC manzilini so'radi.
- **Simulation'da konvert yurmayapti** — Capture / Forward tugmasini bosing yoki filtrda ICMP belgilanganini tekshiring.
