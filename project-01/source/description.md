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
