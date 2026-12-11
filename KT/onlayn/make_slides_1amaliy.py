# -*- coding: utf-8 -*-
"""KT 1-amaliy slaydlari: o'zbekcha (kurs 22) va ruscha (kurs 35, D7 D5 D3).

Ishga tushirish:  python KT/onlayn/make_slides_1amaliy.py
Natija: KT/onlayn/1-amaliy/slaydlar.pptx + .pdf, KT/onlayn-ru/1-amaliy/slaydlar.pptx + .pdf
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from pptx_kit import (BLUE, DARK, GRAY, GREEN, LGRAY, LIGHT, NAVY, ORANGE, PALE, RED, WHITE,
                      YELLOW, Deck, box, code, dev, export_pdf, line, pc, poll, table, text)

ROOT = Path(__file__).resolve().parents[2]

T = {
"uz": dict(
    footer="Kompyuter tarmoqlari · 1-amaliy mashg'ulot",
    course="Kompyuter tarmoqlari",
    lesson="1-amaliy mashg'ulot",
    topic="Packet Tracer bilan tanishuv\nva birinchi lokal tarmoq",
    date="Onlayn dars · 11-dekabr 2026",
    plan_t="Bugun nima qilamiz",
    plan=["# **Packet Tracer** oynasi bilan tanishamiz.",
          "# 1 ta switch va 4 ta kompyuterdan **tarmoq quramiz**, IP manzil beramiz va **ping** bilan tekshiramiz.",
          "# **Simulation** rejimida paket tarmoqda qanday yurishini ko'ramiz.",
          "# Oxirida har kim **o'z variantini** boshlaydi."],
    plan_note=["Packet Tracer bo'lsa — men bilan birga bajaring. Bo'lmasa — kuzatib boring, uyda takrorlaysiz.",
               "Dars yozib olinmoqda, keyin LMS'da ko'rish mumkin."],
    p0=("So'rovnoma", "Packet Tracer kompyuteringizda bormi?",
        ["A) Ha, ochiladi", "B) Hozir o'rnatyapman", "C) Yo'q", "D) Kompyuterim yo'q, telefondaman"]),
    inst_t="Packet Tracer'ni o'rnatish",
    inst=["# **netacad.com** saytida bepul ro'yxatdan o'ting (Sign up).",
          "# Akkauntga kiring: **Resources → Packet Tracer** yoki \"Getting Started with Cisco Packet Tracer\" kursi ichidagi havola.",
          "# **Windows 64-bit** versiyasini yuklab oling va o'rnating (macOS, Linux uchun ham bor).",
          "# Birinchi ochganda shu akkaunt bilan kiring (internet kerak)."],
    inst_box=["**Telefonda ishlamaydi.**", "",
              "Kompyuter bo'lmasa — bugun ekranni kuzating, topshiriqni keyin kompyuterda bajarasiz.",
              "", "Dars yozuvi LMS'da qoladi."],
    lan_t="Lokal tarmoq (LAN) nimadan iborat",
    lan_pc="PC", lan_cable="kabel",
    lan=["- **Oxirgi qurilmalar** — kompyuter, noutbuk, printer, server. Ma'lumot shu yerda paydo bo'ladi.",
         "- **Switch** (kommutator) — oraliq qurilma: ma'lumotni kerakli kompyuterga yetkazadi.",
         "- **Muhit** — kabel (mis o'ralgan juftlik) yoki havo (Wi-Fi)."],
    lan_note="**LAN** — bitta xona, ofis yoki bino ichidagi tarmoq. Masalan, universitetdagi kompyuter xonasi.",
    hs_t="Hub va switch",
    hub_h="Hub (konsentrator)", sw_h="Switch (kommutator)",
    hs_sub="A kompyuter C ga ma'lumot yuboryapti",
    hub_c="Kelgan ma'lumotni **hamma portga** yuboradi. Eski qurilma, bugun deyarli ishlatilmaydi.",
    sw_c="**MAC manzilga** qarab faqat kerakli portga yuboradi. Kim qaysi portda ekanini o'zi eslab qoladi (**MAC jadvali**).",
    cab_t="Kabellar (Packet Tracer'da)",
    cab_rows=[["Kabel", "Ko'rinishi", "Qayerda ishlatiladi"],
              ["**Copper Straight-Through**\n(to'g'ri)", "", "Kompyuter — switch, router — switch"],
              ["**Copper Cross-Over**\n(kross)", "", "Switch — switch, kompyuter — kompyuter, kompyuter — router"],
              ["**Console**", "", "Kompyuterdan switch yoki routerni sozlash (3-amaliyda)"],
              ["**Automatically Choose**\n(chaqmoq belgisi)", "avtomatik", "Dastur kabelni o'zi tanlaydi"]],
    cab_note=["**Eslab qolish:** kompyuter va router — bir guruh, switch va hub — ikkinchi guruh.",
              "Har xil guruh — **to'g'ri** kabel. Bir guruh — **kross** kabel."],
    ipmac_t="IP manzil va MAC manzil",
    ip_box=["**IP manzil**", ("192.168.1.10", {"font": "Consolas", "size": 26, "color": NAVY}),
            "- Biz beramiz (qo'lda yoki DHCP orqali)", "- Tarmoqqa qarab o'zgaradi", "- O'xshatish: uy manzili"],
    mac_box=["**MAC manzil**", ("0001.C7A3.5B01", {"font": "Consolas", "size": 26, "color": NAVY}),
             "- Tarmoq kartasiga zavodda yozilgan", "- Odatda o'zgarmaydi", "- O'xshatish: pasport raqami"],
    mask=["Maska **255.255.255.0** bo'lsa: **192.168.1**.10 — birinchi uchta son **tarmoq raqami**, oxirgisi **kompyuter raqami**.",
          "Bitta tarmoqdagi kompyuterlarda birinchi uchta son bir xil bo'ladi."],
    p1=("So'rovnoma 1", "Kompyuterni switch'ga qaysi kabel bilan ulaymiz?",
        ["A) Copper Cross-Over", "B) Copper Straight-Through", "C) Console", "D) Fiber"]),
    pt_t="Packet Tracer oynasi (sxema)",
    pt=dict(menu="File   Edit   Options   View   Tools   Extensions   Window   Help",
            tools_l="Logical  |  Physical", tools_r="Select    Delete    Inspect    Add Simple PDU (konvert)",
            work="Ish maydoni — tarmoq shu yerda quriladi",
            status_l="Time: 00:02:10      Power Cycle Devices      Fast Forward Time",
            status_r="Realtime  |  Simulation",
            b1="**Qurilma turi**\nNetwork Devices, End Devices, Connections (chaqmoq)",
            b2="**Model**\n2960, PC, Copper Straight-Through ...",
            b3="**Yuborilgan paketlar**\nSuccessful / Failed"),
    demo_t="Namoyish: quradigan tarmog'imiz",
    demo_rows=[["Kompyuter", "IP manzil"], ["PC0", "192.168.1.1"], ["PC1", "192.168.1.2"],
               ["PC2", "192.168.1.3"], ["PC3", "192.168.1.4"]],
    demo_note=["Maska hammasida: `255.255.255.0`", "Default Gateway: bo'sh (router yo'q)"],
    s1_t="1-qadam: qurilmalar va kabellar",
    s1=["# Pastda chapda: **Network Devices → Switches → 2960**, ish maydoniga qo'ying.",
        "# **End Devices → PC** — 4 ta qo'ying (Ctrl bosib turib bossangiz, ketma-ket qo'yiladi).",
        "# **Connections** (chaqmoq) → **Copper Straight-Through**.",
        "# PC0 ni bosing → **FastEthernet0**, keyin Switch0 → **FastEthernet0/1**. Qolganlari: Fa0/2, Fa0/3, Fa0/4.",
        "# Kabel uchlari avval **to'q sariq**, keyin **yashil** bo'ladi. Kutmaslik uchun pastdagi **Fast Forward Time** ni bosing."],
    s1_note="Qizil uchburchak — ulanmagan port yoki noto'g'ri kabel.",
    s2_t="2-qadam: IP manzil berish",
    s2=["# PC0 ni bosing → **Desktop** → **IP Configuration**.",
        "# **Static** tanlangan bo'lsin. IPv4 Address: `192.168.1.1`",
        "# **Subnet Mask** katagini bosing — `255.255.255.0` o'zi chiqadi.",
        "# Default Gateway bo'sh qoladi. Oynani yoping — o'zi saqlanadi.",
        "# Qolganlari: PC1 — `.2`, PC2 — `.3`, PC3 — `.4`"],
    s2_box=["**Nomni o'zgartirish**", "", "PC → **Config** → **Display Name**", "",
            "Topshiriqda nomlar familiyangiz bilan bo'ladi."],
    s3_t="3-qadam: ping bilan tekshirish",
    s3_top="PC0 → Desktop → **Command Prompt** → `ping 192.168.1.3`",
    s3=["- **Reply from** — javob keldi, aloqa bor.",
        "- **time<1ms** — javob qancha vaqtda keldi.",
        "- **TTL=128** — paketning \"umri\" (keyingi darslarda).",
        "- **Request timed out** — javob kelmadi. Birinchi qatorda bitta bo'lsa — normal: kompyuter avval MAC manzilni so'raydi."],
    s4_t="Kim nimani eslab qoldi",
    s4_l="PC0 → Command Prompt → `arp -a`",
    s4_lc="PC0 qo'shnisining MAC manzilini bilib oldi — bu **ARP jadvali**.",
    s4_r="Switch0 → **CLI** → Enter → `show mac address-table`",
    s4_rc="Switch kim qaysi portda ekanini **o'zi o'rgandi**. Biz unga hech narsa sozlamadik.",
    s4_note="MAC manzillar har kompyuterda boshqacha — sizda boshqa raqamlar chiqadi.",
    p2=("So'rovnoma 2", "Maska 255.255.255.0. Qaysi kompyuter 192.168.1.1 bilan bitta tarmoqda?",
        ["A) 192.168.2.1", "B) 192.168.1.25", "C) 10.0.1.1", "D) 192.1.168.1"]),
    sim_t="4-qadam: Simulation rejimi",
    sim=["# Pastda o'ngda **Simulation** ni bosing.",
         "# **Edit Filters** → faqat **ARP** va **ICMP** qolsin.",
         "# **Add Simple PDU** (yopiq konvert) → **PC1** ni, keyin **PC3** ni bosing.",
         "# **Capture / Forward** ni bir martadan bosing — konvertlar bir qadam yuradi.",
         "# Konvertni bossangiz, ichida nima borligi ochiladi."],
    sim_box=["Simulation rejimida **vaqt to'xtaydi**.", "",
             "Paket faqat siz **Capture / Forward** ni bosganingizda bir qadam yuradi.", "",
             "Qaytadan boshlash: **Reset Simulation**."],
    path_t="Paketning yo'li",
    arp_h="1. ARP so'rovi — hammaga", icmp_h="2. Ping (ICMP) — faqat PC3 ga",
    arp_c="PC1: \"192.168.1.4 kimda? MAC manzilingni ayt.\" Switch so'rovni hamma portga tarqatadi. Faqat PC3 javob beradi.",
    icmp_c="Endi PC1 MAC manzilni biladi, switch esa PC3 qaysi portda ekanini biladi. Ping faqat PC3 ga boradi. Natija: **Successful**.",
    osi_t="Konvert ichida: OSI sathlari",
    osi_rows=[("3-sath\nTarmoq", "**IP:** 192.168.1.2 → 192.168.1.4\n**ICMP:** Echo Request (ping so'rovi)"),
              ("2-sath\nKanal", "**Ethernet:** jo'natuvchi MAC → qabul qiluvchi MAC\nARP so'rovida qabul qiluvchi: FFFF.FFFF.FFFF (hammaga)"),
              ("1-sath\nFizik", "**Port:** FastEthernet0 — bitlar kabelga chiqadi")],
    osi_side=["- PDU oynasida **OSI Model** yorlig'i.",
              "- **In Layers** — kirgan paket, **Out Layers** — chiqayotgan paket.",
              "- Switch'da faqat 1 va 2-sath ochiladi: u IP'ga emas, **MAC'ga** qaraydi.",
              "- Bu ma'ruzadagi **inkapsulyatsiya**: konvert ichida konvert."],
    p3=("So'rovnoma 3", "Kompyuter qo'shnisining MAC manzilini qaysi protokol bilan so'raydi?",
        ["A) DNS", "B) DHCP", "C) ARP", "D) HTTP"]),
    var_t="Mustaqil ish: variantingiz",
    fam="Familiya",
    var=["- **N** — jurnaldagi tartib raqamingiz",
         "- Tarmoq: `192.168.N.0`, maska `255.255.255.0`",
         "- Kompyuterlar: `192.168.N.1` … `192.168.N.6`",
         "- Nomlar: Familiya-1 … Familiya-6, Familiya-SW1, Familiya-SW2",
         "- Misol: N = 7 → `192.168.7.1` … `192.168.7.6`"],
    var_note="Hozir 7 daqiqa: qurilmalarni qo'yib, ulang va IP bering. Tayyor bo'lganlar chatga \"+\" yozsin.",
    task_t="Topshiriq va baholash",
    task=[("**Topshiriladi (LMS):**", {"space": 4}),
          "# `Familiya_1-amaliy.pkt` fayli",
          "# Skrinshot: butun topologiya, nomlar ko'rinsin",
          "# Skrinshot: Familiya-1 dan `ping 192.168.N.6`",
          "# Skrinshot: Simulation — ARP va ICMP, PDU oynasi ochiq",
          "# Skrinshot: Familiya-SW1 da `show mac address-table`",
          ("**Muddat:** yakshanba, 13-dekabr, 23:59", {"space": 10}),
          ("Ko'chirilgan ishlar va AI yozgan matn-hisobotlar baholanmaydi.", {"color": RED})],
    grade=[["Mezon", "Ball"], ["Topologiya: 2 switch, 6 PC, kabellar to'g'ri", "20"],
           ["IP manzillar variantga mos", "20"], ["Ping muvaffaqiyatli (skrinshot)", "20"],
           ["Simulation: ARP + ICMP, OSI oynasi", "20"], ["MAC jadvali (skrinshot)", "10"],
           ["Nomlarda familiya, fayl nomi", "10"], ["**Jami**", "**100**"]],
    p4=("Test savoli", "Switch kadrni qaysi portga yuborishni nimaga qarab hal qiladi?",
        ["A) IP manzilga", "B) MAC manzilga", "C) Port raqamiga (80, 443)", "D) Kabel turiga"]),
    sum_t="Xulosa",
    summ=["# Tarmoq = kompyuterlar + switch + kabellar + **bitta tarmoqdagi IP manzillar**.",
          "# **ping** aloqani tekshiradi. Undan oldin **ARP** qo'shnining MAC manzilini so'raydi.",
          "# **Switch** MAC manzillarni o'zi o'rganadi va kadrni faqat kerakli portga yuboradi."],
    next=["**Keyingi dars:** shanba, 12-dekabr, 13:00 — 2-amaliy: IP manzillash va subnetting, router bilan ikki tarmoqni ulash.",
          "12-hafta testi 12-dekabrda ochiladi."],
    poll_hint="Javobni BBB so'rovnomasida belgilang.",
),
"ru": dict(
    footer="Компьютерные сети · Практическое занятие 1",
    course="Компьютерные сети",
    lesson="Практическое занятие 1",
    topic="Знакомство с Packet Tracer\nи первая локальная сеть",
    date="Онлайн-занятие · 11 декабря 2026",
    plan_t="Что сегодня делаем",
    plan=["# Знакомимся с окном **Packet Tracer**.",
          "# Собираем **сеть** из коммутатора и 4 компьютеров, назначаем IP-адреса и проверяем связь командой **ping**.",
          "# В режиме **Simulation** смотрим, как пакет идёт по сети.",
          "# В конце каждый начинает **свой вариант**."],
    plan_note=["Есть Packet Tracer — делайте вместе со мной. Нет — смотрите, повторите дома.",
               "Теория подробно — сегодня на лекции в 16:30. Занятие записывается."],
    p0=("Опрос", "Packet Tracer установлен на вашем компьютере?",
        ["A) Да, запускается", "B) Сейчас устанавливаю", "C) Нет", "D) Компьютера нет, я с телефона"]),
    inst_t="Установка Packet Tracer",
    inst=["# Зарегистрируйтесь на **netacad.com** (Sign up, бесплатно).",
          "# Войдите: **Resources → Packet Tracer** или ссылка внутри курса \"Getting Started with Cisco Packet Tracer\".",
          "# Скачайте версию **Windows 64-bit** и установите (есть для macOS и Linux).",
          "# При первом запуске войдите тем же аккаунтом (нужен интернет)."],
    inst_box=["**На телефоне не работает.**", "",
              "Нет компьютера — сегодня смотрите экран, задание выполните позже на компьютере.", "",
              "Скачивайте только с netacad.com. Русификатор не нужен: все названия — на английском."],
    lan_t="Из чего состоит локальная сеть (LAN)",
    lan_pc="PC", lan_cable="кабель",
    lan=["- **Конечные устройства** — компьютер, ноутбук, принтер, сервер. Здесь данные появляются и сюда приходят.",
         "- **Коммутатор** (switch) — промежуточное устройство: доставляет данные нужному компьютеру.",
         "- **Среда передачи** — кабель (медная витая пара) или радиоволны (Wi-Fi)."],
    lan_note="**LAN** — сеть внутри комнаты, офиса или здания. Например, компьютерный класс в университете.",
    hs_t="Концентратор и коммутатор",
    hub_h="Hub (концентратор)", sw_h="Switch (коммутатор)",
    hs_sub="Компьютер A отправляет данные компьютеру C",
    hub_c="Отправляет полученное **на все порты**. Устаревшее устройство.",
    sw_c="Смотрит на **MAC-адрес** и отправляет только на нужный порт. Сам запоминает, кто на каком порту (**таблица MAC-адресов**).",
    cab_t="Кабели в Packet Tracer",
    cab_rows=[["Кабель", "Вид", "Где используется"],
              ["**Copper Straight-Through**\n(прямой)", "", "Компьютер — коммутатор, маршрутизатор — коммутатор"],
              ["**Copper Cross-Over**\n(перекрёстный)", "", "Коммутатор — коммутатор, ПК — ПК, ПК — маршрутизатор"],
              ["**Console**", "", "Настройка коммутатора или маршрутизатора с ПК (на 3-й практике)"],
              ["**Automatically Choose**\n(значок молнии)", "авто", "Программа выбирает кабель сама"]],
    cab_note=["**Запомнить:** компьютер и маршрутизатор — одна группа, коммутатор и концентратор — другая.",
              "Разные группы — **прямой** кабель. Одна группа — **перекрёстный**."],
    ipmac_t="IP-адрес и MAC-адрес",
    ip_box=["**IP-адрес**", ("192.168.1.10", {"font": "Consolas", "size": 26, "color": NAVY}),
            "- Назначаем мы (вручную или по DHCP)", "- Зависит от сети", "- Как почтовый адрес"],
    mac_box=["**MAC-адрес**", ("0001.C7A3.5B01", {"font": "Consolas", "size": 26, "color": NAVY}),
             "- Записан в сетевую карту на заводе", "- Обычно не меняется", "- Как номер паспорта"],
    mask=["При маске **255.255.255.0**: **192.168.1**.10 — первые три числа — **номер сети**, последнее — **номер компьютера**.",
          "У компьютеров одной сети первые три числа совпадают."],
    p1=("Опрос 1", "Каким кабелем подключаем компьютер к коммутатору?",
        ["A) Copper Cross-Over", "B) Copper Straight-Through", "C) Console", "D) Fiber"]),
    pt_t="Окно Packet Tracer (схема)",
    pt=dict(menu="File   Edit   Options   View   Tools   Extensions   Window   Help",
            tools_l="Logical  |  Physical", tools_r="Select    Delete    Inspect    Add Simple PDU (конверт)",
            work="Рабочая область — здесь собираем сеть",
            status_l="Time: 00:02:10      Power Cycle Devices      Fast Forward Time",
            status_r="Realtime  |  Simulation",
            b1="**Тип устройства**\nNetwork Devices, End Devices, Connections (молния)",
            b2="**Модель**\n2960, PC, Copper Straight-Through ...",
            b3="**Отправленные пакеты**\nSuccessful / Failed"),
    demo_t="Демонстрация: наша сеть",
    demo_rows=[["Компьютер", "IP-адрес"], ["PC0", "192.168.1.1"], ["PC1", "192.168.1.2"],
               ["PC2", "192.168.1.3"], ["PC3", "192.168.1.4"]],
    demo_note=["Маска у всех: `255.255.255.0`", "Default Gateway: пусто (маршрутизатора нет)"],
    s1_t="Шаг 1. Устройства и кабели",
    s1=["# Внизу слева: **Network Devices → Switches → 2960**, поставьте на рабочую область.",
        "# **End Devices → PC** — поставьте 4 штуки (с нажатой Ctrl можно ставить подряд).",
        "# **Connections** (молния) → **Copper Straight-Through**.",
        "# Щёлкните PC0 → **FastEthernet0**, затем Switch0 → **FastEthernet0/1**. Остальные: Fa0/2, Fa0/3, Fa0/4.",
        "# Концы кабеля сначала **оранжевые**, потом **зелёные**. Чтобы не ждать, нажмите внизу **Fast Forward Time**."],
    s1_note="Красный треугольник — порт не подключён или кабель не тот.",
    s2_t="Шаг 2. IP-адреса",
    s2=["# Щёлкните PC0 → **Desktop** → **IP Configuration**.",
        "# Выбрано **Static**. IPv4 Address: `192.168.1.1`",
        "# Щёлкните в поле **Subnet Mask** — `255.255.255.0` появится сама.",
        "# Default Gateway оставляем пустым. Закройте окно — всё сохраняется.",
        "# Остальные: PC1 — `.2`, PC2 — `.3`, PC3 — `.4`"],
    s2_box=["**Как переименовать**", "", "PC → **Config** → **Display Name**", "",
            "В задании имена — с вашей фамилией (латиницей)."],
    s3_t="Шаг 3. Проверка: ping",
    s3_top="PC0 → Desktop → **Command Prompt** → `ping 192.168.1.3`",
    s3=["- **Reply from** — ответ пришёл, связь есть.",
        "- **time<1ms** — за сколько пришёл ответ.",
        "- **TTL=128** — «срок жизни» пакета (на следующих занятиях).",
        "- **Request timed out** — ответа нет. Одна такая строка в начале — нормально: компьютер сначала узнаёт MAC-адрес."],
    s4_t="Что запомнили компьютер и коммутатор",
    s4_l="PC0 → Command Prompt → `arp -a`",
    s4_lc="PC0 узнал MAC-адрес соседа — это **ARP-таблица**.",
    s4_r="Switch0 → **CLI** → Enter → `show mac address-table`",
    s4_rc="Коммутатор **сам узнал**, кто на каком порту. Мы ничего не настраивали.",
    s4_note="MAC-адреса у всех разные — у вас будут другие цифры.",
    p2=("Опрос 2", "Маска 255.255.255.0. Какой компьютер в одной сети с 192.168.1.1?",
        ["A) 192.168.2.1", "B) 192.168.1.25", "C) 10.0.1.1", "D) 192.1.168.1"]),
    sim_t="Шаг 4. Режим Simulation",
    sim=["# Внизу справа нажмите **Simulation**.",
         "# **Edit Filters** → оставьте только **ARP** и **ICMP**.",
         "# **Add Simple PDU** (закрытый конверт) → щёлкните **PC1**, затем **PC3**.",
         "# Нажимайте **Capture / Forward** по одному разу — конверты делают один шаг.",
         "# Щёлкните по конверту — откроется его содержимое."],
    sim_box=["В режиме Simulation **время остановлено**.", "",
             "Пакет делает шаг, только когда вы нажимаете **Capture / Forward**.", "",
             "Начать заново: **Reset Simulation**."],
    path_t="Путь пакета",
    arp_h="1. ARP-запрос — всем", icmp_h="2. Ping (ICMP) — только PC3",
    arp_c="PC1: «У кого 192.168.1.4? Сообщи свой MAC». Коммутатор рассылает запрос на все порты. Отвечает только PC3.",
    icmp_c="Теперь PC1 знает MAC, а коммутатор знает порт PC3. Ping идёт только к PC3. Результат: **Successful**.",
    osi_t="Внутри конверта: уровни OSI",
    osi_rows=[("Уровень 3\nСетевой", "**IP:** 192.168.1.2 → 192.168.1.4\n**ICMP:** Echo Request (запрос ping)"),
              ("Уровень 2\nКанальный", "**Ethernet:** MAC отправителя → MAC получателя\nВ ARP-запросе получатель: FFFF.FFFF.FFFF (всем)"),
              ("Уровень 1\nФизический", "**Порт:** FastEthernet0 — биты уходят в кабель")],
    osi_side=["- В окне PDU — вкладка **OSI Model**.",
              "- **In Layers** — входящий пакет, **Out Layers** — исходящий.",
              "- На коммутаторе открыты только уровни 1 и 2: он смотрит не на IP, а **на MAC**.",
              "- Это **инкапсуляция**: конверт в конверте. Подробно — на лекции в 16:30."],
    p3=("Опрос 3", "Каким протоколом компьютер узнаёт MAC-адрес соседа?",
        ["A) DNS", "B) DHCP", "C) ARP", "D) HTTP"]),
    var_t="Самостоятельная работа: ваш вариант",
    fam="Familiya",
    var=["- **N** — ваш номер в журнале",
         "- Сеть: `192.168.N.0`, маска `255.255.255.0`",
         "- Компьютеры: `192.168.N.1` … `192.168.N.6`",
         "- Имена латиницей: Familiya-1 … Familiya-6, Familiya-SW1, Familiya-SW2",
         "- Пример: N = 7 → `192.168.7.1` … `192.168.7.6`"],
    var_note="Сейчас 7 минут: поставьте устройства, соедините, назначьте IP. Кто готов — напишите в чат «+».",
    task_t="Задание и оценивание",
    task=[("**Сдать в LMS:**", {"space": 4}),
          "# Файл `Familiya_1-praktika.pkt`",
          "# Скриншот: вся топология, видны имена",
          "# Скриншот: с Familiya-1 `ping 192.168.N.6`",
          "# Скриншот: Simulation — ARP и ICMP, открыто окно PDU",
          "# Скриншот: на Familiya-SW1 `show mac address-table`",
          ("**Срок:** воскресенье, 13 декабря, 23:59", {"space": 10}),
          ("Списанные работы и отчёты, написанные ИИ, не оцениваются.", {"color": RED})],
    grade=[["Критерий", "Баллы"], ["Топология: 2 коммутатора, 6 ПК, верные кабели", "20"],
           ["IP-адреса по варианту", "20"], ["Успешный ping (скриншот)", "20"],
           ["Simulation: ARP + ICMP, окно OSI", "20"], ["Таблица MAC (скриншот)", "10"],
           ["Фамилия в именах, имя файла", "10"], ["**Итого**", "**100**"]],
    p4=("Тестовый вопрос", "По какому адресу коммутатор решает, на какой порт отправить кадр?",
        ["A) По IP-адресу", "B) По MAC-адресу", "C) По номеру порта (80, 443)", "D) По типу кабеля"]),
    sum_t="Итоги",
    summ=["# Сеть = компьютеры + коммутатор + кабели + **IP-адреса из одной сети**.",
          "# **ping** проверяет связь. Перед ним **ARP** узнаёт MAC-адрес соседа.",
          "# **Коммутатор** сам запоминает MAC-адреса и отправляет кадр только на нужный порт."],
    next=["**Сегодня в 16:30** — лекция 1: устройства, модели OSI и TCP/IP.",
          "**Суббота, 12 декабря:** 13:00 — лекция 2, 16:30 — практика 2."],
    poll_hint="Ответьте в опросе BBB.",
    sched_t="Расписание онлайн-занятий",
    sched=[["Дата", "Время", "Занятие"],
           ["пт, 11.12", "15:20", "**Практика 1** (сейчас)"], ["пт, 11.12", "16:30", "Лекция 1"],
           ["сб, 12.12", "13:00", "Лекция 2"], ["сб, 12.12", "16:30", "Практика 2"],
           ["чт, 17.12", "16:30", "Лекция 3"], ["пт, 18.12", "13:00", "Практика 3"],
           ["пт, 18.12", "16:30", "Лекция 4"], ["сб, 19.12", "13:00", "Лекция 5"],
           ["сб, 19.12", "16:30", "Практика 4"], ["вт, 22.12", "14:10", "Практика 5"],
           ["ср, 23.12", "13:00", "Практика 6"], ["пт, 25.12", "16:30", "Практика 7"]],
    sched_note=["Все занятия — в BigBlueButton, ссылки в курсе «Компьютерные сети» (разделы 12–14 недели).",
                "", "Занятия записываются: пропустили — посмотрите запись.",
                "", "На практиках работаем в **Cisco Packet Tracer**."],
),
}


def two_pcs_link(s, sx, sy, sw_w, pcs, colors, arrows, pc_y, labels, subs=None, pw=1.1):
    """Switch (sx, sy) va pastdagi PC'lar. colors/arrows — har PC uchun chiziq rangi va yo'nalishi."""
    left = sx - sw_w / 2
    n = len(pcs)
    for i, cx in enumerate(pcs):
        ax = left + (i + 0.5) * sw_w / n
        a = arrows[i]
        line(s, ax, sy + 0.28, cx, pc_y - 0.25, color=colors[i], width=2.25 if a else 1.5,
             end_arrow=(a == "down"), start_arrow=(a == "up"))
        pc(s, cx, pc_y, labels[i], (subs[i] if subs else None), w=pw, h=0.5, size=13, sub_size=12)


def build(lang):
    t = T[lang]
    d = Deck(t["footer"])
    hint = t["poll_hint"]

    # 1 — sarlavha
    s = d.slide()
    text(s, 0.9, 1.55, 8, 0.5, [t["course"]], size=20, color=BLUE)
    text(s, 0.9, 2.05, 8.5, 0.9, [t["lesson"]], size=40, bold=True, color=NAVY)
    text(s, 0.9, 3.0, 8.0, 1.3, t["topic"].split("\n"), size=28, space=0)
    line(s, 0.95, 4.5, 7.5, 4.5, color=BLUE, width=2)
    text(s, 0.9, 4.65, 8, 0.5, [t["date"]], size=18, color=GRAY)
    dev(s, 10.6, 2.4, "Switch", w=1.8, h=0.5, size=14)
    for i, cx in enumerate([9.4, 10.6, 11.8]):
        line(s, 10.6 - 0.6 + i * 0.6, 2.65, cx, 3.95, color=DARK, width=1.5)
        pc(s, cx, 4.2, f"PC{i}", w=1.0, h=0.5, size=13)

    # 2 — reja
    s = d.slide(t["plan_t"])
    text(s, 0.8, 1.55, 11.8, 3.9, t["plan"], size=24, space=14)
    text(s, 0.8, 5.55, 11.8, 1.1, t["plan_note"], size=18, color=GRAY, space=4)

    if lang == "ru":
        s = d.slide(t["sched_t"])
        table(s, 0.8, 1.45, 6.6, t["sched"], [1.4, 1.0, 2.8], size=15, row_h=0.4, aligns="llll"[:3])
        text(s, 7.9, 1.6, 4.8, 4.5, t["sched_note"], size=18, space=2)

    poll(d, t["p0"][0], t["p0"][1], t["p0"][2], hint,
         notes="Davomat va tayyorgarlik. B/C/D ko'p bo'lsa: kuzatib boring, uyda o'rnatasiz.")

    # o'rnatish
    s = d.slide(t["inst_t"])
    text(s, 0.8, 1.55, 7.6, 4.8, t["inst"], size=22, space=14)
    box(s, 8.8, 1.7, 3.9, 3.6, t["inst_box"], fill=PALE, border=LGRAY, size=17, align="left",
        anchor="top", margin=0.2, space=0)

    # LAN
    s = d.slide(t["lan_t"])
    dev(s, 3.7, 2.3, "Switch", w=2.4)
    xs = [1.3, 2.9, 4.5, 6.1]
    for i, cx in enumerate(xs):
        line(s, 3.7 - 1.2 + (i + 0.5) * 0.6, 2.61, cx, 4.17, color=DARK, width=1.75)
        pc(s, cx, 4.45, f"{t['lan_pc']}{i}", w=1.15, h=0.55)
    text(s, 1.25, 3.1, 1.2, 0.4, [t["lan_cable"]], size=14, color=GRAY)
    text(s, 7.2, 1.6, 5.5, 4.0, t["lan"], size=19, space=12)
    box(s, 0.8, 5.65, 11.9, 0.95, [t["lan_note"]], fill=PALE, border=None, size=18, align="left", margin=0.2)

    # hub vs switch
    s = d.slide(t["hs_t"])
    for k, x0 in enumerate([0.6, 6.95]):
        is_hub = k == 0
        text(s, x0, 1.4, 5.8, 0.5, [t["hub_h"] if is_hub else t["sw_h"]], size=22, bold=True, color=NAVY)
        text(s, x0, 1.85, 5.8, 0.4, [t["hs_sub"]], size=14, color=GRAY)
        dcx, dcy = x0 + 2.75, 3.55
        pc(s, x0 + 0.65, dcy, "A", w=0.9, h=0.5)
        line(s, x0 + 1.1, dcy, dcx - 0.8, dcy, color=ORANGE if is_hub else GREEN, width=2.25, end_arrow=True)
        dev(s, dcx, dcy, "Hub" if is_hub else "Switch", w=1.6, h=0.55, size=15,
            fill=GRAY if is_hub else NAVY)
        for j, (lbl, ty) in enumerate([("B", 2.55), ("C", 3.55), ("D", 4.55)]):
            hit = is_hub or lbl == "C"
            col = (ORANGE if is_hub else GREEN) if hit else LGRAY
            line(s, dcx + 0.8, dcy + (j - 1) * 0.12, x0 + 4.4, ty, color=col, width=2.25 if hit else 1.5,
                 end_arrow=hit)
            pc(s, x0 + 4.9, ty, lbl, w=0.9, h=0.5)
        text(s, x0, 5.15, 5.8, 1.5, [t["hub_c"] if is_hub else t["sw_c"]], size=17)

    # kabellar
    s = d.slide(t["cab_t"])
    table(s, 0.6, 1.45, 12.1, t["cab_rows"], [3.6, 2.6, 5.9], size=16, row_h=0.62)
    cx0 = 0.6 + 12.1 * 3.6 / 12.1 + 0.35
    cx1 = cx0 + 12.1 * 2.6 / 12.1 - 0.7
    for r, (col, dash) in enumerate([("000000", False), ("000000", True), ("00B0F0", False)]):
        yy = 1.45 + 0.62 * (r + 1) + 0.31
        line(s, cx0, yy, cx1, yy, color=col, width=2.5, dash=dash)
    box(s, 0.6, 4.85, 12.1, 1.35, t["cab_note"], fill=PALE, border=None, size=19, align="left", margin=0.25)

    # IP va MAC
    s = d.slide(t["ipmac_t"])
    box(s, 0.8, 1.55, 5.7, 3.3, t["ip_box"], fill=WHITE, border=BLUE, size=18, align="left",
        anchor="top", margin=0.25, space=6)
    box(s, 6.85, 1.55, 5.7, 3.3, t["mac_box"], fill=WHITE, border=BLUE, size=18, align="left",
        anchor="top", margin=0.25, space=6)
    box(s, 0.8, 5.1, 11.75, 1.5, t["mask"], fill=PALE, border=None, size=18, align="left", margin=0.25, space=6)

    poll(d, t["p1"][0], t["p1"][1], t["p1"][2], hint, notes="Javob: B (Copper Straight-Through).")

    # PT oynasi sxemasi
    s = d.slide(t["pt_t"])
    p = t["pt"]
    X0, Y0, WW = 0.8, 1.45, 11.7
    box(s, X0, Y0, WW, 0.32, ["Cisco Packet Tracer"], fill="D9D9D9", border=LGRAY, size=11, align="left")
    box(s, X0, Y0 + 0.32, WW, 0.32, [p["menu"]], fill="F2F2F2", border=LGRAY, size=11, align="left")
    box(s, X0, Y0 + 0.64, WW, 0.42, [p["tools_l"]], fill="F2F2F2", border=LGRAY, size=12, align="left")
    box(s, X0 + 6.3, Y0 + 0.69, 5.3, 0.32, [p["tools_r"]], fill=YELLOW, border=ORANGE, size=12, align="center")
    box(s, X0, Y0 + 1.06, WW, 2.85, None, fill=WHITE, border=LGRAY)
    text(s, X0 + 0.3, Y0 + 1.2, 6, 0.4, [p["work"]], size=16, color=GRAY)
    dev(s, X0 + 7.6, Y0 + 1.9, "Switch0", w=1.5, h=0.42, size=12)
    for i, cx in enumerate([X0 + 6.5, X0 + 7.6, X0 + 8.7]):
        line(s, X0 + 7.6 - 0.5 + i * 0.5, Y0 + 2.11, cx, Y0 + 2.95, color=DARK, width=1.25)
        pc(s, cx, Y0 + 3.15, f"PC{i}", w=0.8, h=0.38, size=11)
    box(s, X0, Y0 + 3.91, WW, 0.36, [p["status_l"]], fill="F2F2F2", border=LGRAY, size=11, align="left")
    box(s, X0 + 8.9, Y0 + 3.94, 2.7, 0.3, [p["status_r"]], fill=YELLOW, border=ORANGE, size=12)
    box(s, X0, Y0 + 4.27, 4.0, 1.0, p["b1"].split("\n"), fill=YELLOW, border=ORANGE, size=12, align="left", anchor="top")
    box(s, X0 + 4.0, Y0 + 4.27, 4.0, 1.0, p["b2"].split("\n"), fill="F2F2F2", border=LGRAY, size=12, align="left", anchor="top")
    box(s, X0 + 8.0, Y0 + 4.27, 3.7, 1.0, p["b3"].split("\n"), fill="F2F2F2", border=LGRAY, size=12, align="left", anchor="top")

    # namoyish topologiyasi
    s = d.slide(t["demo_t"])
    dev(s, 4.0, 2.2, "Switch0 (2960)", w=2.8)
    xs = [1.2, 3.0, 4.95, 6.8]
    for i, cx in enumerate(xs):
        ax = 4.0 - 1.4 + (i + 0.5) * 0.7
        line(s, ax, 2.51, cx, 4.27, color=DARK, width=1.75)
        lx, ly = ax + 0.3 * (cx - ax), 2.51 + 0.3 * 1.76
        text(s, lx - 0.75 if i < 2 else lx + 0.08, ly - 0.15, 0.7, 0.3, [f"Fa0/{i + 1}"], size=12,
             color=GRAY, align="right" if i < 2 else "left")
        pc(s, cx, 4.55, f"PC{i}", f"192.168.1.{i + 1}", w=1.2, h=0.55)
    table(s, 8.2, 1.55, 4.5, t["demo_rows"], [1.6, 2.2], size=17, row_h=0.5)
    text(s, 8.2, 4.3, 4.5, 1.4, t["demo_note"], size=17, space=8)

    # 1-qadam
    s = d.slide(t["s1_t"], notes="Talabalar parallel bajaradi. Har qadamdan keyin chatga '+' so'rang.")
    text(s, 0.8, 1.5, 11.9, 4.6, t["s1"], size=21, space=12)
    text(s, 0.8, 6.2, 11.9, 0.5, [t["s1_note"]], size=16, color=GRAY)

    # 2-qadam
    s = d.slide(t["s2_t"])
    text(s, 0.8, 1.5, 7.5, 5.0, t["s2"], size=21, space=12)
    box(s, 8.7, 1.6, 4.0, 2.8, t["s2_box"], fill=PALE, border=None, size=17, align="left", anchor="top",
        margin=0.22, space=0)

    # 3-qadam ping
    s = d.slide(t["s3_t"])
    text(s, 0.8, 1.4, 11.9, 0.5, [t["s3_top"]], size=20)
    code(s, 0.8, 2.0, 7.4, 3.6, [
        r"C:\>ping 192.168.1.3", "", "Pinging 192.168.1.3 with 32 bytes of data:", "",
        ("Reply from 192.168.1.3: bytes=32 time<1ms TTL=128", GREEN),
        ("Reply from 192.168.1.3: bytes=32 time<1ms TTL=128", GREEN),
        ("Reply from 192.168.1.3: bytes=32 time<1ms TTL=128", GREEN),
        ("Reply from 192.168.1.3: bytes=32 time<1ms TTL=128", GREEN), "",
        "Ping statistics for 192.168.1.3:",
        "    Packets: Sent = 4, Received = 4, Lost = 0 (0% loss),"], size=13)
    text(s, 8.5, 2.0, 4.3, 4.6, t["s3"], size=16, space=8)

    # MAC/ARP jadvallari
    s = d.slide(t["s4_t"])
    text(s, 0.6, 1.4, 5.8, 0.5, [t["s4_l"]], size=18)
    code(s, 0.6, 1.95, 5.8, 1.15, [r"C:\>arp -a",
                                   "  Internet Address      Physical Address      Type",
                                   "  192.168.1.3           00d0.ba8e.4c21        dynamic"], size=11)
    text(s, 0.6, 3.3, 5.8, 1.2, [t["s4_lc"]], size=17)
    text(s, 6.75, 1.4, 6.0, 0.5, [t["s4_r"]], size=18)
    code(s, 6.75, 1.95, 6.0, 2.55, ["Switch>show mac address-table", "          Mac Address Table",
                                    "-------------------------------------------", "",
                                    "Vlan    Mac Address       Type        Ports",
                                    "----    -----------       --------    -----", "",
                                    "   1    0001.c7a3.5b01    DYNAMIC     Fa0/1",
                                    "   1    00d0.ba8e.4c21    DYNAMIC     Fa0/3"], size=12)
    text(s, 6.75, 4.65, 6.0, 1.2, [t["s4_rc"]], size=17)
    text(s, 0.6, 6.2, 12.1, 0.5, [t["s4_note"]], size=15, color=GRAY)

    poll(d, t["p2"][0], t["p2"][1], t["p2"][2], hint, notes="Javob: B (192.168.1.25) — birinchi uchta son bir xil.")

    # Simulation
    s = d.slide(t["sim_t"])
    text(s, 0.8, 1.5, 7.7, 5.0, t["sim"], size=21, space=12)
    box(s, 8.9, 1.6, 3.85, 3.4, t["sim_box"], fill=PALE, border=None, size=17, align="left", anchor="top",
        margin=0.22, space=0)

    # paket yo'li
    s = d.slide(t["path_t"])
    for k, x0 in enumerate([0.6, 6.95]):
        arp = k == 0
        text(s, x0, 1.4, 5.8, 0.5, [t["arp_h"] if arp else t["icmp_h"]], size=20, bold=True, color=NAVY)
        sx, sy = x0 + 2.9, 2.5
        dev(s, sx, sy, "Switch0", w=2.4, h=0.55, size=14)
        xs = [x0 + 0.65, x0 + 2.15, x0 + 3.65, x0 + 5.15]
        if arp:
            cols = [ORANGE, ORANGE, ORANGE, ORANGE]
            arr = ["down", "up", "down", "down"]
        else:
            cols = [LGRAY, GREEN, LGRAY, GREEN]
            arr = [None, "up", None, "down"]
        two_pcs_link(s, sx, sy, 2.4, xs, cols, arr, 4.3, ["PC0", "PC1", "PC2", "PC3"],
                     [None, "192.168.1.2", None, "192.168.1.4"])
        text(s, x0, 5.1, 5.8, 1.6, [t["arp_c"] if arp else t["icmp_c"]], size=16)

    # OSI qatlamlari
    s = d.slide(t["osi_t"])
    y = 1.6
    for lab, desc in t["osi_rows"]:
        box(s, 0.8, y, 1.7, 1.25, lab.split("\n"), fill=NAVY, border=NAVY, size=16, bold=True, color=WHITE)
        box(s, 2.5, y, 5.9, 1.25, desc.split("\n"), fill=PALE, border=LGRAY, size=15, align="left", margin=0.2)
        y += 1.4
    text(s, 8.8, 1.6, 4.0, 4.6, t["osi_side"], size=17, space=10)

    poll(d, t["p3"][0], t["p3"][1], t["p3"][2], hint, notes="Javob: C (ARP).")

    # variant
    s = d.slide(t["var_t"])
    f = t["fam"]
    for k, cx in enumerate([2.2, 5.9]):
        dev(s, cx, 2.5, f"{f}-SW{k + 1}", w=2.2, h=0.55, size=14)
        for j in range(3):
            n = k * 3 + j + 1
            px = cx - 1.2 + j * 1.2
            line(s, cx - 0.6 + j * 0.6, 2.78, px, 4.15, color=DARK, width=1.5)
            pc(s, px, 4.4, f"{f}-{n}", f"192.168.N.{n}", w=1.12, h=0.5, size=12, sub_size=11)
    line(s, 3.3, 2.5, 4.8, 2.5, color=DARK, width=2, dash=True)
    text(s, 2.9, 1.85, 2.3, 0.35, ["Gig0/1 — Gig0/1"], size=12, color=GRAY, align="center")
    text(s, 2.9, 2.62, 2.3, 0.35, ["Cross-Over"], size=12, color=GRAY, align="center")
    text(s, 7.9, 1.5, 4.9, 4.5, t["var"], size=18, space=10)
    box(s, 0.6, 5.85, 12.1, 0.8, [t["var_note"]], fill=PALE, border=None, size=17, align="left", margin=0.2)

    # topshiriq va baholash
    s = d.slide(t["task_t"])
    text(s, 0.6, 1.45, 6.7, 5.3, t["task"], size=17, space=5)
    table(s, 7.5, 1.55, 5.2, t["grade"], [4.0, 1.0], size=15, row_h=0.55, aligns="lc")

    poll(d, t["p4"][0], t["p4"][1], t["p4"][2], hint, notes="Javob: B (MAC manzilga).")

    # xulosa
    s = d.slide(t["sum_t"])
    text(s, 0.8, 1.55, 11.9, 3.3, t["summ"], size=22, space=14)
    box(s, 0.8, 4.95, 11.9, 1.6, t["next"], fill=PALE, border=None, size=18, align="left", margin=0.25, space=6)
    return d


if __name__ == "__main__":
    outs = {"uz": ROOT / "KT/onlayn/1-amaliy/slaydlar.pptx", "ru": ROOT / "KT/onlayn-ru/1-amaliy/slaydlar.pptx"}
    for lang in sys.argv[1:] or ["uz", "ru"]:
        p = build(lang).save(outs[lang])
        export_pdf(p, p.with_suffix(".pdf"))
        print("ok", p)
