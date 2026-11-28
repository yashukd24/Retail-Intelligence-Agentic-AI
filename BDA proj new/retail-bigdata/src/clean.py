"""Step 2 - Clean the data and document every rule (copy cleaning_log.csv into your paper)."""
import pandas as pd
from config import RAW_FILE, CLEAN_FILE, RESULTS


def clean():
    df = pd.read_csv(RAW_FILE, parse_dates=["InvoiceDate"])
    log = {"raw_rows": len(df)}

    df["InvoiceNo"] = df["InvoiceNo"].astype(str)
    df = df.drop_duplicates();                                     log["after_duplicates_removed"] = len(df)

    is_cancel = df["InvoiceNo"].str.startswith("C")
    log["cancellation_rows_removed"] = int(is_cancel.sum())
    df = df[~is_cancel]                                            # cancellations are not sales

    df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)];         log["after_invalid_qty_price_removed"] = len(df)

    # non-product codes: postage, manual adjustments, bank charges, fees ...
    non_product = df["StockCode"].astype(str).str.match(
        r"^(POST|DOT|M|BANK CHARGES|PADS|C2|CRUK|D|S|B|AMAZONFEE)$", case=False)
    log["non_product_rows_removed"] = int(non_product.sum())
    df = df[~non_product]

    df["Description"] = df["Description"].fillna("UNKNOWN").astype(str).str.strip().str.upper()
    df["CustomerID"] = df["CustomerID"].astype("Int64")            # missing IDs kept (guest checkout)
    df["Revenue"] = (df["Quantity"] * df["UnitPrice"]).round(2)    # Revenue = Quantity x Unit Price
    df["Date"] = df["InvoiceDate"].dt.strftime("%Y-%m-%d")
    df["Month"] = df["InvoiceDate"].dt.strftime("%Y-%m")
    log["clean_rows"] = len(df)

    df.to_csv(CLEAN_FILE, index=False)
    pd.Series(log).to_csv(RESULTS / "cleaning_log.csv", header=["value"])
    print(pd.Series(log).to_string())
    return df


if __name__ == "__main__":
    clean()
