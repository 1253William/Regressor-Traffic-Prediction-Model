import joblib, json, pandas as pd, numpy as np

class TrafficModel:
    def __init__(self, model_path="models/traffic_congestion_model.joblib", feature_path="models/traffic_features.json"):
        self.model = joblib.load(model_path)
        self.features = list(json.load(open(feature_path)))
    def predict(self, data: dict):
        df = pd.DataFrame([data])[self.features]
        yhat = np.clip(self.model.predict(df)[0], 0, 1)
        return yhat
