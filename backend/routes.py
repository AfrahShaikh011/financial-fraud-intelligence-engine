from flask import request, jsonify
from app import app

from database import get_db_connection

from ml.predict import predict_fraud

from graph.graph_builder import (
    add_transaction,
    get_graph_data
)

from graph.fraud_detector import (
    detect_cycles
)


@app.route("/")
def home():
    return {
        "project": "Financial Fraud Intelligence Engine",
        "status": "running"
    }


@app.route("/dashboard", methods=["GET"])
def dashboard():

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM transactions"
    )

    total_transactions = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM transactions WHERE is_fraud = 1"
    )

    fraud_alerts = cursor.fetchone()[0]

    cursor.execute(
        """
        SELECT AVG(fraud_score)
        FROM transactions
        """
    )

    avg_score = cursor.fetchone()[0]

    conn.close()

    if avg_score is None:
        avg_score = 0

    return jsonify({
        "total_transactions": total_transactions,
        "fraud_alerts": fraud_alerts,
        "average_risk_score": round(
            avg_score * 100,
            2
        )
    })


@app.route("/transactions", methods=["GET"])
def get_transactions():

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            sender,
            receiver,
            amount,
            fraud_score,
            is_fraud
        FROM transactions
        ORDER BY id DESC
        LIMIT 20
    """)

    rows = cursor.fetchall()

    conn.close()

    transactions = []

    for row in rows:

        transactions.append({
            "id": row[0],
            "sender": row[1],
            "receiver": row[2],
            "amount": float(row[3]),
            "fraud_score": float(row[4]),
            "is_fraud": bool(row[5])
        })

    return jsonify(transactions)


@app.route("/graph", methods=["GET"])
def graph_data():

    return jsonify(
        get_graph_data()
    )


@app.route("/transaction", methods=["POST"])
def create_transaction():

    data = request.json

    sender = data["sender"]
    receiver = data["receiver"]

    amount = data["amount"]

    hour = data["hour"]

    transactions_per_day = data[
        "transactions_per_day"
    ]

    result = predict_fraud(
        amount=amount,
        hour=hour,
        transactions_per_day=transactions_per_day
    )

    fraud_score = result[
        "fraud_probability"
    ]

    is_fraud = result[
        "is_fraud"
    ]

    conn = get_db_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO transactions
    (
        sender,
        receiver,
        amount,
        fraud_score,
        is_fraud
    )
    VALUES (%s,%s,%s,%s,%s)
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

    conn.commit()
    conn.close()

    add_transaction(
        sender,
        receiver,
        amount
    )

    graph_result = detect_cycles()

    return jsonify({
        "message":
        "Transaction processed successfully",

        "sender": sender,
        "receiver": receiver,

        "amount": amount,

        "fraud_score": fraud_score,

        "is_fraud": is_fraud,

        "cycle_found":
        graph_result["cycle_found"],

        "cycles":
        graph_result["cycles"]
    })