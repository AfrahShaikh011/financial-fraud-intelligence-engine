import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="fraud_engine"
)

cursor = db.cursor()