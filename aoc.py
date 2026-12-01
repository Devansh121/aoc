#!/usr/bin/env python3
"""Tiny Advent of Code helper (stdlib only).

  ./aoc.py new 1            scaffold YEAR/day01/ and download the input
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


def fetch(year: int, day: int, force: bool = False) -> None:
    out = day_dir(year, day) / "input.txt"
    if out.exists() and not force:
        print(f"{out.relative_to(ROOT)} already exists (cached, not re-downloading)")
        return
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(request(f"https://adventofcode.com/{year}/day/{day}/input"))
    print(f"wrote {out.relative_to(ROOT)}")


def new(year: int, day: int) -> None:
    d = day_dir(year, day)
    d.mkdir(parents=True, exist_ok=True)
    sol = d / "solution.py"
    if not sol.exists():
        tpl = (ROOT / "templates/solution.py").read_text()
        sol.write_text(tpl.replace("{year}", str(year)).replace("{day}", str(day)))
        (d / "example.txt").touch()
        print(f"created {sol.relative_to(ROOT)} and example.txt")
    fetch(year, day)


def run(year: int, day: int, example: bool) -> None:
    sol = day_dir(year, day) / "solution.py"
    if not sol.exists():
        sys.exit(f"{sol.relative_to(ROOT)} missing; run ./aoc.py new {day}")
    subprocess.run([sys.executable, str(sol), "example.txt" if example else "input.txt"])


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
        new(a.year, a.day)
    elif a.cmd == "fetch":
        fetch(a.year, a.day, a.force)
    elif a.cmd == "run":
        run(a.year, a.day, a.example)
    else:
        submit(a.year, a.day, a.part, a.answer)


if __name__ == "__main__":
    main()
