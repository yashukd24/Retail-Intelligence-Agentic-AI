"""Step 1 - Collect the data.

Usage:
    python src/get_data.py            # download the real UCI Online Retail dataset
    python src/get_data.py --sample   # synthetic data (same schema) for smoke-testing only
    python src/get_data.py --xlsx "Online Retail.xlsx"   # convert a manually downloaded file
"""
import argparse, io, zipfile
import numpy as np
import pandas as pd
from config import RAW_FILE, UCI_ZIP_URL, RAW_COLUMNS


def from_xlsx(path):
    df = pd.read_excel(path, engine="openpyxl")
    df.to_csv(RAW_FILE, index=False)
    print(f"Saved {len(df):,} rows -> {RAW_FILE}")


def download():
    import requests
    print("Downloading UCI Online Retail dataset ...")
    r = requests.get(UCI_ZIP_URL, timeout=120)
    r.raise_for_status()
    z = zipfile.ZipFile(io.BytesIO(r.content))
    name = next(n for n in z.namelist() if n.lower().endswith((".xlsx", ".xls")))
    with z.open(name) as f:
        df = pd.read_excel(f, engine="openpyxl")
    df.to_csv(RAW_FILE, index=False)
    print(f"Saved {len(df):,} rows -> {RAW_FILE}")


def synthetic(n_invoices=6000, seed=42):
    """Fake data with the SAME schema as the UCI file. Smoke-testing only:
    never report results from this in your paper."""
    rng = np.random.default_rng(seed)
    days = pd.date_range("2010-12-01", "2011-12-09", freq="D")
    # weight later months (Sep-Nov) higher to mimic seasonality
    w = np.where(days.month.isin([9, 10, 11]), 2.0, 1.0); w = w / w.sum()
    products = [(f"P{i:04d}", f"PRODUCT {i}", round(float(rng.uniform(0.5, 25)), 2))
                for i in range(300)]
    countries = ["United Kingdom"] * 12 + ["Germany", "France", "EIRE", "Spain", "Netherlands"]
    rows = []
    for inv in range(n_invoices):
        d = days[rng.choice(len(days), p=w)]
        ts = d + pd.Timedelta(hours=int(rng.integers(8, 19)), minutes=int(rng.integers(0, 60)))
        cust = float(rng.integers(12346, 18287)) if rng.random() > 0.2 else np.nan
        country = countries[int(rng.integers(0, len(countries)))]
        cancelled = rng.random() < 0.02
        for _ in range(int(rng.integers(1, 12))):
            sc, desc, price = products[int(rng.integers(0, len(products)))]
            q = int(rng.integers(1, 24))
            rows.append((("C" if cancelled else "") + str(536000 + inv),
                         sc, desc, -q if cancelled else q, ts, price, cust, country))
    df = pd.DataFrame(rows, columns=RAW_COLUMNS)
    df.to_csv(RAW_FILE, index=False)
    print(f"Saved SYNTHETIC {len(df):,} rows -> {RAW_FILE}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sample", action="store_true")
    ap.add_argument("--xlsx")
    a = ap.parse_args()
    if a.sample: synthetic()
    elif a.xlsx: from_xlsx(a.xlsx)
    else: download()
