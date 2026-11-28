# Retail Big Data Analytics and Demand Forecasting (Hadoop + Spark)

End-to-end project on the UCI **Online Retail** dataset (541,909 rows, Dec 2010 - Dec 2011).

```
get_data -> clean -> aggregate (pandas | Spark | MapReduce) -> forecast -> benchmark -> Streamlit dashboard
```

## Quick start
```bash
python -m venv venv && source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt                      # PySpark needs Java 8/11/17 installed
python run_pipeline.py                               # downloads real data, runs everything
streamlit run app/dashboard.py
```
Useful flags: `--no-spark` (skip Spark), `--scales 1 5 10 20`, `--repeats 3`, `--sample` (SYNTHETIC data, testing only).
If the download fails, get "Online Retail.xlsx" from the UCI repository manually and run
`python src/get_data.py --xlsx "Online Retail.xlsx"`, then `python run_pipeline.py`.

## Project layout
| File | Purpose |
|---|---|
| `src/get_data.py` | Download / convert the dataset |
| `src/clean.py` | Cleaning rules; writes `results/cleaning_log.csv` |
| `src/python_baseline.py` | Single-machine pandas aggregation (correctness reference) |
| `src/spark_analysis.py` | PySpark DataFrame aggregation |
| `src/mapreduce/mapper.py`, `reducer.py` | Hadoop Streaming MapReduce job |
| `src/mapreduce_runner.py` | Runs the job locally (simulated streaming) or on real Hadoop |
| `src/forecast.py` | Naive, moving average, Random Forest; time-based split; MAE/RMSE/MAPE |
| `src/benchmark.py` | Times the 3 engines at 1x/5x/10x data and checks results match |
| `app/dashboard.py` | Streamlit dashboard |

## Cleaning rules (document these in the paper)
1. Exact duplicate rows removed. 2. Invoices starting with `C` (cancellations) removed.
3. Quantity <= 0 or UnitPrice <= 0 removed. 4. Non-product stock codes (POST, M, DOT, BANK CHARGES, ...) removed.
5. Missing CustomerID kept (guest purchases) because it does not affect product/country/time revenue.
6. `Revenue = Quantity x UnitPrice` (gross line-item sales).

## Running on real Hadoop (HDFS + MapReduce)
Use this for the "Hadoop" part of the paper. Install Hadoop 3.x (single-node pseudo-distributed is fine), then:
```bash
export HADOOP_HOME=/path/to/hadoop && start-dfs.sh && start-yarn.sh
python src/benchmark.py --mr-mode hadoop
# or manually:
hdfs dfs -mkdir -p /retail && hdfs dfs -put data/online_retail_clean.csv /retail/input.csv
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
  -files src/mapreduce/mapper.py,src/mapreduce/reducer.py \
  -mapper mapper.py -reducer reducer.py -input /retail/input.csv -output /retail/out
hdfs dfs -cat /retail/out/part-*
```
Spark on the cluster/HDFS: change the path to `hdfs://localhost:9000/retail/input.csv` and master to `yarn`.

## Honest-reporting notes for your paper
- Report benchmark numbers from YOUR machine: state CPU, RAM, cores, Java/Spark/Hadoop versions.
- `Hadoop MapReduce (local)` simulates streaming on one machine; label it that way unless you ran `--mr-mode hadoop`.
- Scaled datasets (5x, 10x) are replicated copies, so they test processing time only, not new information.
- The dataset covers ~1 year (~53 weeks), so the forecasting models are trained on very little data.
  Random Forest may not beat the naive baselines; report whatever you get.
- Never report numbers produced with `--sample`.
