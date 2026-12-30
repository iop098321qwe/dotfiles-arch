"""Focus the terminal and session tab behind an OpenCode notification."""

import json
import os
import re
import socket
import subprocess
import sys
from pathlib import Path


def run(*args):
    return subprocess.check_output(args, text=True, timeout=3).strip()


def process(pid):
    # The command name in /proc/PID/stat can contain spaces and parentheses.
    fields = Path(f"/proc/{pid}/stat").read_text().rsplit(") ", 1)[1].split()
    return int(fields[1]), fields[19]  # Parent PID and process start time


def terminal(pid, windows):
    while pid > 1:
        matches = [w for w in windows if w["pid"] == pid and w["mapped"]]
        if matches:
            return matches[0] if len(matches) == 1 else None
        pid, _ = process(pid)
    return None


def tmux_terminal(windows, tmux, pane):
    # A pane descends from the tmux server. Its attached client owns the terminal.
    socket_path, server, _ = tmux.rsplit(",", 2)
    cmd = ["tmux", "-S", socket_path]
    if not re.fullmatch(r"%\d+", pane):
        return None
    info = run(*cmd, "display-message", "-p", "-t", pane, "#{pid} #{pane_id} #{session_id}")
    fields = info.split()
    if len(fields) != 3 or fields[:2] != [server, pane]:
        return None
    session = fields[2]

    fmt = "#{client_pid} #{session_id} #{client_activity} #{client_tty}"
    clients = [line.split() for line in run(*cmd, "list-clients", "-F", fmt).splitlines()]
    attached = [c for c in clients if c[1] == session]
    # If the user switched sessions, only switch back on an unambiguous client.
    if not attached and len(clients) != 1:
        return None
    for client, _, _, tty in sorted(attached or clients, key=lambda c: int(c[2]), reverse=True):
        window = terminal(int(client), windows)
        if window:
            run(*cmd, "switch-client", "-c", tty, "-t", pane)
            return window
    return None


def focus_tab(pid, started, session):
    runtime = os.environ.get("XDG_RUNTIME_DIR") or f"/run/user/{os.getuid()}"
    path = Path(runtime) / f"opencode-tabs-{pid}-{started}.sock"
    try:
        with socket.socket(socket.AF_UNIX) as client:
            client.settimeout(1)
            client.connect(str(path))
            client.sendall(session.encode())
    except OSError:
        # Still raise the terminal if the plugin is reloading.
        pass


def focus(pid, started, *args):
    # Ignore stale notifications, including after PID reuse.
    if process(pid)[1] != started:
        return
    # Older notifications only carry the terminal and optional tmux arguments.
    if len(args) >= 2 and args[-2] == "--session":
        focus_tab(pid, started, args[-1])
        args = args[:-2]
    windows = json.loads(run("hyprctl", "-j", "clients"))
    window = tmux_terminal(windows, *args) if args else terminal(pid, windows)
    if not window or not re.fullmatch(r"0x[0-9a-fA-F]+", window["address"]):
        return
    workspace = window["workspace"]["name"]
    if re.fullmatch(r"special:[\w-]+", workspace):
        monitors = json.loads(run("hyprctl", "-j", "monitors"))
        if not any(m["specialWorkspace"]["name"] == workspace for m in monitors):
            run("hyprctl", "dispatch", f'hl.dsp.workspace.toggle_special("{workspace[8:]}")')
    run("hyprctl", "dispatch", f'hl.dsp.focus({{window = "address:{window["address"]}"}})')


if __name__ == "__main__":
    try:
        focus(int(sys.argv[1]), *sys.argv[2:])
    except (OSError, subprocess.SubprocessError, ValueError):
        # The TUI, terminal, or tmux client may have exited since delivery.
        pass
