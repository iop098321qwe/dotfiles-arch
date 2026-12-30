"""Focus the terminal behind an OpenCode notification on Omarchy."""

import json
import re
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
    socket, server, _ = tmux.rsplit(",", 2)
    cmd = ["tmux", "-S", socket]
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


def focus(pid, started, *tmux):
    # Ignore stale notifications, including after PID reuse.
    if process(pid)[1] != started:
        return
    windows = json.loads(run("hyprctl", "-j", "clients"))
    window = tmux_terminal(windows, *tmux) if tmux else terminal(pid, windows)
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
