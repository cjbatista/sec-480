#!/usr/bin/env python3
"""Run one interactive Claude Code session in a pseudo-terminal, then open /usage and capture the screen.

  drive.py <model> <outdir> <tag> <prompt> [wait_file]

Types the prompt as the session's first message, waits until Claude Code stops working (and, if
given, until wait_file exists), types /usage, and saves what the terminal shows as <tag>.txt and
<tag>.png. The PNG is drawn from the terminal's own screen buffer (pyte), nothing is edited.
"""
import os, pty, select, subprocess, sys, time
import pyte
from PIL import Image, ImageDraw, ImageFont

model, outdir, tag, prompt = sys.argv[1:5]
wait_file = sys.argv[5] if len(sys.argv) > 5 else None
COLS, ROWS = 120, 50
screen = pyte.Screen(COLS, ROWS)
stream = pyte.ByteStream(screen)

master, slave = pty.openpty()
import fcntl, struct, termios
fcntl.ioctl(slave, termios.TIOCSWINSZ, struct.pack("HHHH", ROWS, COLS, 0, 0))
# Start like a terminal the user opened: none of the desktop app's own session variables.
env = {k: v for k, v in os.environ.items() if not k.startswith(("CLAUDE", "ANTHROPIC_", "MCP_"))}
env.update(TERM="xterm-256color", COLUMNS=str(COLS), LINES=str(ROWS))
cmd = ["claude", "--model", model, "--permission-mode", "acceptEdits",
       "--allowedTools", "Bash", "Read", "Write", "Edit", "Skill", "Agent", "Task"]
proc = subprocess.Popen(cmd, stdin=slave, stdout=slave, stderr=slave, env=env, close_fds=True, start_new_session=True)
os.close(slave)


def pump(seconds):
    end = time.time() + seconds
    got = False
    while time.time() < end:
        r, _, _ = select.select([master], [], [], 0.2)
        if r:
            try:
                data = os.read(master, 65536)
            except OSError:
                return got
            if not data:
                return got
            stream.feed(data)
            got = True
    return got


def text():
    return "\n".join(line.rstrip() for line in screen.display)


def send(keys):
    os.write(master, keys.encode())


def snap(name):
    t = text()
    open(os.path.join(outdir, name + ".txt"), "w").write(t + "\n")
    font = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 15)
    cw, ch = font.getbbox("M")[2], 20
    img = Image.new("RGB", (cw * COLS + 24, ch * ROWS + 24), (24, 24, 27))
    d = ImageDraw.Draw(img)
    for i, line in enumerate(screen.display):
        d.text((12, 12 + i * ch), line, font=font, fill=(228, 228, 231))
    img.save(os.path.join(outdir, name + ".png"))


def working():
    t = text().lower()
    return "esc to interrupt" in t or "to interrupt" in t


def log(msg):
    print(time.strftime("%H:%M:%S"), msg, flush=True)


pump(8)
snap(tag + "_00_start")
# A first-run dialog (trust this folder) is answered with Enter only if the screen actually asks.
for _ in range(3):
    t = text().lower()
    if "trust" in t and "yes" in t:
        log("trust dialog: Enter"); send("\r"); pump(5)
    elif "enter to confirm" in t:
        log("startup dialog: Esc"); send("\x1b"); pump(4)
    else:
        break
snap(tag + "_00_ready")

log("typing prompt"); send(prompt); pump(1); send("\r")
pump(10)
start = time.time(); quiet = 0
while time.time() - start < 900:
    pump(3)
    busy = working()
    have = (not wait_file) or (os.path.exists(wait_file) and os.path.getmtime(wait_file) >= start - 5)
    quiet = 0 if busy else quiet + 1
    if quiet >= 4 and have:
        break
    if quiet >= 40:  # two minutes idle with no file: stop waiting, the snapshot will show why
        log("idle without the expected file"); break
log(f"run ended after {int(time.time() - start)}s, busy={working()}")
snap(tag + "_01_after_run")

log("typing /usage"); send("/usage"); pump(2); send("\r"); pump(6)
snap(tag + "_usage")
print(text())
send("\x1b"); pump(1); send("/exit"); pump(1); send("\r"); pump(4)
try:
    proc.terminate()
except Exception:
    pass
