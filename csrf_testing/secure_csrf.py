from flask import Flask, request, render_template_string
from flask_wtf.csrf import CSRFProtect

app = Flask(__name__)
app.config["SECRET_KEY"] = "local-demo-secret-key"
csrf = CSRFProtect(app)

user_email = "user@example.com"

@app.route("/")
def home():
    return render_template_string("""
        <h2>Secure CSRF Application</h2>
        <p>Current email: {{ email }}</p>

        <form action="/change-email" method="POST">
            <input type="email" name="email" placeholder="New email" required>
            <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
            <button type="submit">Change Email</button>
        </form>
    """, email=user_email)

@app.route("/change-email", methods=["POST"])
def change_email():
    global user_email
    user_email = request.form.get("email", user_email)
    return f"<h2>Email changed successfully to: {user_email}</h2><a href='/'>Go Back</a>"

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5006, debug=False)
