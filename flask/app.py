import os

import pymysql
from flask import Flask

app = Flask(__name__)


def db_connection():
    conn = pymysql.connect(
        host=os.getenv('DB_HOST', 'sql_dcontainer'),
        user=os.getenv('DB_USER', 'root'),
        password=os.getenv('DB_PASSWORD', 'root'),
        database=os.getenv('DB_NAME', 'flask_db'),
        port=int(os.getenv('DB_PORT', '3306')),
        connect_timeout=10,
    )

    return conn

@app.route('/')
def home():
    return "Hello! Welcome to our Flask Application Home Page."

@app.route('/insert_date')
def insert_date():
    conn = None
    try:
        conn = db_connection()
        cursor = conn.cursor()

        query = "INSERT INTO users (name, email) VALUES (%s, %s)"
        values = ('John Doe', 'john.doe@example.com')
        cursor.execute(query, values)
        conn.commit()
        cursor.close()

        return "Date inserted successfully!"
    except Exception as exc:
        return f"Database error: {exc}", 500
    finally:
        if conn is not None:
            conn.close()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)