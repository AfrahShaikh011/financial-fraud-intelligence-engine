from flask import request, jsonify
from app import app
from database import db, cursor
from ml.predict import predict_fraud
from graph.graph_builder import add_transaction
from graph.fraud_detector import detect_cycles


@app.route("/")
def home():
    return {
        "project": "Financial Fraud Intelligence Engine",
        "status": "running"
    }


@app.route("/transaction", methods=["POST"])
def create_transaction():

    data = request.json

    sender = data["sender"]
    receiver = data["receiver"]
    amount = data["amount"]

    hour = data["hour"]
    transactions_per_day = data["transactions_per_day"]

    # ML Prediction
    result = predict_fraud(
        amount=amount,
        hour=hour,
        transactions_per_day=transactions_per_day
    )

    fraud_score = result["fraud_probability"]
    is_fraud = result["is_fraud"]

    query = """
    INSERT INTO transactions
    (
        sender,
        receiver,
        amount,
        fraud_score,
        is_fraud
    )
    VALUES (%s, %s, %s, %s, %s)
    """

    cursor.execute(
        query,
        (
            sender,
            receiver,
            amount,
            fraud_score,
            is_fraud
        )
    )

    db.commit()

    add_transaction(
    sender,
    receiver,
    amount
    )

    graph_result = detect_cycles()

    return jsonify({
    "message": "Transaction processed successfully",
    "sender": sender,
    "receiver": receiver,
    "amount": amount,
    "fraud_score": fraud_score,
    "is_fraud": is_fraud,
    "cycle_found": graph_result["cycle_found"],
    "cycles": graph_result["cycles"]
})