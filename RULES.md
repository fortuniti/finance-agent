# Правила категоризации

Правила применяются сверху вниз, первое совпавшее выигрывает. Поиск подстроки без учёта регистра в поле `merchant` (и `description`, где указано «любое поле»). Реализация: `scripts/categorize.py`.

| # | Категория | Где ищем | Ключевые слова |
|---|---|---|---|
| 1 | Доход | любое поле, только amount > 0 | pracodawca, возврат |
| 2 | Жильё | любое | wynajem, spółdzielnia |
| 3 | Путешествия | любое | bilety lotnicze, hotel, wycieczki |
| 4 | Подписки и связь | любое | internetlinia, mobiłączność, strumyk+, muzykabox, подписк |
| 5 | Здоровье | любое | apteka, klinika |
| 6 | Продукты | магазин | sklep zielony, superśwież, warzywniak, piekarnia |
| 7 | Кафе и рестораны | магазин | kawiarnia, pizzeria, bistro, jedzdom, sushi |
| 8 | Транспорт | магазин | taksówka, karta miejska, stacja paliw, autosharing |
| 9 | Развлечения | магазин | kinopark, pixelhub, sala koncertowa |
| 10 | Одежда и дом | магазин | odzież, mebl, obuwie, artykuły domowe, technoświat, papiernicza |
| — | Прочее | всё остальное (расходы) | Targowisko Online (маркетплейс), Bankomat (снятие наличных) |

Нюансы:
- Возврат из аптеки или с маркетплейса — это amount > 0, поэтому он идёт в «Доход» и не уменьшает расходы по категории.
- «Подарки» в магазине одежды/мебели остаются в «Одежда и дом» (по магазину).
- Маркетплейс и банкомат намеренно оставлены в «Прочее»: по названию магазина нельзя понять, что куплено.
