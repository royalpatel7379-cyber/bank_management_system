import mysql.connector

def get_db_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",            # change if you use a different MySQL username
        password="rahul7379",            # try empty first; if not, put your MySQL password here
        database="bank_db"      # make sure bank_db is created in MySQL
    )
    return conn