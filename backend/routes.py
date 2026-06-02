from app import app

@app.route("/")
def home():
    return {
        "project": "Financial Fraud Intelligence Engine",
        "status": "running"
    }