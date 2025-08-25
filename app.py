from flask import Flask, render_template, redirect, url_for, session
import mysql.connector
from api.auth_api import auth_bp
from api.transaction_api import transaction_bp

app = Flask(__name__)
app.secret_key = "your_secret_key"

# Database connection
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="rahul7379",
        database="bank_db"
    )

# Register Blueprints
app.register_blueprint(auth_bp, url_prefix="/auth")
app.register_blueprint(transaction_bp, url_prefix="/transaction")


@app.route("/")
def home():
    balance = None
    if session.get("user_id"):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT balance FROM users WHERE id = %s", (session["user_id"],))
        user = cursor.fetchone()
        balance = user["balance"] if user else 0
        cursor.close()
        conn.close()
    return render_template("home.html", balance=balance)


if __name__ == "__main__":
    app.run(debug=True)