import pandas as pd

REQUIRED_COLS = {"account_id", "timestamp", "amount"}

def load_transactions(csv_path):
    df = pd.read_csv(csv_path)

    missing = REQUIRED_COLS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df["timestamp"] = pd.to_datetime(df["timestamp"])
    df["amount"] = pd.to_numeric(df["amount"])
    df = df.sort_values(["account_id", "timestamp"]).reset_index(drop=True)

    return df
