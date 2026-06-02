import joblib
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "fraud_model.pkl"
)

model = joblib.load(MODEL_PATH)


def predict_fraud(
    amount,
    hour,
    transactions_per_day
):

    data = pd.DataFrame([{
        "amount": amount,
        "hour": hour,
        "transactions_per_day": transactions_per_day
    }])

    prediction = model.predict(data)[0]

    probability = model.predict_proba(data)[0][1]

    return {
        "is_fraud": bool(prediction),
        "fraud_probability": round(
            float(probability),
            4
        )
    }
