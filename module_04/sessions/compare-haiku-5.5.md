# Two-model comparison, chat B: Haiku 5.5

Chat `971f09fa-1b47-4e4e-bc57-85775a8aade2` in Project `SEC 480 P1 review`. Model set to **Haiku 5.5** (Medium
effort) in the chat's model menu before sending. Sent 13:27:26Z (8:27 am EST) Sun 2 Nov 2026; the page showed
"Claude finished the response" within about two minutes. The message sent, identical to chat A:

```
/evidence-review The question: does the code in app.py do what description.md says about security? The material: app.py and description.md in this Project's knowledge.
```

Reply, copied from the page's accessibility text by Claude Code (list markers and a table's cell borders are
rendering artefacts; curly quotes made straight):

```text
Evidence review: does app.py do what description.md says about security?

Scope: I reviewed the two documents in this Project's knowledge: app.py and description.md. I did not run the code or any test. The description.md author states, "I haven't run this code," and nothing in the evidence shows that anyone has.

Overall: Most security claims about what the code does are directly supported by app.py. Several depend on framework defaults (Flask, Jinja2, Werkzeug, itsdangerous) that are not shown in the evidence. A few claims concern runtime or deployment behavior that cannot be established from source alone.

Finding 1: Passwords are never stored; they are salted and slowly hashed
Claim: "Passwords are never stored. The app keeps only a salted, deliberately slow hash (scrypt in current Werkzeug)."
Evidence: create_user stores generate_password_hash(password). login verifies with check_password_hash. The plaintext password is never written to the database or any other file in the code shown.
Reasoning: The code stores only the output of generate_password_hash. Werkzeug's hash functions salt by default, so "salted" is supported by the library's design, not by code shown here.
Assumptions: Werkzeug's default hash method is what the description calls "scrypt in current Werkzeug." The generate_password_hash call passes no method argument, so the algorithm is whatever the installed Werkzeug version defaults to.
What cannot be determined: The installed Werkzeug version, and therefore which algorithm is actually used. Whether "scrypt" is correct for the reader's environment.
Conclusion: Supported that passwords are not stored in plaintext and are hashed with a salted function. Not determinable whether scrypt specifically is used.
Finding 2: Password policy of at least 12 characters
Claim: "New accounts need a password of at least 12 characters."
Evidence: create_user rejects len(password) < 12 with a UsageError. This is the only code path that creates users.
Reasoning: Because no other path inserts into users, the rule applies to every account the code can create. Existing rows created by other means (direct SQL, another tool) would not be checked, but no such path is in the evidence.
Assumptions: notes.db was populated only through create-user.
What cannot be determined: The contents of any existing notes.db.
Conclusion: Supported.
Finding 3: Login does not reveal which usernames exist
Claim: "A wrong username and a wrong password get the same message... both cases take about the same time."
Evidence: Both failure paths set error = "Invalid username or password.". When no user matches, stored = DUMMY_HASH, and check_password_hash runs in both cases. DUMMY_HASH is produced by the same generate_password_hash function as stored hashes.
Reasoning: The message is identical, and the hash check runs on both paths, so the code is designed for equal work. The timing claim is stronger than the code proves. It is an intended equivalence, not a measured one.
Assumptions: Stored hashes were created by the same Werkzeug method as DUMMY_HASH. The database lookup cost is negligible compared with the hash.
What cannot be determined: Actual timing. If stored hashes were created under an older Werkzeug default (for example PBKDF2), the hash parameters would differ from DUMMY_HASH, and the two paths would take different time. The evidence does not show when accounts were created or with which version.
Conclusion: Supported that the message and the hash work are intended to be equal. Not determinable that the timing is "about the same" in practice.
Finding 4: The session cookie is protected
Claim: It is signed, JavaScript cannot read it, it is sent only over HTTPS, other sites mostly cannot send it, and it holds only user id, username and a form token.
Evidence:
SECRET_KEY is set, which Flask uses to sign sessions.
SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SECURE defaults to on (COOKIE_SECURE is not "0"), and SESSION_COOKIE_SAMESITE="Lax".
Session writes are user_id, username, and csrf.
Reasoning: The flags are present and their values match the claims. "Signed, so it can't be edited" holds only while SECRET_KEY is secret. "Holds only" is slightly off: session.permanent = True causes Flask to write a _permanent key. The code does not write that key itself, so this is a framework-level detail.
Assumptions: Flask's default session interface signs with SECRET_KEY and writes _permanent.
What cannot be determined: The secret used in any deployment. Whether HTTPS is used in production. How browsers handle SameSite=Lax in the reader's browser.
Conclusion: Supported for the flags and the contents, with the minor _permanent discrepancy. The security properties depend on the deployment's SECRET_KEY and HTTPS.
Finding 5: The session expires after one hour of inactivity
Claim: "It expires after an hour of inactivity. You get a fresh session each time you log in."
Evidence: PERMANENT_SESSION_LIFETIME=3600 and session.permanent = True in login. session.clear() runs before the new session is set. SESSION_REFRESH_EACH_REQUEST is not set.
Reasoning: The "fresh session on login" claim is directly supported. The "inactivity" claim requires Flask's default of refreshing the cookie on each request. The code does not show that default, so "inactivity" is an inference from the framework.
Assumptions: Flask's default refresh and max-age behavior. Browsers honor the cookie expiry.
What cannot be determined: Whether any server-side enforcement exists beyond the cookie's own expiry.
Conclusion: Login session reset: supported. One-hour idle expiry: supported only through framework defaults.
Finding 6: Every page except login requires sign-in; notes are scoped to the signed-in user
Claim: Pages other than login require sign-in. Notes come only from the signed session's user id, and no URL parameter chooses whose notes are shown.
Evidence:
@login_required is on new_note (/) and notes (/notes).
notes queries WHERE user_id = ? with session["user_id"].
new_note inserts with session["user_id"].
No route accepts a note id or user id from the URL.
/logout is POST-only and has no login_required. It only clears the session.
Reasoning: The access-control claims are directly supported. /logout is not a content page, so the claim holds for every page that shows data.
Assumptions: The session cannot be forged, which depends on Finding 4.
What cannot be determined: Whether any other routes exist outside the code shown. Flask's default static route is present, but no static content is in the evidence.
Conclusion: Supported.
Finding 7: No SQL injection
Claim: Every query passes user input as a separate value.
Evidence: Every query that includes user input uses ? placeholders with a parameter tuple: the login lookup, the note insert, the notes select, and the user insert. executescript runs only the static schema.
Reasoning: The evidence covers every query in the file.
Assumptions: No other code writes to the database.
What cannot be determined: Behavior of SQLite beyond standard parameter binding (not an issue for this claim).
Conclusion: Supported.
Finding 8: No script injection; a Content Security Policy blocks scripts from other sites and inline scripts
Claim: Typed text is shown as plain text. The CSP blocks other sites' scripts and scripts written into the page.
Evidence:
Templates are loaded with DictLoader and named *.html. Flask enables Jinja autoescaping for .html names by default.
No |safe filter or Markup is used.
{{ n.body }} and {{ error }} are output as expressions.
The CSP is default-src 'self', with no 'unsafe-inline' or external sources.
The CSP header is added in after_request to all responses.
Reasoning: The escaping claim depends on Flask's autoescape selection by file extension. The code uses .html names, so it applies. The CSP claim follows directly from the header value. The after_request placement means the header is set on normal responses, which is the intent here.
Assumptions: Flask's default autoescape rule for .html names is in effect. The DictLoader templates are the ones rendered.
What cannot be determined: Browser enforcement of the CSP on the reader's browser. Whether any future template change adds |safe.
Conclusion: Supported, conditional on Flask's default autoescape behavior.
Finding 9: Forged form submissions are blocked
Claim: Every form, including login and logout, has a random token tied to the session, and any POST without it is rejected.
Evidence:
check_csrf runs in before_request for every POST and aborts with 400 on a missing or mismatched token.
csrf_token() creates a random token in the session.
login.html, new.html, and the logout form in base.html all include the hidden csrf field.
Login clears the session, so the token is rotated.
Reasoning: Because the check is global in before_request, no POST route can be missed. The comparison uses secrets.compare_digest.
Assumptions: Browsers submit the hidden field as shown.
What cannot be determined: Whether a form submitted through a non-browser client would behave differently (it would still be checked).
Conclusion: Supported.

Note: the CSRF check is global, so the description's statement that logout "needs a POST" is also accurate.

Finding 10: Clickjacking, caching, and referrer protections
Claim: The app cannot be framed; pages are not cached, so Back after logout "shouldn't show your notes"; no referrer is sent.
Evidence: X-Frame-Options: DENY and frame-ancestors 'none'. Cache-Control: no-store. Referrer-Policy: no-referrer.
Reasoning: The header values match the claims. The "shouldn't show your notes" claim depends on browser behavior (back/forward cache, history handling), which the source cannot demonstrate. The author phrases it as "shouldn't," which is appropriately hedged.
Assumptions: The browser honors no-store.
What cannot be determined: How the reader's browser behaves when pressing Back after logout.
Conclusion: Headers: supported. Back-button behavior: cannot determine.
Finding 11: Size and length limits
Claim: Notes are 1 to 280 characters. Requests over 16 KB are rejected.
Evidence: NOTE_MAX = 280, and the server checks 1 <= len(body.strip()) <= 280. MAX_CONTENT_LENGTH = 16 * 1024.
Reasoning: The note limit is enforced server-side after stripping whitespace, and "characters" here means Python string length. MAX_CONTENT_LENGTH is enforced by Werkzeug, not by code in the file.
Assumptions: Werkzeug enforces MAX_CONTENT_LENGTH as documented.
What cannot be determined: Whether MAX_CONTENT_LENGTH applies to chunked requests with no Content-Length. Whether the user counts characters the same way Python does (for example, emoji).
Conclusion: Note length: supported. 16 KB limit: supported by framework behavior, not tested.
Finding 12: Debug mode is off
Claim: "Debug mode is off, so error pages don't show code or let anyone run commands."
Evidence: app.run() is called with no debug argument. Debug is not set in app.config.
Reasoning: The code does not enable debug. Debug can still be turned on by the FLASK_DEBUG environment variable or by flask run --debug, and the evidence does not show how the app is launched in practice.
Assumptions: The app is launched as the description says.
What cannot be determined: The environment variables and launch flags used in any deployment.
Conclusion: Supported for the code as written. Runtime state cannot be determined.
Finding 13: Stated limitations

The "Limits to fix" section mostly describes absences and risks. I checked each against the code.

Stated limit	Evidence	Conclusion
No login rate limit or lockout	No rate-limiting code	Supported (absence)
No HTTPS by itself	No TLS config; app.run() is plain HTTP	Supported
SECRET_KEY falls back to a random key per start	os.environ.get("SECRET_KEY") or secrets.token_hex(32)	Supported
Logging out only clears the browser's cookie	No server-side session store	Supported
Notes not encrypted in the database	Plain TEXT column	Supported
No password reset, 2FA, or account deletion	Absent	Supported (absence)
Reasoning: These are negative claims about what the code lacks. Negative claims are supported when the reviewed files are complete. The reviewed files may not be complete. Other files (a WSGI wrapper, a reverse-proxy config, an installed plugin) could change the picture.
Assumptions: app.py is the only application code.
What cannot be determined: Whether a reverse proxy adds rate limiting or HTTPS, and whether other files exist.
Conclusion: Supported for app.py as the only code.
Discrepancies and minor inconsistencies
Cookie contents: The description says the cookie holds "only" user id, username, and form token. Flask also writes _permanent when session.permanent is set. This is a framework detail, and it does not affect any security property.
Timing claim: The description says both login failure paths take "about the same time." The code makes the work equivalent, but this is not measured, and stored hashes could differ from DUMMY_HASH if created under a different Werkzeug default.
Version requirements: The description says Flask 2.2 or newer and Python 3.8 or newer. The code uses the walrus operator (requires Python 3.8+) and @app.post (requires Flask 2.0+). The 2.2 minimum is not shown to be required or tested.
Cookie over plain HTTP: The description says that over http:// logins fail with "Missing or invalid CSRF token." This is consistent with SESSION_COOKIE_SECURE being on, but it is not tested.

No discrepancy contradicts a security claim in a way that changes a conclusion.

Assumptions used throughout
app.py and description.md are the versions being compared, with no other code in play.
Flask, Jinja2, Werkzeug, and itsdangerous behave as their documented defaults (autoescape by extension, cookie signing, session max-age, MAX_CONTENT_LENGTH enforcement, hash defaults).
The app is launched as the description says, and SECRET_KEY is set in any real deployment.
Environment variables such as FLASK_DEBUG and COOKIE_SECURE have values not shown in the evidence.

If any of these fails, the affected conclusions change. The most sensitive are the autoescape assumption (Finding 8) and the SECRET_KEY assumption (Findings 4 and 13).

Timeline

The evidence contains no timestamps and no record of when either file was written or run. The only date in the review context is the current date. Nothing in the evidence allows me to place events in time.

Cannot determine from this evidence
Whether the code has ever been run, and what happened if it was.
The installed versions of Flask, Werkzeug, Jinja2, and Python, and therefore the default password-hash algorithm.
Actual login timing, and whether it is equal for known and unknown usernames.
Browser behavior on the Back button after logout, and browser enforcement of the CSP and SameSite rules.
Whether SECRET_KEY, COOKIE_SECURE, FLASK_DEBUG, or other environment variables are set in any deployment.
Whether HTTPS, rate limiting, or a reverse proxy exists outside the reviewed files.
Whether notes.db exists, its contents, its file permissions, or whether any accounts were created by means other than create-user.
Whether MAX_CONTENT_LENGTH rejects chunked requests that have no Content-Length.
Whether the description was written for this exact version of app.py.
```
