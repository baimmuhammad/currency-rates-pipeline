# Currency Rates Pipeline

Project data engineering pertama: pipeline otomatis yang mengambil kurs mata uang harian dan menyimpannya sebagai CSV di repo ini.

## Alur

```
Frankfurter API  ->  fetch_rates.py  ->  data/rates.csv  ->  commit oleh GitHub Actions (harian)
```

- **Sumber:** [Frankfurter](https://frankfurter.dev) (data ECB, gratis, tanpa API key)
- **Base:** USD dan IDR (kurs Rupiah ke mata uang asing); **Mata uang:** USD, IDR, EUR, GBP, JPY, SGD, AUD, CNY, MYR (ubah di `fetch_rates.py`)
- Contoh: baris `base=IDR, currency=USD, rate=0.00006` artinya 1 Rupiah = 0.00006 USD
- **Output:** `data/rates.csv` dengan kolom `date,base,currency,rate`
- **Jadwal:** hari kerja 17:00 UTC, atau manual lewat tab *Actions > Run workflow*

## Menjalankan lokal (opsional)

```
python fetch_rates.py
```

Hanya butuh Python 3.9+ (tanpa library tambahan).

## Ide pengembangan

- Backfill data historis (`/v1/2024-01-01..`)
- Validasi data (rate > 0, tidak ada tanggal kosong)
- Konversi ke Parquet / load ke SQLite atau DuckDB
- Dashboard sederhana (Streamlit)
