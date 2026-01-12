import os
import joblib
from src.io_utils import load_transactions
from src.features import make_behavior_features
from src.model_utils import train_model

os.makedirs("models", exist_ok=True)

df = load_transactions("data/transactions.csv")
features = make_behavior_features(df)

scaler, model = train_model(features.values)

joblib.dump(
    {"scaler": scaler, "model": model},
    "models/model.joblib"
)

print("Model trained and saved.")
