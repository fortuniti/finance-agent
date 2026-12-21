#!/usr/bin/env python3
"""Категоризация: первое совпавшее правило выигрывает. Поиск подстрок без учёта регистра."""
import csv
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# (категория, где искать, ключевые слова). Порядок важен.
RULES = [
    ("Доход",             "any", ["pracodawca", "возврат"]),  # только amount > 0
    ("Жильё",             "any", ["wynajem", "spółdzielnia"]),
    ("Путешествия",       "any", ["bilety lotnicze", "hotel", "wycieczki"]),
    ("Подписки и связь",  "any", ["internetlinia", "mobiłączność", "strumyk+", "muzykabox", "подписк"]),
    ("Здоровье",          "any", ["apteka", "klinika"]),
    ("Продукты",          "merchant", ["sklep zielony", "superśwież", "warzywniak", "piekarnia"]),
    ("Кафе и рестораны",  "merchant", ["kawiarnia", "pizzeria", "bistro", "jedzdom", "sushi"]),
    ("Транспорт",         "merchant", ["taksówka", "karta miejska", "stacja paliw", "autosharing"]),
    ("Развлечения",       "merchant", ["kinopark", "pixelhub", "sala koncertowa"]),
    ("Одежда и дом",      "merchant", ["odzież", "mebl", "obuwie", "artykuły domowe", "technoświat", "papiernicza"]),
]
FALLBACK = "Прочее"


def categorize(merchant, description, amount):
    m, d = merchant.lower(), description.lower()
    for cat, where, kws in RULES:
        if cat == "Доход":
            if amount > 0 and any(k in m or k in d for k in kws):
                return cat
            continue
        text = m + " " + d if where == "any" else m
        if any(k in text for k in kws):
            return cat
    return "Доход" if amount > 0 else FALLBACK


rows = list(csv.DictReader((ROOT / "data" / "statement.csv").open(encoding="utf-8")))
for r in rows:
    r["category"] = categorize(r["merchant"], r["description"], float(r["amount"]))

with (ROOT / "data" / "statement_categorized.csv").open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["date", "amount", "merchant", "description", "category"])
    w.writeheader()
    w.writerows(rows)

cnt, tot, ex = Counter(), defaultdict(float), defaultdict(list)
for r in rows:
    c = r["category"]
    cnt[c] += 1
    tot[c] += float(r["amount"])
    if r["merchant"] not in ex[c] and len(ex[c]) < 3:
        ex[c].append(r["merchant"])
n = len(rows)
print(f"Всего операций: {n}")
for c, k in cnt.most_common():
    print(f"{c:20s} {k:4d} ({k/n:5.1%})  сумма {tot[c]:>12,.0f}  | {', '.join(ex[c])}")
