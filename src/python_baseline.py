"""Single-machine pandas baseline (the reference for correctness and speed)."""
import pandas as pd
from config import CLEAN_FILE


def run(path=CLEAN_FILE):
    df = pd.read_csv(path, usecols=["StockCode", "Quantity", "Country", "Revenue", "Date", "Month"])
    return {
        "product": df.groupby("StockCode")[["Quantity", "Revenue"]].sum().round(2),
        "month":   df.groupby("Month")[["Quantity", "Revenue"]].sum().round(2),
        "country": df.groupby("Country")[["Quantity", "Revenue"]].sum().round(2),
        "day":     df.groupby("Date")[["Quantity", "Revenue"]].sum().round(2),
    }


if __name__ == "__main__":
    r = run()
    print(r["month"])
