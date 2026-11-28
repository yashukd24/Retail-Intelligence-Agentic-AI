"""Central paths and settings."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RESULTS = ROOT / "results"
RAW_FILE = DATA / "online_retail_raw.csv"          # raw UCI data (as CSV)
CLEAN_FILE = DATA / "online_retail_clean.csv"      # cleaned transactions
RESULTS.mkdir(exist_ok=True)
DATA.mkdir(exist_ok=True)

UCI_ZIP_URL = "https://archive.ics.uci.edu/static/public/352/online+retail.zip"
RAW_COLUMNS = ["InvoiceNo", "StockCode", "Description", "Quantity",
               "InvoiceDate", "UnitPrice", "CustomerID", "Country"]
