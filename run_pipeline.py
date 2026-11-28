"""End-to-end pipeline:  python run_pipeline.py [--sample] [--no-spark] [--scales 1 5 10]"""
import sys, argparse, json
sys.path.insert(0, "src")
import pandas as pd
from config import RAW_FILE, CLEAN_FILE, RESULTS

ap = argparse.ArgumentParser()
ap.add_argument("--sample", action="store_true", help="use synthetic data (testing only)")
ap.add_argument("--no-spark", action="store_true")
ap.add_argument("--scales", type=int, nargs="+", default=[1, 5, 10])
ap.add_argument("--repeats", type=int, default=3)
ap.add_argument("--mr-mode", default="local", choices=["local", "hadoop"])
a = ap.parse_args()

import get_data, clean, python_baseline, forecast, benchmark

print("\n[1/5] Collect data")
if not RAW_FILE.exists() or a.sample:
    get_data.synthetic() if a.sample else get_data.download()
print("\n[2/5] Clean data");        clean.clean()
print("\n[3/5] Analytics (pandas, used for dashboard)")
res = python_baseline.run()
for name, df in res.items():
    df.to_csv(RESULTS / f"agg_{name}.csv")
raw_clean = pd.read_csv(CLEAN_FILE, usecols=["InvoiceNo", "CustomerID", "Revenue"])
kpi = {"total_revenue": round(float(raw_clean["Revenue"].sum()), 2),
       "transactions": int(raw_clean["InvoiceNo"].nunique()),
       "customers": int(raw_clean["CustomerID"].nunique()),
       "line_items": int(len(raw_clean)), "synthetic": bool(a.sample)}
json.dump(kpi, open(RESULTS / "kpis.json", "w"), indent=2); print(kpi)
print("\n[4/5] Forecasting")
_, table, _, fc = forecast.run(res["day"]); print(table); print(fc)
print("\n[5/5] Benchmark")
benchmark.run(tuple(a.scales), a.repeats, not a.no_spark, a.mr_mode)
print("\nDone. Launch dashboard:  streamlit run app/dashboard.py")
