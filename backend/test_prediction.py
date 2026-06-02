from ml.predict import predict_fraud

result = predict_fraud(
    amount=90000,
    hour=2,
    transactions_per_day=45
)

print(result)