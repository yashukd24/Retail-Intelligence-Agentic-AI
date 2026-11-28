"""Step 6 - Streamlit dashboard.  Run:  streamlit run app/dashboard.py
Reads the files produced by run_pipeline.py from /results."""
import json
from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

R = Path(__file__).resolve().parents[1] / "results"
st.set_page_config(page_title="Retail Big Data Analytics", layout="wide")
st.title("Retail Big Data Analytics & Demand Forecasting")

if not (R / "kpis.json").exists():
    st.error("No results found. Run `python run_pipeline.py` first."); st.stop()

kpi = json.load(open(R / "kpis.json"))
if kpi.get("synthetic"):
    st.warning("Showing SYNTHETIC test data. Re-run the pipeline on the real UCI dataset for paper results.")

c = st.columns(4)
c[0].metric("Total revenue", f"£{kpi['total_revenue']:,.0f}")
c[1].metric("Invoices", f"{kpi['transactions']:,}")
c[2].metric("Customers", f"{kpi['customers']:,}")
c[3].metric("Line items", f"{kpi['line_items']:,}")

prod = pd.read_csv(R / "agg_product.csv", index_col=0)
month = pd.read_csv(R / "agg_month.csv", index_col=0).sort_index()
country = pd.read_csv(R / "agg_country.csv", index_col=0)

t1, t2, t3, t4, t5 = st.tabs(["Products", "Monthly trend", "Countries", "Forecast", "Benchmark"])

with t1:
    metric = st.radio("Rank by", ["Revenue", "Quantity"], horizontal=True)
    top = prod.sort_values(metric, ascending=False).head(10).reset_index()
    top.columns = ["StockCode"] + list(top.columns[1:])
    st.plotly_chart(px.bar(top, x=metric, y="StockCode", orientation="h",
                           title=f"Top 10 products by {metric.lower()}").update_yaxes(autorange="reversed"),
                    use_container_width=True)
    st.dataframe(top, use_container_width=True)

with t2:
    st.plotly_chart(px.line(month.reset_index(), x="Month", y="Revenue", markers=True,
                            title="Monthly revenue"), use_container_width=True)
    st.caption("The first and last months may be partial (data runs 1 Dec 2010 - 9 Dec 2011).")

with t3:
    top_c = country.sort_values("Revenue", ascending=False)
    excl = st.checkbox("Exclude United Kingdom (to see the other markets)", value=True)
    if excl: top_c = top_c.drop(index="United Kingdom", errors="ignore")
    st.plotly_chart(px.bar(top_c.head(15).reset_index(), x="Country", y="Revenue",
                           title="Revenue by country"), use_container_width=True)

with t4:
    week = pd.read_csv(R / "weekly_revenue.csv", index_col=0, parse_dates=True)["Revenue"]
    fc = pd.read_csv(R / "forecast_next_weeks.csv", index_col=0, parse_dates=True).iloc[:, 0]
    pred = pd.read_csv(R / "forecast_test_predictions.csv", index_col=0, parse_dates=True)
    fig = go.Figure()
    fig.add_scatter(x=week.index, y=week.values, name="Historical weekly revenue")
    for col in pred.columns[1:]:
        fig.add_scatter(x=pred.index, y=pred[col], name=f"{col} (test)", line=dict(dash="dot"))
    fig.add_scatter(x=fc.index, y=fc.values, name="Next-weeks forecast (RF)", line=dict(dash="dash", width=3))
    fig.update_layout(title="Historical vs forecast weekly revenue")
    st.plotly_chart(fig, use_container_width=True)
    st.subheader("Model comparison (time-based split)")
    st.dataframe(pd.read_csv(R / "forecast_metrics.csv"), use_container_width=True)
    st.caption("Lower is better. Next-month demand = sum of the next 4 forecast weeks: "
               f"**£{fc.sum():,.0f}**")

with t5:
    b = pd.read_csv(R / "benchmark.csv")
    st.plotly_chart(px.bar(b, x="Scale", y="Seconds", color="Engine", barmode="group",
                           title="Processing time (lower is better)"), use_container_width=True)
    st.plotly_chart(px.line(b, x="Rows", y="Seconds", color="Engine", markers=True,
                            title="Scalability: time vs number of rows"), use_container_width=True)
    st.dataframe(b, use_container_width=True)
    st.caption("All engines are verified to match the pandas baseline (Matches_baseline = True). "
               "Single-machine results: Spark/Hadoop overheads dominate on small data; "
               "their advantage appears on multi-node clusters or much larger data.")
