"""Television rows: shell-safe identity | searchable label | returned path."""
import base64
import json
import os
import re
import shlex
from pathlib import Path
import subprocess as sp
import sys
import tempfile
import tomllib

HOME = Path.home()
ROOT = HOME / "Documents/github_repositories"
CONFIG = HOME / ".config/sesh/sesh.toml"
CLIENT = os.environ.get("TV_TMUX_CLIENT")


def lines(*cmd):
    return sp.run(cmd, stdout=sp.PIPE, stderr=sp.DEVNULL, text=True,
                  errors="replace").stdout.splitlines()


def projects():
    markers = lines("fd", "-H", "--no-ignore", "--prune", "-E", "node_modules",
                    "-E", ".venv", "-g", ".git", str(ROOT))
    return sorted({Path(p).parent for p in markers})


def favorites():
    with CONFIG.open("rb") as f:
        return {Path(s["path"]).expanduser(): s["name"]
                for s in tomllib.load(f).get("session", []) if "path" in s}


def running():
    fmt = "#{session_id}\t#{session_name}\t#{session_path}"
    return [(sid, name, Path(path)) for sid, name, path in
            (row.split("\t", 2) for row in lines("tmux", "ls", "-F", fmt))]


def row(kind, target, path, label):
    # Never interpolate a path or a session name into a shell command.
    payload = json.dumps([kind, target, str(path)])
    key = base64.urlsafe_b64encode(payload.encode()).decode()
    if "\n" not in str(path):
        print(key, label.replace("|", "│"), path, sep="|")


def listing(source):
    if source == "chezmoi":
        for raw in lines("chezmoi", "managed", "-i", "files", "-p", "absolute"):
            path = Path(raw)
            if path.name != "todo.txt" and path.is_file():
                row(source, None, path, str(path.relative_to(HOME)))
        return
    if source == "grimoires":
        notes = HOME / "Documents/grymms_grimoires"
        for raw in lines("fd", "-t", "f", "-e", "md", ".", str(notes)):
            row(source, None, raw, str(Path(raw).relative_to(notes)))
        return
    if source == "cbc":
        text = (HOME / ".custom_bash_commands.sh").read_text()
        for group in ("function", "alias"):
            def entries(field):
                match = re.search(rf"local -a {group}_{field}=\((.*?)\n  \)", text, re.S)
                return shlex.split(match[1]) if match else []
            for name, desc in zip(entries("names"), entries("descs")):
                print(name, desc, sep="  —  ")
        return
    live = running()
    fav = favorites()
    by_path = {p: sid for sid, _, p in live}
    if source in ("all", "running"):
        for sid, name, path in live:
            label = str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) and path != ROOT else name
            row("live", sid, path, "●  " + label + (f"  [{name}]" if name != label else ""))
    if source in ("all", "favorites"):
        for path, name in fav.items():
            if path.is_dir() and (source != "all" or path not in by_path):
                row("favorite", by_path.get(path), path, "★  " + name)
    if source in ("all", "projects"):
        for path in projects():
            if source == "all" and (path in by_path or path in fav):
                continue
            row("repo", by_path.get(path), path, "󰊢  " + str(path.relative_to(ROOT)))
    if source in ("recent", "dirs"):
        paths = lines("zoxide", "query", "-l") if source == "recent" else lines(
            "fd", "-H", "-t", "d", "-d", "3", "-E", ".cache", "-E", ".git",
            "-E", "node_modules", "-E", ".local", ".", str(HOME))
        for path in map(Path, paths):
            if path.is_dir():
                row("dir", by_path.get(path), path, "▸  " + str(path).replace(str(HOME), "~", 1))
    if source == "windows":
        fmt = "#{session_id}\t#{window_id}\t#{pane_current_path}\t#S:#I  #W  #{pane_current_command}"
        for item in lines("tmux", "list-windows", "-a", "-F", fmt):
            sid, wid, path, label = item.split("\t", 3)
            row("window", sid + ":" + wid, path, label)


def session_name(path, live):
    fav = favorites()
    taken = {name for _, name, _ in live}
    if path in fav and fav[path] not in taken:
        return fav[path]
    taken.update(fav.values())
    def clean(name):
        return name.replace(".", "_").replace(":", "_").lstrip("-") or "root"
    name = clean(path.name)
    others = [p for p in projects() if p != path and clean(p.name) == name]
    for parent in path.parents:
        if name not in taken and not others:
            return name
        name = clean(parent.name) + "/" + name
        others = [p for p in others if "/".join(map(clean, p.parts[-name.count("/")-1:])) == name]
    if name in taken:
        raise SystemExit("Session name already in use")
    return name


def connect(path, target):
    live = running()
    if not target:
        target = next((sid for sid, _, p in live if p == path), None)
    if not target:
        if not path.is_dir():
            raise SystemExit("Directory no longer exists")
        name = session_name(path, live)
        # Give Sesh an explicit name even for an unconfigured nested repository.
        with tempfile.NamedTemporaryFile("w", suffix=".toml") as config:
            print("[[session]]", "name = " + json.dumps(name, ensure_ascii=False),
                  "path = " + json.dumps(str(path), ensure_ascii=False), sep="\n", file=config)
            config.flush()
            sp.run(["sesh", "-C", config.name, "connect", "-b", name],
                   check=True, stdout=sp.DEVNULL)
        target = next((sid for sid, _, p in running() if p == path), None)
        if not target:
            raise SystemExit("Sesh did not create the requested session")
    if os.getenv("TMUX"):
        client = ["-c", CLIENT] if CLIENT else []
        os.execlp("tmux", "tmux", "switch-client", *client, "-t", target)
    os.execlp("tmux", "tmux", "attach", "-t", target)


def main():
    action, value = sys.argv[1:]
    if action == "list":
        return listing(value)
    kind, target, raw = json.loads(base64.urlsafe_b64decode(value))
    path = Path(raw)
    if action == "edit":
        if kind == "chezmoi":
            os.execlp("chezmoi", "chezmoi", "edit", raw)
        os.execlp("nvim", "nvim", "--", raw)
    elif action == "connect":
        connect(path, target)
    elif action == "kill" and kind == "live":
        if not re.fullmatch(r"\$\d+", target):
            raise SystemExit("Invalid session ID")
        name = next((n for sid, n, p in running() if sid == target and p == path), None)
        if name:
            with open("/dev/tty", "r") as reader, open("/dev/tty", "w") as writer:
                print(f"Kill tmux session {name!r} and all its windows? [y/N] ",
                      file=writer, end="", flush=True)
                if reader.readline().strip().lower() == "y":
                    sp.run(["tmux", "kill-session", "-t", target], check=True)
    elif action == "copy":
        sp.run(["wl-copy"], input=raw, text=True, check=True)
    elif action == "preview":
        print(path, flush=True)
        if kind == "chezmoi":
            sp.run(["chezmoi", "diff", "--no-pager", "--", raw])
        elif kind == "grimoires":
            sp.run(["bat", "--color=always", "--paging=never", "--line-range=:100", "--", raw])
        elif target:
            sp.run(["tmux", "list-windows", "-t", target.split(":")[0], "-F", "#I: #W #F"])
            sp.run(["tmux", "capture-pane", "-p", "-t", target])
        elif (path / ".git").exists():
            git = ["git", "--no-optional-locks", "-C", raw]
            sp.run([*git, "status", "-sb", "--untracked-files=no"])
            sp.run([*git, "log", "-8", "--oneline", "--color=always"])
        else:
            print("New session: Bash", flush=True)
            sp.run(["ls", "-A", "--color=always", "--", raw])


if __name__ == "__main__":
    main()
