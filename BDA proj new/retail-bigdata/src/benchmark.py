"""Step 4b - Benchmark Python(pandas) vs Spark vs Hadoop MapReduce at several data scales.

Scale k = the cleaned dataset replicated k times (used ONLY to study how processing time grows;
analytical results are validated for equality against the pandas baseline).
Reports mean wall-clock seconds over `repeats` runs (Spark session start-up excluded via warm-up).
"""
import time, argparse
import pandas as pd
from config import CLEAN_FILE, DATA, RESULTS
import python_baseline, mapreduce_runner


def make_scaled(k):
    if k == 1:
        return CLEAN_FILE
    p = DATA / f"clean_x{k}.csv"
    if not p.exists():
        df = pd.read_csv(CLEAN_FILE)
        pd.concat([df] * k, ignore_index=True).to_csv(p, index=False)
    return p


def timeit(fn, repeats):
    ts = []
    for _ in range(repeats):
        t = time.perf_counter(); res = fn(); ts.append(time.perf_counter() - t)
    return sum(ts) / len(ts), res


def run(scales=(1, 5, 10), repeats=3, use_spark=True, mr_mode="local"):
    spark = None
    if use_spark:
        import spark_analysis
        spark = spark_analysis.get_spark()
        spark_analysis.run(CLEAN_FILE, spark)          # warm-up (JVM + code gen)
    rows = []
    for k in scales:
        path = make_scaled(k)
        n = sum(1 for _ in open(path)) - 1
        engines = {"Python (pandas)": lambda: python_baseline.run(path),
                   f"Hadoop MapReduce ({mr_mode})": lambda: mapreduce_runner.run(mr_mode, path)}
        if use_spark:
            engines["Apache Spark"] = lambda: spark_analysis.run(path, spark)
        ref = None
        for name, fn in engines.items():
            secs, res = timeit(fn, repeats)
            if ref is None:
                ref = res["month"]["Revenue"].sort_index()
            ok = bool(((res["month"]["Revenue"].sort_index() - ref).abs() < 1.0).all())
            rows.append({"Scale": f"{k}x", "Rows": n, "Engine": name,
                         "Seconds": round(secs, 3), "Rows_per_sec": int(n / secs), "Matches_baseline": ok})
            print(rows[-1])
    out = pd.DataFrame(rows)
    out.to_csv(RESULTS / "benchmark.csv", index=False)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--scales", type=int, nargs="+", default=[1, 5, 10])
    ap.add_argument("--repeats", type=int, default=3)
    ap.add_argument("--no-spark", action="store_true")
    ap.add_argument("--mr-mode", default="local", choices=["local", "hadoop"])
    a = ap.parse_args()
    run(tuple(a.scales), a.repeats, not a.no_spark, a.mr_mode)
