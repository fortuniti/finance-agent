#!/usr/bin/env python3
"""Собирает автономный dashboard.html (данные встроены, без внешних зависимостей)."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
rows = [
    {"d": r["date"], "a": float(r["amount"]), "m": r["merchant"], "c": r["category"]}
    for r in csv.DictReader((ROOT / "data" / "statement_categorized.csv").open(encoding="utf-8"))
]
html = (ROOT / "scripts" / "dashboard_template.html").read_text(encoding="utf-8")
html = html.replace("__DATA__", json.dumps(rows, ensure_ascii=False))
(ROOT / "dashboard.html").write_text(html, encoding="utf-8")
print(f"dashboard.html собран, операций: {len(rows)}")
