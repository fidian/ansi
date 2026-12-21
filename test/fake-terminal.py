#!/usr/bin/env python3
"""Fake terminal for tty.test.

Runs a command with a new pseudo-terminal as its controlling terminal and
answers the report queries the way a terminal does. Prints what it saw:
"echoed" when an answer came back as echo, and the terminal's echo and
canonical mode after the command ended.

Usage: fake-terminal.py MODE COMMAND [ARGS...]

MODE is "st" or "bel" (how OSC answers end) or "interrupt" (send Ctrl-C
instead of answering).
"""

import os
import pty
import select
import signal
import sys
import termios
import time

mode = sys.argv[1]
pid, fd = pty.fork()

if pid == 0:
    # The test runner may ignore Ctrl-C; the command must not.
    signal.signal(signal.SIGINT, signal.SIG_DFL)
    os.execvp(sys.argv[2], sys.argv[2:])

osc_end = b"\x1b\\" if mode == "st" else b"\x07"
answers = [
    (b"\x1b[6n", b"\x1b[12;34R"),
    (b"\x1b[21t\x1b[5n", b"\x1b]lMy Title" + osc_end + b"\x1b[0n"),
    (b"\x1b[20t\x1b[5n", b"\x1b]LIcon" + osc_end + b"\x1b[0n"),
]
seen = b""
position = 0
deadline = time.time() + 20

while time.time() < deadline:
    ready, _, _ = select.select([fd], [], [], 0.1)

    if not ready:
        if os.waitpid(pid, os.WNOHANG)[0]:
            break
        continue

    try:
        data = os.read(fd, 4096)
    except OSError:
        break

    if not data:
        break

    seen += data

    while True:
        found = [(seen.find(q, position), q, a) for q, a in answers]
        found = [f for f in found if f[0] >= 0]

        if not found:
            break

        index, query, answer = min(found)
        position = index + len(query)
        os.write(fd, b"\x03" if mode == "interrupt" else answer)

try:
    attrs = termios.tcgetattr(fd)
    print("echo=%s" % ("on" if attrs[3] & termios.ECHO else "off"))
    print("icanon=%s" % ("on" if attrs[3] & termios.ICANON else "off"))
except termios.error as error:
    print("termios: %s" % error)

if b"12;34R" in seen or b"My Title" in seen:
    print("echoed")
