"""Run the MapReduce job.

Mode 'local'  : simulates Hadoop Streaming exactly:  cat file | mapper | sort | reducer
Mode 'hadoop' : submits the same mapper/reducer to a real Hadoop cluster via hadoop-streaming.jar
                (requires HADOOP_HOME; see README).
"""
import os, subprocess, sys, glob
import pandas as pd
from config import CLEAN_FILE, RESULTS, ROOT

MAPPER = ROOT / "src" / "mapreduce" / "mapper.py"
REDUCER = ROOT / "src" / "mapreduce" / "reducer.py"
NAMES = {"P": "product", "M": "month", "C": "country", "D": "day"}


def _parse(text):
    out = {v: {} for v in NAMES.values()}
    for line in text.splitlines():
        key, val = line.split("\t")
        dim, k = key.split("|", 1)
        q, r = val.split(",")
        out[NAMES[dim]][k] = (float(q), float(r))
    return {d: pd.DataFrame.from_dict(v, orient="index", columns=["Quantity", "Revenue"]) for d, v in out.items()}


def run_local(path=CLEAN_FILE):
    with open(path, "rb") as f:
        m = subprocess.run([sys.executable, str(MAPPER)], stdin=f, capture_output=True, check=True)
    s = subprocess.run(["sort", "-t", "\t", "-k1,1"], input=m.stdout, capture_output=True, check=True,
                       env={**os.environ, "LC_ALL": "C"})
    r = subprocess.run([sys.executable, str(REDUCER)], input=s.stdout, capture_output=True, check=True)
    return _parse(r.stdout.decode())


def run_hadoop(path=CLEAN_FILE, hdfs_dir="/retail"):
    home = os.environ["HADOOP_HOME"]
    jar = glob.glob(f"{home}/share/hadoop/tools/lib/hadoop-streaming-*.jar")[0]
    sh = lambda *a: subprocess.run(a, check=True)
    sh(f"{home}/bin/hdfs", "dfs", "-mkdir", "-p", hdfs_dir)
    sh(f"{home}/bin/hdfs", "dfs", "-put", "-f", str(path), f"{hdfs_dir}/input.csv")
    sh(f"{home}/bin/hdfs", "dfs", "-rm", "-r", "-f", f"{hdfs_dir}/out")
    sh(f"{home}/bin/hadoop", "jar", jar, "-files", f"{MAPPER},{REDUCER}",
       "-mapper", "mapper.py", "-reducer", "reducer.py",
       "-input", f"{hdfs_dir}/input.csv", "-output", f"{hdfs_dir}/out")
    out = subprocess.run([f"{home}/bin/hdfs", "dfs", "-cat", f"{hdfs_dir}/out/part-*"],
                         capture_output=True, check=True).stdout.decode()
    return _parse(out)


def run(mode="local", path=CLEAN_FILE):
    return run_hadoop(path) if mode == "hadoop" else run_local(path)


if __name__ == "__main__":
    res = run(sys.argv[1] if len(sys.argv) > 1 else "local")
    print(res["month"])
