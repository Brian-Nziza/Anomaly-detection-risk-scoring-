from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
import numpy as np

def train_model(X):
    scaler = StandardScaler()
    Xs = scaler.fit_transform(X)

    model = IsolationForest(
        n_estimators=200,
        contamination="auto",
        random_state=42
    )
    model.fit(Xs)

    return scaler, model

def score_model(scaler, model, X):
    Xs = scaler.transform(X)
    return -model.decision_function(Xs)

def to_risk(scores):
    ranks = scores.argsort().argsort()
    return ranks / max(len(scores) - 1, 1) * 100
