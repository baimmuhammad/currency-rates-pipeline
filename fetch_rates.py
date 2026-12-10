"""Ambil kurs mata uang terbaru dan tambahkan ke data/rates.csv.

Sumber: Frankfurter API (https://frankfurter.dev) - gratis, tanpa API key.
Format CSV (long format): date,base,currency,rate
Skrip ini idempotent: menjalankannya dua kali pada hari yang sama tidak membuat duplikat.
"""
import csv
import json
import sys
import urllib.request
from pathlib import Path

BASES = ["USD", "IDR"]
CURRENCIES = ["USD", "IDR", "EUR", "GBP", "JPY", "SGD", "AUD", "CNY", "MYR"]
OUTPUT = Path(__file__).parent / "data" / "rates.csv"
FIELDS = ["date", "base", "currency", "rate"]


def fetch(base):
    symbols = [c for c in CURRENCIES if c != base]
    url = f"https://api.frankfurter.dev/v1/latest?base={base}&symbols={','.join(symbols)}"
    with urllib.request.urlopen(url, timeout=30) as resp:
        return json.load(resp)


def load_existing():
    if not OUTPUT.exists():
        return []
    with OUTPUT.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    rows = load_existing()
    seen = {(r["date"], r["base"], r["currency"]) for r in rows}

    new_rows = []
    for base in BASES:
        payload = fetch(base)
        date, rates = payload["date"], payload["rates"]
        new_rows += [
            {"date": date, "base": base, "currency": cur, "rate": rate}
            for cur, rate in sorted(rates.items())
            if (date, base, cur) not in seen
        ]
    if not new_rows:
        print("Tidak ada data baru.")
        return 0

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    write_header = not OUTPUT.exists()
    with OUTPUT.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if write_header:
            writer.writeheader()
        writer.writerows(new_rows)
    print(f"Menambahkan {len(new_rows)} baris.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
