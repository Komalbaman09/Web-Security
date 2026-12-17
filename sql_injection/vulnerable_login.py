
import sqlite3
from flask import Flask, request, render_template_string

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT,
            password TEXT
        )
    """)

    cursor.execute("DELETE FROM users")
    cursor.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        ("admin", "admin123")
    )

    conn.commit()
    conn.close()

@app.route("/", methods=["GET", "POST"])
def login():
    message = ""

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()

        # INTENTIONALLY VULNERABLE: SQL string concatenation
        query = (
            "SELECT * FROM users WHERE username = '"
            + username
            + "' AND password = '"
            + password
            + "'"
        )

        cursor.execute(query)
        result = cursor.fetchone()
        conn.close()

        if result:
            message = "Login successful! Welcome " + result[1]
        else:
            message = "Invalid username or password."

    return render_template_string("""
        <h2>Vulnerable Login System</h2>
        <form method="POST">
            Username: <input name="username"><br><br>
            Password: <input name="password" type="password"><br><br>
            <button type="submit">Login</button>
        </form>
        <p>{{ message }}</p>
    """, message=message)

if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5001, debug=False)
