from flask import request, jsonify
from app import app
from database import db, cursor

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

    query = """
    INSERT INTO transactions
    (sender, receiver, amount)
    VALUES (%s, %s, %s)
    """

    cursor.execute(
        query,
        (sender, receiver, amount)
    )

    db.commit()

    return jsonify({
        "message": "Transaction stored successfully"
    })