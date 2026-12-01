#!/usr/bin/env python3
"""Tiny Advent of Code helper (stdlib only).

  ./aoc.py new 1 [-l cpp]   scaffold YEAR/day01/ (python or cpp) and download the input
  ./aoc.py fetch 1          (re)download the input
  ./aoc.py run 1 [-e]       run the solution on input.txt (or example.txt with -e)
  ./aoc.py submit 1 2 1234  submit answer 1234 for day 1 part 2

Session cookie: $AOC_SESSION, or ~/.config/aoc/session.
Year: --year N, default = current year.
"""
import argparse
import datetime
import os
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent
# AoC asks automated tools to identify themselves.
USER_AGENT = "github.com/Devansh121/aoc (personal aoc.py helper)"


def session() -> str:
    tok = os.environ.get("AOC_SESSION")
    f = Path.home() / ".config/aoc/session"
    if not tok and f.exists():
        tok = f.read_text().strip()
    if not tok:
        sys.exit("No session cookie. Put it in ~/.config/aoc/session (see README).")
    return tok


def request(url: str, data: dict | None = None) -> str:
    body = urllib.parse.urlencode(data).encode() if data else None
    req = urllib.request.Request(url, data=body, headers={
        "Cookie": f"session={session()}",
        "User-Agent": USER_AGENT,
    })
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.read().decode()
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code} for {url}: {e.read().decode()[:200].strip()}")


def day_dir(year: int, day: int) -> Path:
    return ROOT / str(year) / f"day{day:02d}"


def check_unlocked(year: int, day: int) -> None:
    # Puzzles unlock at midnight US Eastern (05:00 UTC). AoC asks people not to
    # request inputs early, so refuse locally instead of hitting the server.
    unlock = datetime.datetime(year, 12, day, 5, 0, tzinfo=datetime.timezone.utc)
    left = unlock - datetime.datetime.now(datetime.timezone.utc)
    if left.total_seconds() > 0:
        local = unlock.astimezone().strftime("%b %d %H:%M %Z")
        h, rem = divmod(int(left.total_seconds()), 3600)
        sys.exit(f"Day {day} unlocks {local} (in {h}h {rem // 60}m). Run fetch {day} then.")


def fetch(year: int, day: int, force: bool = False) -> None:
    out = day_dir(year, day) / "input.txt"
    if out.exists() and not force:
        print(f"{out.relative_to(ROOT)} already exists (cached, not re-downloading)")
        return
    check_unlocked(year, day)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(request(f"https://adventofcode.com/{year}/day/{day}/input"))
    print(f"wrote {out.relative_to(ROOT)}")


EXT = {"py": "py", "python": "py", "cpp": "cpp", "c++": "cpp"}


def new(year: int, day: int, lang: str) -> None:
    d = day_dir(year, day)
    d.mkdir(parents=True, exist_ok=True)
    sol = d / f"solution.{EXT[lang]}"
    if not sol.exists():
        tpl = (ROOT / f"templates/solution.{EXT[lang]}").read_text()
        sol.write_text(tpl.replace("{year}", str(year)).replace("{day}", str(day)))
        (d / "example.txt").touch()
        print(f"created {sol.relative_to(ROOT)} and example.txt")
    fetch(year, day)


def run(year: int, day: int, example: bool) -> None:
    d = day_dir(year, day)
    inp = "example.txt" if example else "input.txt"
    cpp, py = d / "solution.cpp", d / "solution.py"
    if cpp.exists():
        exe = d / ".build" / "solution"
        exe.parent.mkdir(exist_ok=True)
        if not exe.exists() or exe.stat().st_mtime < cpp.stat().st_mtime:
            cc = subprocess.run(["g++", "-std=c++20", "-O2", "-Wall", "-o", str(exe), str(cpp)])
            if cc.returncode:
                sys.exit("compile failed")
        subprocess.run([str(exe), str(d / inp)])
    elif py.exists():
        subprocess.run([sys.executable, str(py), inp])
    else:
        sys.exit(f"no solution in {d.relative_to(ROOT)}; run ./aoc.py new {day}")


def submit(year: int, day: int, part: int, answer: str) -> None:
    html = request(f"https://adventofcode.com/{year}/day/{day}/answer",
                   {"level": str(part), "answer": answer})
    m = re.search(r"<article>(.*?)</article>", html, re.S)
    text = re.sub(r"<[^>]+>", "", m.group(1) if m else html)
    text = re.sub(r"\s+", " ", text).strip()
    print(text)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--year", type=int, default=datetime.date.today().year)
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("new", "fetch", "run"):
        s = sub.add_parser(name)
        s.add_argument("day", type=int)
        if name == "new":
            s.add_argument("-l", "--lang", choices=sorted(EXT), default="py")
        if name == "fetch":
            s.add_argument("-f", "--force", action="store_true")
        if name == "run":
            s.add_argument("-e", "--example", action="store_true")
    s = sub.add_parser("submit")
    s.add_argument("day", type=int)
    s.add_argument("part", type=int, choices=(1, 2))
    s.add_argument("answer")
    a = p.parse_args()

    if a.cmd == "new":
        new(a.year, a.day, a.lang)
    elif a.cmd == "fetch":
        fetch(a.year, a.day, a.force)
    elif a.cmd == "run":
        run(a.year, a.day, a.example)
    else:
        submit(a.year, a.day, a.part, a.answer)


if __name__ == "__main__":
    main()
