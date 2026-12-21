#!/usr/bin/env python3
"""Генератор выдуманной выписки по карте: июнь–ноябрь 2026. Seed фиксирован."""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(2026)
START, END = date(2026, 6, 1), date(2026, 11, 30)
ROOT = Path(__file__).resolve().parent.parent

rows = []  # (date, amount, merchant, description)


SCALE = 20  # суммы в коде заданы «в старых единицах»; делим на 20, чтобы получить реалистичные PLN


def add(d, amount, merchant, desc="Покупка"):
    if START <= d <= END:
        rows.append((d, round(amount / SCALE, 2), merchant, desc))


def rnd(mu, sigma=0.35):
    return random.lognormvariate(0, sigma) * mu


def random_day(y, m):
    nxt = date(y + (m == 12), m % 12 + 1, 1)
    last = (nxt - timedelta(days=1)).day
    return date(y, m, random.randint(1, last))


GROCERY = ["Sklep Zielony Rynek 77", "SuperŚwież 24", "Warzywniak Pod Lipą", "Sklep Zielony Rynek 12", "Piekarnia Chlebak"]
CAFE = ["Kawiarnia Ziarno", "Pizzeria Piec Rzymski", "Bistro Lawasz", "JedzDom Dostawa", "Kawiarnia Ziarno", "Sushi Tanuki"]
TRANSPORT = ["Taksówka Miejska Go", "Taksówka Miejska Go", "Stacja Paliw Wektor", "AutoSharing Jazda", "Karta Miejska doładowanie"]
PHARM = ["Apteka Plus", "Klinika Zdrowie+", "Apteka Plus"]
FUN = ["KinoPark", "Sklep z grami PixelHub", "Sala Koncertowa Aura", "KinoPark"]
HOME = ["Odzież StylMarket", "MeblDom", "Obuwie Krok", "Artykuły Domowe Przytulnie"]
MARKET = ["Targowisko Online Lajt", "Targowisko Online Lajt", "Bankomat Wypłata"]

for y, m in [(2026, k) for k in range(6, 12)]:
    # --- регулярные платежи ---
    add(date(y, m, 3), -38000, "Wynajem mieszkania Dom-Rent sp. z o.o.", "Аренда жилья")
    add(date(y, m, 15), -rnd(6500 if m < 10 else 8200, 0.08), "Spółdzielnia Przytulny Dom", "Коммунальные услуги")
    add(date(y, m, 8), -750, "InternetLinia", "Оплата интернета")
    add(date(y, m, 12), -600, "MobiŁączność", "Оплата мобильной связи")
    add(date(y, m, 14), -399, "Strumyk+ Wideo", "Оплата подписки")
    add(date(y, m, 21), -249, "MuzykaBox", "Оплата подписки")
    add(date(y, m, 10), 60000, "Pracodawca Stokrotka-Soft sp. z o.o.", "Аванс")
    add(date(y, m, 25), 85000, "Pracodawca Stokrotka-Soft sp. z o.o.", "Зарплата")

    # --- повседневные траты ---
    for _ in range(random.randint(11, 14)):
        add(random_day(y, m), -rnd(1700, 0.55), random.choice(GROCERY))
    for _ in range(random.randint(8, 11)):
        add(random_day(y, m), -rnd(780, 0.5), random.choice(CAFE))
    for _ in range(random.randint(9, 12)):
        merch = random.choice(TRANSPORT)
        base = 2800 if "Stacja Paliw" in merch else 450 if "Karta Miejska" in merch else 520
        add(random_day(y, m), -rnd(base, 0.45), merch)
    for _ in range(random.randint(1, 3)):
        add(random_day(y, m), -rnd(1400, 0.6), random.choice(PHARM))
    for _ in range(random.randint(2, 4)):
        add(random_day(y, m), -rnd(1500, 0.6), random.choice(FUN))
    for _ in range(random.randint(1, 3)):
        add(random_day(y, m), -rnd(3800, 0.7), random.choice(HOME))
    for _ in range(random.randint(1, 3)):
        merch = random.choice(MARKET)
        add(random_day(y, m), -(random.choice([3000, 5000, 10000]) if "Bankomat" in merch else rnd(2200, 0.7)),
            merch, "Снятие наличных" if "Bankomat" in merch else "Покупка")

# --- разовые события ---
add(date(2026, 7, 12), -28400, "Bilety Lotnicze Skrzydła", "Авиабилеты")
add(date(2026, 7, 13), -3100, "Bilety Lotnicze Skrzydła", "Выбор места и багаж")
add(date(2026, 7, 21), -46800, "Hotel Morska Bryza", "Проживание, 7 ночей")
add(date(2026, 7, 28), -9400, "Wycieczki Tur-Przewodnik", "Экскурсионные услуги")
add(date(2026, 8, 17), -31990, "TechnoŚwiat", "Покупка: смартфон")
add(date(2026, 9, 2), -7800, "Papiernicza Uczniak", "Покупка")
add(date(2026, 10, 9), -14500, "Klinika Zdrowie+", "Стоматология")
add(date(2026, 11, 27), -42990, "TechnoŚwiat", "Покупка: ноутбук (распродажа)")
add(date(2026, 11, 29), -8600, "Odzież StylMarket", "Подарки")
add(date(2026, 11, 30), -5400, "MeblDom", "Подарки")
add(date(2026, 9, 18), 2150, "Targowisko Online Lajt", "Возврат товара")
add(date(2026, 10, 22), 1290, "Apteka Plus", "Возврат")
add(date(2026, 8, 31), 15000, "Pracodawca Stokrotka-Soft sp. z o.o.", "Премия")

rows.sort(key=lambda r: (r[0], r[2]))
out = ROOT / "data" / "statement.csv"
out.parent.mkdir(exist_ok=True)
with out.open("w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["date", "amount", "merchant", "description"])
    for d, a, mer, desc in rows:
        w.writerow([d.isoformat(), f"{a:.2f}", mer, desc])
print(f"Записано {len(rows)} операций -> {out}")
