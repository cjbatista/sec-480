import os
import secrets
import sqlite3
from functools import wraps

import click
from flask import Flask, abort, g, redirect, render_template, request, session, url_for
from jinja2 import DictLoader
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.config.update(
    SECRET_KEY=os.environ.get("SECRET_KEY") or secrets.token_hex(32),
    DATABASE=os.environ.get("NOTES_DB", "notes.db"),
    SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=os.environ.get("COOKIE_SECURE", "1") != "0",
    PERMANENT_SESSION_LIFETIME=3600,  # log out after one idle hour
    MAX_CONTENT_LENGTH=16 * 1024,  # refuse oversized requests
)
NOTE_MAX = 280
DUMMY_HASH = generate_password_hash(secrets.token_urlsafe(16))

app.jinja_loader = DictLoader({
    "base.html": """<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Notes</title></head>
<body>{% if session.user_id %}<p>Signed in as {{ session.username }} |
<a href="{{ url_for('new_note') }}">New note</a> | <a href="{{ url_for('notes') }}">My notes</a></p>
<form method="post" action="{{ url_for('logout') }}"><input type="hidden" name="csrf" value="{{ csrf_token() }}">
<button>Log out</button></form>{% endif %}{% if error %}<p role="alert">{{ error }}</p>{% endif %}
{% block body %}{% endblock %}</body></html>""",
    "login.html": """{% extends "base.html" %}{% block body %}<h1>Log in</h1>
<form method="post"><input type="hidden" name="csrf" value="{{ csrf_token() }}">
<p><label>Username <input name="username" required maxlength="50" autocomplete="username"></label></p>
<p><label>Password <input name="password" type="password" required autocomplete="current-password"></label></p>
<button>Log in</button></form>{% endblock %}""",
    "new.html": """{% extends "base.html" %}{% block body %}<h1>New note</h1>
<form method="post"><input type="hidden" name="csrf" value="{{ csrf_token() }}">
<p><textarea name="body" required maxlength="{{ note_max }}" rows="4" cols="40"></textarea></p>
<button>Save note</button></form>{% endblock %}""",
    "notes.html": """{% extends "base.html" %}{% block body %}<h1>My notes</h1><ul>{% for n in notes %}
<li>{{ n.created_at }} UTC: {{ n.body }}</li>{% else %}<li>No notes yet.</li>{% endfor %}</ul>{% endblock %}""",
})

def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db

@app.teardown_appcontext
def close_db(_exc):
    if (db := g.pop("db", None)) is not None:
        db.close()

with app.app_context():  # create the tables on first run
    get_db().executescript("""
        CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY,
            username TEXT UNIQUE NOT NULL, password_hash TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL
            REFERENCES users(id), body TEXT NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP);""")

@app.template_global()
def csrf_token():
    if "csrf" not in session:
        session["csrf"] = secrets.token_urlsafe(32)
    return session["csrf"]

@app.before_request
def check_csrf():
    if request.method == "POST":
        expected, sent = session.get("csrf", ""), request.form.get("csrf", "")
        if not expected or not secrets.compare_digest(sent.encode(), expected.encode()):
            abort(400, "Missing or invalid CSRF token.")

@app.after_request
def security_headers(resp):
    resp.headers.update({
        "Content-Security-Policy": "default-src 'self'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'",
        "X-Content-Type-Options": "nosniff", "X-Frame-Options": "DENY",
        "Referrer-Policy": "no-referrer", "Cache-Control": "no-store"})
    return resp

def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return wrapped

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        user = get_db().execute("SELECT * FROM users WHERE username = ?",
                                (request.form.get("username", ""),)).fetchone()
        stored = user["password_hash"] if user else DUMMY_HASH  # equal work for unknown names
        if check_password_hash(stored, request.form.get("password", "")) and user:
            session.clear()  # fresh session at login, which also rotates the CSRF token
            session.permanent = True
            session.update(user_id=user["id"], username=user["username"])
            return redirect(url_for("notes"))
        error = "Invalid username or password."
    return render_template("login.html", error=error)

@app.route("/", methods=["GET", "POST"])
@login_required
def new_note():
    error = None
    if request.method == "POST":
        body = request.form.get("body", "").strip()
        if 1 <= len(body) <= NOTE_MAX:
            with get_db() as db:
                db.execute("INSERT INTO notes (user_id, body) VALUES (?, ?)", (session["user_id"], body))
            return redirect(url_for("notes"))
        error = f"A note must be between 1 and {NOTE_MAX} characters."
    return render_template("new.html", error=error, note_max=NOTE_MAX)

@app.route("/notes")
@login_required
def notes():
    rows = get_db().execute("SELECT body, created_at FROM notes WHERE user_id = ? ORDER BY id DESC",
                            (session["user_id"],)).fetchall()
    return render_template("notes.html", notes=rows)

@app.post("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.cli.command("create-user")
@click.argument("username")
@click.password_option()
def create_user(username, password):
    """Create an account from the terminal: flask --app app create-user alice"""
    if not (3 <= len(username) <= 50 and username.isalnum()) or len(password) < 12:
        raise click.UsageError("Username: 3 to 50 letters or digits. Password: at least 12 characters.")
    try:
        with get_db() as db:
            db.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)",
                       (username, generate_password_hash(password)))
    except sqlite3.IntegrityError:
        raise click.UsageError(f"User {username!r} already exists.") from None
    click.echo(f"Created user {username}.")

if __name__ == "__main__":
    app.run()  # debug stays off; for real use, run under a WSGI server behind HTTPS
