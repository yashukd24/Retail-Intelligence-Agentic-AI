"""Step 5 - Demand forecasting on weekly revenue.

Models compared with a TIME-BASED train/test split (no shuffling, no future leakage):
  1. Naive            - next week = last week
  2. Moving average   - mean of last 4 weeks
  3. Random Forest    - lag features + week-of-year (recursive for multi-step forecasts)
Metrics: MAE, RMSE, MAPE.
"""
import numpy as np, pandas as pd
from sklearn.ensemble import RandomForestRegressor
from config import RESULTS

LAGS = [1, 2, 3, 4, 8]


def weekly_series(day_df):
    s = day_df["Revenue"].copy()
    s.index = pd.to_datetime(s.index)
    w = s.resample("W").sum()
    return w.iloc[1:-1] if len(w) > 4 else w      # drop first/last partial weeks


def _features(series):
    df = pd.DataFrame({"y": series})
    for l in LAGS:
        df[f"lag{l}"] = df["y"].shift(l)
    df["roll4"] = df["y"].shift(1).rolling(4).mean()
    df["woy"] = df.index.isocalendar().week.astype(int).values
    return df


def _metrics(y, p):
    y, p = np.asarray(y, float), np.asarray(p, float)
    return {"MAE": np.mean(np.abs(y - p)), "RMSE": np.sqrt(np.mean((y - p) ** 2)),
            "MAPE_%": np.mean(np.abs((y - p) / y)) * 100}


def evaluate(week, test_weeks=12):
    test_weeks = min(test_weeks, max(4, len(week) // 4))
    train, test = week.iloc[:-test_weeks], week.iloc[-test_weeks:]
    preds = {}
    preds["Naive (last week)"] = week.shift(1).loc[test.index]
    preds["Moving average (4w)"] = week.shift(1).rolling(4).mean().loc[test.index]

    feats = _features(week).dropna()
    X, y = feats.drop(columns="y"), feats["y"]
    tr_idx = X.index.intersection(train.index)
    rf = RandomForestRegressor(n_estimators=300, random_state=42, min_samples_leaf=2)
    rf.fit(X.loc[tr_idx], y.loc[tr_idx])
    te_idx = X.index.intersection(test.index)
    preds["Random Forest"] = pd.Series(rf.predict(X.loc[te_idx]), index=te_idx)

    common = test.index
    for k in preds:
        common = common.intersection(preds[k].dropna().index)
    rows = [{"Model": k, **_metrics(test.loc[common], v.loc[common])} for k, v in preds.items()]
    table = pd.DataFrame(rows).set_index("Model").round(2)
    pred_df = pd.DataFrame({k: v.loc[common] for k, v in preds.items()})
    pred_df.insert(0, "Actual", test.loc[common])
    return table, pred_df, (train, test)


def forecast_next(week, horizon=4):
    """Fit RF on all history, then forecast `horizon` weeks recursively."""
    feats = _features(week).dropna()
    rf = RandomForestRegressor(n_estimators=300, random_state=42, min_samples_leaf=2)
    rf.fit(feats.drop(columns="y"), feats["y"])
    hist, out = week.copy(), []
    for _ in range(horizon):
        nxt = hist.index[-1] + pd.Timedelta(weeks=1)
        tmp = pd.concat([hist, pd.Series([np.nan], index=[nxt])])
        row = _features(tmp).drop(columns="y").iloc[[-1]]
        val = float(rf.predict(row)[0])
        hist.loc[nxt] = val; out.append((nxt, val))
    return pd.Series(dict(out), name="Forecast")


def run(day_df, horizon=4):
    week = weekly_series(day_df)
    table, pred_df, _ = evaluate(week)
    fc = forecast_next(week, horizon)
    table.to_csv(RESULTS / "forecast_metrics.csv")
    pred_df.to_csv(RESULTS / "forecast_test_predictions.csv")
    fc.to_csv(RESULTS / "forecast_next_weeks.csv", header=True)
    week.to_csv(RESULTS / "weekly_revenue.csv", header=["Revenue"])
    return week, table, pred_df, fc


if __name__ == "__main__":
    import python_baseline as pb
    _, t, _, f = run(pb.run()["day"])
    print(t); print(f)
