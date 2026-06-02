import pandas as pd
import numpy as np
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Generate dataset
np.random.seed(42)

rows = 5000

amount = np.random.randint(100, 100000, rows)
hour = np.random.randint(0, 24, rows)
transactions_per_day = np.random.randint(1, 50, rows)

is_fraud = (
    (amount > 70000)
    & (transactions_per_day > 30)
).astype(int)

df = pd.DataFrame({
    "amount": amount,
    "hour": hour,
    "transactions_per_day": transactions_per_day,
    "is_fraud": is_fraud
})

os.makedirs("data", exist_ok=True)

df.to_csv("data/fraud_data.csv", index=False)

# Training

X = df[[
    "amount",
    "hour",
    "transactions_per_day"
]]

y = df["is_fraud"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    predictions
)

print(f"\nAccuracy: {accuracy:.4f}")

os.makedirs("backend/models", exist_ok=True)

joblib.dump(
    model,
    "backend/models/fraud_model.pkl"
)

print("\nModel Saved Successfully")