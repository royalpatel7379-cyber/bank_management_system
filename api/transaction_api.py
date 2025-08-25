from flask import Blueprint, render_template, request, redirect, url_for, session
from db import get_db_connection   # ✅ FIXED: Import from db.py

transaction_bp = Blueprint("transaction", __name__)

@transaction_bp.route("/deposit", methods=["POST"])
def deposit():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    amount = int(request.form["amount"])
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("UPDATE users SET balance = balance + %s WHERE id = %s", (amount, session["user_id"]))
    cursor.execute("INSERT INTO transactions (user_id, type, amount) VALUES (%s, %s, %s)",
                   (session["user_id"], "deposit", amount))

    conn.commit()
    cursor.close()
    conn.close()
    return redirect(url_for("transaction.history"))


@transaction_bp.route("/withdraw", methods=["POST"])
def withdraw():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    amount = int(request.form["amount"])
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT balance FROM users WHERE id = %s", (session["user_id"],))
    user = cursor.fetchone()

    if user and user["balance"] >= amount:
        cursor.execute("UPDATE users SET balance = balance - %s WHERE id = %s", (amount, session["user_id"]))
        cursor.execute("INSERT INTO transactions (user_id, type, amount) VALUES (%s, %s, %s)",
                       (session["user_id"], "withdraw", amount))
        conn.commit()

    cursor.close()
    conn.close()
    return redirect(url_for("transaction.history"))


@transaction_bp.route("/history")
def history():
    if "user_id" not in session:
        return redirect(url_for("auth.login"))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM transactions WHERE user_id = %s ORDER BY created_at DESC", (session["user_id"],))
    history = cursor.fetchall()

    cursor.close()
    conn.close()
    return render_template("history.html", history=history)