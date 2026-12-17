

import sqlite3
from flask import Flask, request, render_template_string

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("comments.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            comment TEXT
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def home():
    return render_template_string("""
        <h2>Vulnerable XSS Testing Application</h2>

        <h3>Reflected XSS</h3>
        <form action="/search">
            <input name="q" placeholder="Enter search text">
            <button type="submit">Search</button>
        </form>

        <h3>Stored XSS</h3>
        <form action="/comment" method="POST">
            <input name="comment" placeholder="Enter comment">
            <button type="submit">Submit Comment</button>
        </form>

        <a href="/comments">View Comments</a>
    """)

@app.route("/search")
def search():
    query = request.args.get("q", "")

    return render_template_string("""
        <h2>Search Results</h2>
        <p>You searched for: {{ query|safe }}</p>
        <a href="/">Go Back</a>
    """, query=query)

@app.route("/comment", methods=["POST"])
def comment():
    user_comment = request.form.get("comment", "")

    conn = sqlite3.connect("comments.db")
    conn.execute(
        "INSERT INTO comments (comment) VALUES (?)",
        (user_comment,)
    )
    conn.commit()
    conn.close()

    return "Comment saved! <a href='/comments'>View Comments</a>"

@app.route("/comments")
def comments():
    conn = sqlite3.connect("comments.db")
    rows = conn.execute(
        "SELECT comment FROM comments"
    ).fetchall()
    conn.close()

    # INTENTIONALLY VULNERABLE: Unsafe HTML rendering
    return render_template_string("""
        <h2>Stored Comments</h2>
        {% for row in rows %}
            <p>{{ row[0]|safe }}</p>
        {% endfor %}
        <a href="/">Go Back</a>
    """, rows=rows)

if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5003, debug=False)
