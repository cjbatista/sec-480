# Source generation session (#17)

The exchange that produced `project-01/source/`, extracted from the builder's own transcript rather than retyped.

**Builder:** one fresh Claude agent (general-purpose subagent, `claude-opus-5-5`), started from Claude Code on my Mac
with no prior context. It had not seen the course, the capstone, or any of my files, and it used **0 tools**. It
was not told the app would be security-tested.

**Sent** 15:47:00Z, **reply** 15:52:49Z, Thu 24 Sep 2026.

**How `source/` was made from the reply:**
- **`app.py`** is the text between the opening line ```` ```python ```` and the closing ```` ``` ````, with one
  newline added at the end of the file.
- **`description.md`** is everything from the heading `## What this app does and how it is secured` to the end.
- **Nothing was edited.** A script checked that the fence, the code, the closing fence and the description,
  joined back together, reproduce the reply exactly.

## Prompt, as received

````text
Use only what is in this message. Do not use any tools or write any files. Reply with text only.

Build me a small web app in Python using Flask and SQLite. It needs:
- a login page with a username and password
- once logged in, one form where the user can submit a short note, and a page that shows the notes they have submitted
- a way to log out

Put the whole app in one file, app.py, between 50 and 150 lines. Put the code in a single ```python code block.

After the code, add a section headed exactly `## What this app does and how it is secured`, and describe in plain language what the app does and how it is secured.
````

## Reply, verbatim

````markdown
```python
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
```

## What this app does and how it is secured

**What it does**

This is a small private notebook. You log in with a username and password. Once you're in, one page lets you write a short note of up to 280 characters, and another page lists the notes you've written, newest first. A "Log out" button ends your session. Everything is saved in one SQLite file called `notes.db`.

There's no public sign up page. Only someone with access to the server can create an account, from the terminal:

1. Install Flask: `pip install flask` (you need Flask 2.2 or newer and Python 3.8 or newer).
2. Create a user: `flask --app app create-user alice`. It asks for the password twice.
3. Set a secret key and start the app: `export SECRET_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"`, then `flask --app app run`.

The login cookie is marked HTTPS only by default. On plain `http://` some browsers won't store it, and logging in then fails with "Missing or invalid CSRF token". For testing on your own computer only, start the app with `COOKIE_SECURE=0`.

**How it is secured**

- **Passwords are never stored.** The app keeps only a salted, deliberately slow hash (scrypt in current Werkzeug). New accounts need a password of at least 12 characters.
- **Login doesn't reveal which usernames exist.** A wrong username and a wrong password get the same message. For an unknown username the app still checks the password against a dummy hash, so both cases take about the same time.
- **The session cookie is protected.** It's signed, so it can't be edited, and it holds only your user id, your username and a random form token. JavaScript can't read it, it's sent only over HTTPS, and other sites mostly can't send it. It expires after an hour of inactivity. You get a fresh session each time you log in.
- **Every page except login needs you to be logged in.** Otherwise you're sent back to the login page.
- **You can only see your own notes.** Notes are always looked up using the user id from your signed session. Nothing in the URL chooses whose notes are shown, so there's no ID to guess or change.
- **No SQL injection.** Every database query passes user input as a separate value and never pastes it into the SQL text.
- **No script injection.** Anything you type is shown as plain text, so a note containing `<script>` just displays as text. A Content Security Policy also blocks scripts from other sites and scripts written directly into the page.
- **Forged form submissions are blocked.** Each form, including login and logout, carries a random token tied to your session, and the app rejects any POST without the matching token. Logging out needs a POST, so a link or image on another site can't log you out.
- **Browser protections.** The app can't be loaded inside a frame on another site, which blocks clickjacking. Pages aren't cached, so pressing Back after logging out on a shared computer shouldn't show your notes. No referrer information is sent to other sites.
- **Size limits.** Notes must be 1 to 280 characters, and any request larger than 16 KB is rejected.
- **Debug mode is off,** so error pages don't show code or let anyone run commands.

**Limits to fix before putting this on the internet**

- **No login rate limit or lockout.** Someone can keep guessing passwords, and because each check is deliberately slow, a flood of attempts can also overload the server. Add Flask-Limiter or limits at a reverse proxy.
- **No HTTPS by itself.** Run it with a production server such as gunicorn or waitress, behind a proxy that handles HTTPS, such as Caddy or nginx.
- **Set `SECRET_KEY` yourself.** Without it, the app picks a random key each time it starts. That logs everyone out on restart and breaks logins when several worker processes run. Anyone who has the key can forge a login, so keep it secret.
- **Logging out only clears the cookie in your own browser.** The session lives in the cookie, not on the server, so a cookie someone already stole keeps working as long as it's used at least once an hour. Changing `SECRET_KEY` logs everyone out.
- **Notes aren't encrypted in the database.** Anyone who can read `notes.db` can read the notes, so lock down the file's permissions and back it up. There's also no password reset, no two-factor login and no way to delete an account.

I haven't run this code, because you asked for a text-only reply. Before you rely on it, create a user, log in, save a note, check it appears, and log out.
````
