import pandas as pd

def make_behavior_features(df):
    out = df.copy()

    out["prev_time"] = out.groupby("account_id")["timestamp"].shift(1)
    out["time_since_prev"] = (
        out["timestamp"] - out["prev_time"]
    ).dt.total_seconds()
    out["time_since_prev"] = out["time_since_prev"].fillna(
        out["time_since_prev"].median()
    )

    prev_amt = out.groupby("account_id")["amount"].shift(1)
    out["mean_10"] = prev_amt.groupby(out["account_id"]).rolling(
        10, min_periods=3
    ).mean().reset_index(level=0, drop=True)

    out["std_10"] = prev_amt.groupby(out["account_id"]).rolling(
        10, min_periods=3
    ).std().reset_index(level=0, drop=True)

    out["mean_10"] = out["mean_10"].fillna(out["amount"].mean())
    out["std_10"] = out["std_10"].fillna(out["amount"].std())

    out["z_score"] = (
        out["amount"] - out["mean_10"]
    ) / (out["std_10"] + 1e-9)

    return out[
        ["amount", "time_since_prev", "mean_10", "std_10", "z_score"]
    ]
