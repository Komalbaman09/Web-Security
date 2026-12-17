from flask import Flask, request

app = Flask(__name__)

user_email = "user@example.com"

@app.route("/")
def home():
    return f"""
    <h2>Vulnerable CSRF Application</h2>
    <p>Current email: {user_email}</p>
    <form action="/change-email" method="POST">
        <input type="email" name="email" placeholder="New email" required>
        <button type="submit">Change Email</button>
    </form>
    """

@app.route("/change-email", methods=["POST"])
def change_email():
    global user_email
    user_email = request.form.get("email", user_email)
    return f"<h2>Email changed successfully to: {user_email}</h2><a href='/'>Go Back</a>"

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5005, debug=False)
