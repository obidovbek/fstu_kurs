# -*- coding: utf-8 -*-
"""KT 1-ma'ruza, ruscha (kurs 35, D7 D5 D3) — 11.12 16:30, 1-amaliydan keyin.

Ishga tushirish:  python KT/onlayn/make_slides_1maruza_ru.py
Natija: KT/onlayn-ru/1-maruza/slaydlar.pptx + .pdf
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from pptx_kit import (BLUE, DARK, GRAY, LGRAY, LIGHT, NAVY, PALE, WHITE, Deck, box, dev, export_pdf,
                      line, pc, poll, table, text)

ROOT = Path(__file__).resolve().parents[2]
HINT = "Ответьте в опросе BBB."


def node(s, cx, cy, r=0.17):
    box(s, cx - r, cy - r, 2 * r, 2 * r, None, fill=LIGHT, border=BLUE, shape="oval", bw=1.25)


def build():
    d = Deck("Компьютерные сети · Лекция 1")

    # 1
    s = d.slide()
    text(s, 0.9, 1.55, 8, 0.5, ["Компьютерные сети"], size=20, color=BLUE)
    text(s, 0.9, 2.05, 8.5, 0.9, ["Лекция 1"], size=40, bold=True, color=NAVY)
    text(s, 0.9, 3.0, 8.4, 1.3, ["Карта сети: устройства,", "модели OSI и TCP/IP"], size=28, space=0)
    line(s, 0.95, 4.5, 7.5, 4.5, color=BLUE, width=2)
    text(s, 0.9, 4.65, 8, 0.5, ["Онлайн-занятие · 11 декабря 2026"], size=18, color=GRAY)
    for i in range(4):
        a = math.radians(90 * i + 45)
        node(s, 10.7 + 1.0 * math.cos(a), 3.0 + 1.0 * math.sin(a), r=0.22)
    box(s, 10.35, 2.8, 0.7, 0.4, None, fill=NAVY, border=NAVY)
    for i in range(4):
        a = math.radians(90 * i + 45)
        line(s, 10.7 + 0.25 * math.cos(a), 3.0 + 0.2 * math.sin(a), 10.7 + 0.8 * math.cos(a),
             3.0 + 0.8 * math.sin(a), color=DARK, width=1.5)

    # 2
    s = d.slide("О чём сегодня")
    text(s, 0.8, 1.55, 11.8, 3.6, [
        "# **Из чего состоит сеть**: устройства, среда передачи, правила (протоколы).",
        "# **Модели**: OSI — 7 уровней, TCP/IP — 4 уровня. Что делает каждый уровень.",
        "# **Инкапсуляция**: как данные «упаковываются в конверты»."], size=24, space=16)
    box(s, 0.8, 5.0, 11.9, 1.4, [
        "Час назад на практике вы видели ARP, ping и окно PDU в Packet Tracer.",
        "Сейчас разберём, что за этим стоит. Занятие записывается."],
        fill=PALE, border=None, size=18, align="left", margin=0.25, space=4)

    poll(d, "Опрос", "Получилось ли у вас на практике выполнить ping?",
         ["A) Да, всё работает", "B) Нет, была ошибка", "C) Packet Tracer ещё не установлен",
          "D) Не был(а) на практике"], HINT, notes="Davomat. B/C ko'p bo'lsa: dars oxirida 2 daqiqa savollar.")

    # 4 сеть
    s = d.slide("Что такое компьютерная сеть")
    text(s, 0.8, 1.45, 11.9, 0.9, [
        "**Компьютерная сеть** — устройства, соединённые каналами связи для обмена данными."], size=21)
    xs = [1.7, 4.75, 7.8, 11.0]
    names = ["Компьютер", "Коммутатор", "Маршрутизатор", "Сервер"]
    roles = ["конечное устройство", "промежуточное", "промежуточное", "конечное устройство"]
    media = ["кабель", "кабель", "оптика"]
    for i, (cx, nm) in enumerate(zip(xs, names)):
        if i in (1, 2):
            dev(s, cx, 3.0, nm, w=2.3, h=0.6, size=15)
        else:
            pc(s, cx, 3.0, nm, w=2.0, h=0.6, size=15)
        text(s, cx - 1.2, 3.35, 2.4, 0.4, [roles[i]], size=13, color=GRAY, align="center")
        if i < 3:
            line(s, cx + (1.0 if i == 0 else 1.15), 3.0, xs[i + 1] - (1.15 if i < 2 else 1.0), 3.0,
                 color=DARK, width=2, dash=(i == 2))
            text(s, (cx + xs[i + 1]) / 2 - 0.6, 2.55, 1.2, 0.35, [media[i]], size=13, color=GRAY, align="center")
    for k, (h, b) in enumerate([("Конечные устройства", "Здесь данные появляются и сюда приходят: ПК, телефон, сервер."),
                                ("Промежуточные устройства", "Доставляют данные: коммутатор, маршрутизатор, точка доступа."),
                                ("Среда передачи", "Медный кабель, оптоволокно или радиоволны (Wi-Fi).")]):
        box(s, 0.8 + k * 4.0, 4.25, 3.75, 1.55, [f"**{k + 1}. {h}**", b], fill=PALE, border=None, size=16,
            align="left", anchor="top", margin=0.18, space=4)
    text(s, 0.8, 6.0, 11.9, 0.5, ["И ещё **протоколы** — правила, по которым устройства «разговаривают»."], size=17)

    # 5 промежуточные
    s = d.slide("Промежуточные устройства")
    table(s, 0.6, 1.5, 12.1, [
        ["Устройство", "Что делает", "На что смотрит"],
        ["**Hub** (концентратор)", "Отправляет сигнал на все порты", "Ни на что"],
        ["**Switch** (коммутатор)", "Отправляет только нужному компьютеру", "MAC-адрес"],
        ["**Router** (маршрутизатор)", "Соединяет разные сети, выбирает путь", "IP-адрес"],
        ["**Access point** (точка доступа)", "Подключает беспроводные устройства", "Wi-Fi"]],
        [3.6, 5.5, 3.0], size=18, row_h=0.62)
    box(s, 0.6, 4.9, 12.1, 1.2, ["Домашний Wi-Fi-роутер — это три устройства в одном корпусе: "
                                 "**маршрутизатор + коммутатор + точка доступа**."],
        fill=PALE, border=None, size=19, align="left", margin=0.25)

    # 6 история
    s = d.slide("Немного истории")
    line(s, 0.8, 3.0, 12.5, 3.0, color=LGRAY, width=3)
    ev = [("1969", "ARPANET:\n4 компьютера"), ("1971", "Электронная почта,\nсимвол «@»\n(Р. Томлинсон)"),
          ("1973", "Ethernet\n(Р. Меткалф, Xerox)"), ("1983", "ARPANET → TCP/IP.\nДень рождения\nИнтернета"),
          ("1991", "World Wide Web\n(Т. Бернерс-Ли)"), ("1997", "Wi-Fi\n(IEEE 802.11)")]
    for i, (y, c) in enumerate(ev):
        cx = 1.5 + i * 2.05
        box(s, cx - 0.65, 2.15, 1.3, 0.5, [y], fill=NAVY, border=NAVY, size=18, bold=True, color=WHITE)
        node(s, cx, 3.0, r=0.12)
        text(s, cx - 1.0, 3.3, 2.0, 1.6, c.split("\n"), size=15, align="center", space=0)
    text(s, 0.8, 5.3, 11.9, 1.0, ["TCP/IP придумали **Винтон Серф и Роберт Кан** — их называют «отцами Интернета». "
                                  "Подробнее — в LMS: «Лекция 1 (текст лекции)»."], size=17, color=DARK)

    poll(d, "Опрос 1", "Какое устройство соединяет разные сети и выбирает путь?",
         ["A) Концентратор", "B) Коммутатор", "C) Маршрутизатор", "D) Принтер"], HINT, notes="Javob: C.")

    # 8 размеры
    s = d.slide("Сети по размеру")
    table(s, 0.6, 1.5, 12.1, [
        ["Тип", "Охват", "Пример"],
        ["**PAN** — персональная", "1–10 м", "Bluetooth-наушники, часы"],
        ["**LAN** — локальная", "комната, здание, кампус", "Компьютерный класс в университете"],
        ["**MAN** — городская", "город", "Сеть городского провайдера"],
        ["**WAN** — глобальная", "страна, весь мир", "Интернет"]],
        [3.6, 3.4, 5.1], size=19, row_h=0.66)
    text(s, 0.6, 5.1, 12.1, 0.8, ["На практике мы собрали **LAN**: один коммутатор и несколько компьютеров."], size=18)

    # 9 топологии
    s = d.slide("Топологии — как соединены устройства")
    titles = ["Шина", "Звезда", "Кольцо", "Полносвязная (mesh)"]
    for k in range(4):
        x0 = 0.6 + k * 3.1
        cx, cy = x0 + 1.45, 2.65
        if k == 0:
            line(s, x0 + 0.2, 2.9, x0 + 2.7, 2.9, color=DARK, width=2.5)
            for j in range(4):
                xx = x0 + 0.5 + j * 0.6
                line(s, xx, 2.25, xx, 2.9, color=DARK, width=1.5)
                node(s, xx, 2.1)
        elif k == 1:
            for j in range(6):
                a = math.radians(60 * j + 30)
                line(s, cx, cy, cx + 0.85 * math.cos(a), cy + 0.85 * math.sin(a), color=DARK, width=1.5)
                node(s, cx + 0.85 * math.cos(a), cy + 0.85 * math.sin(a))
            box(s, cx - 0.25, cy - 0.17, 0.5, 0.34, None, fill=NAVY, border=NAVY)
        else:
            n = 6 if k == 2 else 5
            pts = [(cx + 0.85 * math.cos(math.radians(360 / n * j - 90)),
                    cy + 0.85 * math.sin(math.radians(360 / n * j - 90))) for j in range(n)]
            pairs = [(j, (j + 1) % n) for j in range(n)] if k == 2 else \
                [(a, b) for a in range(n) for b in range(a + 1, n)]
            for a, b in pairs:
                line(s, *pts[a], *pts[b], color=DARK, width=1.25)
            for p in pts:
                node(s, *p)
        text(s, x0, 3.75, 2.9, 0.45, [titles[k]], size=18, bold=True, color=NAVY, align="center")
    text(s, 0.8, 4.4, 5.9, 2.3, ["- **Звезда** — сегодня чаще всего. Сломался центральный коммутатор — сеть стоит.",
                                 "- **Шина** — оборвался кабель — не работают все."], size=17, space=8)
    text(s, 6.9, 4.4, 5.9, 2.3, ["- **Кольцо** — старые сети Token Ring, FDDI.",
                                 "- **Mesh** — надёжно, но дорого: магистрали Интернета."], size=17, space=8)

    # 10 стандарты
    s = d.slide("Стандарты — зачем они нужны")
    text(s, 0.6, 1.45, 12.1, 0.6, ["Чтобы устройства разных фирм понимали друг друга."], size=20)
    table(s, 0.6, 2.15, 12.1, [
        ["Организация", "Что выпускает"],
        ["**IEEE 802**", "802.3 — Ethernet (проводная сеть), 802.11 — Wi-Fi, 802.15 — Bluetooth"],
        ["**IETF**", "Протоколы Интернета: IP, TCP, HTTP (документы RFC)"],
        ["**ISO**", "Модель OSI"],
        ["**ITU**", "Стандарты телекоммуникаций и мобильной связи"]],
        [2.4, 9.7], size=18, row_h=0.62)

    poll(d, "Опрос 2", "Какая топология чаще всего используется в офисных сетях?",
         ["A) Шина", "B) Звезда", "C) Кольцо", "D) Полносвязная (mesh)"], HINT, notes="Javob: B.")

    # 12 уровни
    s = d.slide("Зачем сеть делят на уровни")
    text(s, 0.8, 1.55, 6.0, 4.5, [
        "Передать данные — сложная задача. Её разбили на части: **каждый уровень делает только свою работу**.",
        "", "Заменили один уровень (кабель → Wi-Fi) — остальные не меняются."], size=20, space=6)
    box(s, 7.3, 1.6, 5.4, 4.2, ["**Пример — обычная почта**", "",
                                "1. Вы пишете письмо.", "2. Кладёте в конверт, пишете адрес.",
                                "3. Почта сортирует и выбирает путь.", "4. Машина или самолёт везёт.", "",
                                "О машине вы не думаете — это работа другого «уровня»."],
        fill=PALE, border=None, size=18, align="left", anchor="top", margin=0.25, space=2)

    # 13 OSI
    s = d.slide("Модель OSI — 7 уровней")
    table(s, 0.5, 1.42, 12.3, [
        ["№", "Уровень", "Что делает", "Единица", "Пример"],
        ["7", "Прикладной", "Связь программы и пользователя", "данные", "HTTP, DNS, SMTP"],
        ["6", "Представления", "Формат, шифрование, сжатие", "данные", "JPEG, TLS"],
        ["5", "Сеансовый", "Открыть и закрыть сеанс", "данные", "сеанс связи"],
        ["4", "Транспортный", "Надёжная доставка, порты", "**сегмент**", "TCP, UDP"],
        ["3", "Сетевой", "Адресация и выбор пути", "**пакет**", "IP, маршрутизатор"],
        ["2", "Канальный", "Доставка соседнему устройству", "**кадр**", "Ethernet, MAC, коммутатор"],
        ["1", "Физический", "Биты → сигнал в кабеле", "**бит**", "кабель, концентратор"]],
        [0.6, 2.2, 4.2, 1.6, 3.7], size=16, row_h=0.56, aligns="cllll")
    text(s, 0.5, 6.05, 12.3, 0.5, ["Запомнить снизу вверх (1→7): **P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way"],
         size=17, color=DARK)

    # 14 три адреса
    s = d.slide("Три адреса")
    items = [("MAC-адрес", "уровень 2", "«Паспорт» устройства, записан в сетевую карту", "00:1A:2B:3C:4D:5E"),
             ("IP-адрес", "уровень 3", "«Почтовый адрес» — зависит от сети", "192.168.1.10"),
             ("Порт", "уровень 4", "«Номер квартиры» — какой программе", "HTTP 80, HTTPS 443")]
    for k, (h, lv, desc, ex) in enumerate(items):
        box(s, 0.6 + k * 4.1, 1.6, 3.9, 3.0, [f"**{h}**", (lv, {"color": GRAY, "size": 15}), "", desc, "",
                                               (ex, {"font": "Consolas", "size": 18, "color": NAVY})],
            fill=WHITE, border=BLUE, size=18, align="left", anchor="top", margin=0.22, space=2)
    box(s, 0.6, 5.0, 12.1, 1.1, ["Концентратор работает на уровне 1, коммутатор — на уровне 2 (MAC), "
                                 "маршрутизатор — на уровне 3 (IP)."],
        fill=PALE, border=None, size=19, align="left", margin=0.25)

    # 15 TCP/IP
    s = d.slide("Модель TCP/IP и модель OSI")
    for x, w, h in [(0.8, 3.0, "OSI (7 уровней)"), (4.1, 3.0, "TCP/IP (4 уровня)"), (7.4, 5.3, "Протоколы")]:
        text(s, x, 1.38, w, 0.45, [h], size=16, bold=True, color=NAVY)
    osi = ["7 Прикладной", "6 Представления", "5 Сеансовый", "4 Транспортный", "3 Сетевой", "2 Канальный",
           "1 Физический"]
    y0, rh = 1.85, 0.5
    for i, nm in enumerate(osi):
        box(s, 0.8, y0 + i * rh, 3.0, rh, [nm], fill=PALE, border=LGRAY, size=15, align="left", margin=0.15)
    tcp = [("Прикладной", 0, 3, "HTTP, DNS, FTP, SMTP"), ("Транспортный", 3, 1, "TCP, UDP"),
           ("Интернет", 4, 1, "IP, ICMP, ARP"), ("Сетевого доступа", 5, 2, "Ethernet, Wi-Fi")]
    for nm, start, span, prot in tcp:
        box(s, 4.1, y0 + start * rh, 3.0, span * rh, [nm], fill=LIGHT, border=BLUE, size=16, bold=True, color=NAVY)
        text(s, 7.4, y0 + start * rh, 5.3, span * rh, [prot], size=17, anchor="middle")
    box(s, 0.8, 5.65, 11.9, 0.9, ["**OSI** — модель для изучения. **TCP/IP** — так на самом деле работает Интернет."],
        fill=PALE, border=None, size=18, align="left", margin=0.25)

    # 16 инкапсуляция
    s = d.slide("Инкапсуляция: данные в конвертах")
    C = {"Данные": "DDEBF7", "Порт": "FFF2CC", "IP": "E2EFDA", "MAC": "FCE4D6", "FCS": "EDEDED"}
    rows = [("Прикладной", ["Данные"], "данные"), ("Транспортный", ["Порт", "Данные"], "сегмент"),
            ("Сетевой", ["IP", "Порт", "Данные"], "пакет"), ("Канальный", ["MAC", "IP", "Порт", "Данные", "FCS"], "кадр")]
    W = {"Данные": 2.6, "Порт": 1.1, "IP": 1.1, "MAC": 1.1, "FCS": 0.9}
    for i, (lv, parts, unit) in enumerate(rows):
        y = 1.5 + i * 0.78
        text(s, 0.6, y, 2.5, 0.58, [lv], size=16, anchor="middle", color=GRAY)
        x = 10.0 - sum(W[p] for p in parts)
        for ptxt in parts:
            box(s, x, y, W[ptxt], 0.58, [ptxt], fill=C[ptxt], border=LGRAY, size=15, bold=(ptxt == parts[0] and i > 0))
            x += W[ptxt]
        text(s, 10.25, y, 2.5, 0.58, [f"→ **{unit}**"], size=17, anchor="middle")
    y = 1.5 + 4 * 0.78
    text(s, 0.6, y, 2.5, 0.58, ["Физический"], size=16, anchor="middle", color=GRAY)
    box(s, 3.2, y, 6.8, 0.58, ["0101101001110010101100010110…"], fill=WHITE, border=LGRAY, size=15, font="Consolas")
    text(s, 10.25, y, 2.5, 0.58, ["→ **биты**"], size=17, anchor="middle")
    box(s, 0.6, 5.55, 12.1, 1.15, ["У получателя — наоборот: каждый уровень снимает свой «конверт» (деинкапсуляция).",
                                   "На практике это было окно PDU: Layer 3 — IP, Layer 2 — MAC, Layer 1 — порт."],
        fill=PALE, border=None, size=17, align="left", margin=0.25, space=4)

    poll(d, "Опрос 3", "На каком уровне модели OSI работает маршрутизатор?",
         ["A) 1 — физический", "B) 2 — канальный", "C) 3 — сетевой", "D) 7 — прикладной"], HINT, notes="Javob: C.")
    poll(d, "Опрос 4", "Как называется единица данных транспортного уровня?",
         ["A) Бит", "B) Кадр", "C) Пакет", "D) Сегмент"], HINT, notes="Javob: D.")

    # 19 кабели
    s = d.slide("Физическая среда: кабели")
    table(s, 0.6, 1.45, 12.1, [
        ["Среда", "Скорость и расстояние", "Где"],
        ["**Витая пара** UTP (Cat5e, Cat6)", "1–10 Гбит/с, до 100 м", "Офис, дом"],
        ["**Коаксиальный** кабель", "старые сети", "Кабельное ТВ, сейчас редко"],
        ["**Оптоволокно**", "10–100+ Гбит/с, километры", "Провайдеры, между зданиями"],
        ["**Беспроводная** (Wi-Fi)", "сотни Мбит/с, около 50 м", "Дом, кафе, аудитория"]],
        [4.3, 3.8, 4.0], size=18, row_h=0.6)
    box(s, 0.6, 4.75, 5.9, 1.6, ["**Пропускная способность** — сколько бит в секунду (Мбит/с). «Ширина трубы»."],
        fill=PALE, border=None, size=17, align="left", anchor="top", margin=0.22)
    box(s, 6.8, 4.75, 5.9, 1.6, ["**Задержка** — за сколько миллисекунд доходит пакет. Её показывает ping (time=…)."],
        fill=PALE, border=None, size=17, align="left", anchor="top", margin=0.22)

    # 20 Ethernet
    s = d.slide("Ethernet и старые технологии WAN")
    text(s, 0.6, 1.45, 12.1, 1.3, ["**Ethernet (IEEE 802.3)** — основная технология локальных сетей.",
                                   "10 Мбит/с → Fast Ethernet 100 Мбит/с → Gigabit Ethernet 1 Гбит/с → 10G и выше."],
         size=19, space=8)
    text(s, 0.6, 2.75, 12, 0.4, ["Кадр Ethernet:"], size=16, color=GRAY)
    parts = [("MAC получателя", 2.3, "6 байт", "FCE4D6"), ("MAC отправителя", 2.3, "6 байт", "FCE4D6"),
             ("Тип", 1.0, "2 байта", "EDEDED"), ("Данные (IP-пакет)", 4.2, "46–1500 байт", "E2EFDA"),
             ("FCS", 1.0, "4 байта", "EDEDED")]
    x = 1.25
    for nm, w, sz, col in parts:
        box(s, x, 3.2, w, 0.7, [nm], fill=col, border=LGRAY, size=15, bold=True)
        text(s, x, 3.95, w, 0.35, [sz], size=12, color=GRAY, align="center")
        x += w
    box(s, 0.6, 4.75, 12.1, 1.3, ["**X.25, Frame Relay, ATM** — раньше соединяли города и страны. "
                                  "Сегодня их заменили оптика и MPLS."],
        fill=PALE, border=None, size=18, align="left", margin=0.25)

    # 21 итоги
    s = d.slide("Итоги: три главные мысли")
    for k, b in enumerate(["Сеть = конечные устройства + промежуточные устройства + среда + стандарты.",
                           "OSI — 7 уровней, TCP/IP — 4. У каждого уровня своя задача, единица данных и адрес.",
                           "При отправке данные упаковываются (инкапсуляция), при получении — распаковываются."]):
        box(s, 0.6 + k * 4.1, 1.7, 3.9, 3.4, [(str(k + 1), {"size": 36, "bold": True, "color": BLUE}), "", b],
            fill=PALE, border=None, size=19, align="left", anchor="top", margin=0.25, space=2)

    poll(d, "Тестовый вопрос 1", "По какому адресу работает коммутатор?",
         ["A) IP-адрес", "B) MAC-адрес", "C) Порт", "D) DNS-имя"], HINT, notes="Javob: B.")
    poll(d, "Тестовый вопрос 2", "Стандарт IEEE 802.11 — это…",
         ["A) Ethernet", "B) Wi-Fi", "C) Bluetooth", "D) ATM"], HINT, notes="Javob: B.")
    poll(d, "Тестовый вопрос 3", "На каком уровне модели TCP/IP работает HTTP?",
         ["A) Прикладной", "B) Транспортный", "C) Интернет", "D) Сетевого доступа"], HINT, notes="Javob: A.")

    # 25
    s = d.slide("Домашнее задание и следующее занятие")
    text(s, 0.8, 1.6, 11.9, 2.6, [
        "- Выполнить задание практики 1 в Packet Tracer — до **воскресенья, 13 декабря, 23:59**.",
        "- Прочитать в LMS: «Лекция 1 (текст лекции)».",
        "- Кто ещё не установил Packet Tracer — установить сегодня (netacad.com)."], size=21, space=12)
    box(s, 0.8, 4.6, 11.9, 1.3, ["**Завтра, суббота 12 декабря:** 13:00 — лекция 2, 16:30 — практика 2."],
        fill=PALE, border=None, size=20, align="left", margin=0.25)
    return d


if __name__ == "__main__":
    p = build().save(ROOT / "KT/onlayn-ru/1-maruza/slaydlar.pptx")
    export_pdf(p, p.with_suffix(".pdf"))
    print("ok", p)
