"""
Vulnerable Flask Application - For Autopentest Testing Only
============================================================
This app is intentionally insecure to demonstrate the autopentest pipeline.
DO NOT deploy this in production.
"""

from flask import Flask, request, make_response, redirect, url_for

app = Flask(__name__)
app.secret_key = "super_secret_key_123"  # Intentionally weak


# ─── Home ───────────────────────────────────────────────────────────
@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head><title>Vulnerable App</title></head>
    <body>
        <h1>Welcome to the Vulnerable App</h1>
        <nav>
            <ul>
                <li><a href="/login">Login</a></li>
                <li><a href="/register">Register</a></li>
                <li><a href="/dashboard">Dashboard</a></li>
                <li><a href="/search">Search</a></li>
                <li><a href="/profile">Profile</a></li>
                <li><a href="/admin">Admin Panel</a></li>
            </ul>
        </nav>
    </body>
    </html>
    """


# ─── Login ──────────────────────────────────────────────────────────
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        # Set an insecure session cookie (no HttpOnly, no Secure, no SameSite)
        resp = make_response(redirect(url_for("dashboard")))
        resp.set_cookie("session_user", username)  # Intentionally insecure
        return resp

    return """
    <!DOCTYPE html>
    <html>
    <head><title>Login</title></head>
    <body>
        <h1>Login</h1>
        <form action="/login" method="POST">
            <label>Username: <input type="text" name="username"></label><br>
            <label>Password: <input type="password" name="password"></label><br>
            <button type="submit">Login</button>
        </form>
        <a href="/">Back to Home</a>
    </body>
    </html>
    """


# ─── Register ───────────────────────────────────────────────────────
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        return redirect(url_for("login"))

    return """
    <!DOCTYPE html>
    <html>
    <head><title>Register</title></head>
    <body>
        <h1>Register</h1>
        <form action="/register" method="POST">
            <label>Email: <input type="email" name="email"></label><br>
            <label>Username: <input type="text" name="username"></label><br>
            <label>Password: <input type="password" name="password"></label><br>
            <button type="submit">Register</button>
        </form>
        <a href="/">Back to Home</a>
    </body>
    </html>
    """


# ─── Dashboard ──────────────────────────────────────────────────────
@app.route("/dashboard")
def dashboard():
    user = request.cookies.get("session_user", "Guest")
    return f"""
    <!DOCTYPE html>
    <html>
    <head><title>Dashboard</title></head>
    <body>
        <h1>Dashboard</h1>
        <p>Welcome, {user}!</p>
        <a href="/profile">View Profile</a> |
        <a href="/settings">Settings</a> |
        <a href="/">Home</a>
    </body>
    </html>
    """


# ─── Search (Reflected Input) ──────────────────────────────────────
@app.route("/search")
def search():
    query = request.args.get("q", "")
    # Intentionally reflects user input directly into the page (XSS risk)
    return f"""
    <!DOCTYPE html>
    <html>
    <head><title>Search</title></head>
    <body>
        <h1>Search</h1>
        <form action="/search" method="GET">
            <input type="text" name="q" value="{query}">
            <button type="submit">Search</button>
        </form>
        <p>Results for: {query}</p>
        <p>No results found.</p>
        <a href="/">Back to Home</a>
    </body>
    </html>
    """


# ─── Profile ────────────────────────────────────────────────────────
@app.route("/profile")
def profile():
    return """
    <!DOCTYPE html>
    <html>
    <head><title>Profile</title></head>
    <body>
        <h1>Profile</h1>
        <p>User: testuser</p>
        <p>Email: test@example.com</p>
        <a href="/dashboard">Dashboard</a> |
        <a href="/">Home</a>
    </body>
    </html>
    """


# ─── Settings ───────────────────────────────────────────────────────
@app.route("/settings")
def settings():
    return """
    <!DOCTYPE html>
    <html>
    <head><title>Settings</title></head>
    <body>
        <h1>Settings</h1>
        <form action="/settings" method="POST">
            <label>Display Name: <input type="text" name="display_name"></label><br>
            <button type="submit">Save</button>
        </form>
        <a href="/dashboard">Dashboard</a>
    </body>
    </html>
    """


# ─── Admin (Debug Traceback) ───────────────────────────────────────
@app.route("/admin")
def admin():
    # Intentionally triggers an unhandled exception to expose Werkzeug debugger
    data = None
    return f"""
    <!DOCTYPE html>
    <html>
    <head><title>Admin</title></head>
    <body>
        <h1>Admin Panel</h1>
        <p>Status: {data.upper()}</p>
    </body>
    </html>
    """


# ─── Error endpoint ────────────────────────────────────────────────
@app.route("/error")
def error_page():
    # This will cause an intentional traceback
    return 1 / 0


@app.route("/test")
def test():
    return 1+1


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5005)
