import os
import joblib

from src.io_utils import load_transactions
from src.features import make_behavior_features
from src.model_utils import score_model, to_risk

os.makedirs("outputs", exist_ok=True)


df = load_transactions("data/transactions.csv")


features = make_behavior_features(df)


bundle = joblib.load("models/model.joblib")


scores = score_model(bundle["scaler"], bundle["model"], features.values)
risk = to_risk(scores)

df["amount_z_score"] = features["z_score"].values

df["risk_score"] = risk

df = df.sort_values("risk_score", ascending=False)

df.to_csv("outputs/scored_transactions.csv", index=False)

print("Scored transactions saved succesfully.")
