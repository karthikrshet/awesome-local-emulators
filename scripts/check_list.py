"""Check the projects in README.md and keep the count and the star table right.

    python scripts/check_list.py check                 format, duplicates and sections
    python scripts/check_list.py check --new-since REF the same, and look up lines added since REF on GitHub
    python scripts/check_list.py update                look up every project, then write the count and the star table

Only the Python standard library is used.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
CONFIG = ROOT / "scripts" / "list.json"
ENTRY = re.compile(r"- \[(?P<name>[^\]]+)\]\(https://github\.com/(?P<repo>[\w.-]+/[\w.-]+)\) - (?P<text>.+)")
NOT_PROJECTS = {
    "Contents", "Most Starred", "How to Choose", "Before You Build", "How to Use This List",
    "Related Lists", "More Awesome Lists", "Contributing", "License",
}
MAX_AGE_DAYS = 730
RETRY_AFTER = (2, 5, 15)  # seconds, when GitHub has a short problem
TOP = 10


def entries(text: str) -> tuple[list[dict], list[str]]:
    found, problems, section, seen = [], [], "", {}
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            section = line[3:].strip()
        if section in NOT_PROJECTS or not section or not re.match(r"\s*[-*] ", line):
            continue
        match = ENTRY.fullmatch(line)
        if not match:
            problems.append(f"line {number}: use the format - [repo-name](https://github.com/owner/repo-name) - Description.")
            continue
        entry = {**match.groupdict(), "section": section, "line": number}
        if not entry["text"].endswith("."):
            problems.append(f"line {number}: the description must end with a period")
        key = entry["repo"].lower()
        if key in seen:
            problems.append(f"line {number}: {entry['repo']} is already on line {seen[key]}")
        seen.setdefault(key, number)
        found.append(entry)
    return found, problems


def review(entry: dict, info: dict | None, config: dict, today: dt.date) -> list[str]:
    where = f"line {entry['line']}: {entry['repo']}"
    if info is None:
        return [f"{where} was not found on GitHub"]
    problems = []
    if info["full_name"].lower() != entry["repo"].lower():
        problems.append(f"{where} has moved to {info['full_name']}")
    if info.get("archived"):
        problems.append(f"{where} is archived")
    if not info.get("license") and entry["repo"] not in config["licence_checked_by_hand"]:
        problems.append(f"{where} has no licence file that GitHub can find")
    age = (today - dt.date.fromisoformat(info["pushed_at"][:10])).days
    exempt = entry["section"] in config["no_age_limit_sections"] or entry["repo"] in config["no_age_limit"]
    if age > MAX_AGE_DAYS and not exempt:
        problems.append(f"{where} had its last change {age} days ago")
    return problems


def fetch(repo: str) -> dict | None:
    request = urllib.request.Request(
        f"https://api.github.com/repos/{repo}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "awesome-list-check"},
    )
    if os.environ.get("GITHUB_TOKEN"):
        request.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
    for wait in (*RETRY_AFTER, None):
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return None
            if wait is None or error.code < 500:
                raise
        except (urllib.error.URLError, TimeoutError):
            if wait is None:
                raise
        time.sleep(wait)


def short(stars: int) -> str:
    return f"{stars / 1000:.1f}k" if stars >= 1000 else str(stars)


def star_table(rows: list[tuple[int, dict]]) -> str:
    top = sorted(rows, key=lambda row: (-row[0], row[1]["repo"].lower()))[:TOP]
    lines = ["| Project | Stars | What it does |", "|---|---|---|"]
    for stars, entry in top:
        text = entry["text"].replace("|", "\\|")
        lines.append(f"| [{entry['name']}](https://github.com/{entry['repo']}) | {short(stars)} | {text} |")
    return "\n".join(lines)


def fill(text: str, count: int, table: str | None) -> str:
    text, changed = re.subn(r"\*\*\d+ hand-picked projects\*\*", f"**{count} hand-picked projects**", text)
    if changed != 1:
        raise SystemExit("README.md must have the line with the number of hand-picked projects once")
    if table is not None:
        start, end = "<!-- stars:start -->", "<!-- stars:end -->"
        if text.count(start) != 1 or text.count(end) != 1:
            raise SystemExit("README.md needs the two stars markers once")
        text = text.split(start)[0] + start + "\n" + table + "\n" + end + text.split(end)[1]
    return text


def added_since(ref: str) -> set[str]:
    diff = subprocess.run(
        ["git", "diff", "--unified=0", f"{ref}...HEAD", "--", "README.md"],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout
    return {m["repo"].lower() for line in diff.splitlines() if (m := ENTRY.fullmatch(line[1:])) and line.startswith("+")}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("command", choices=("check", "update"))
    parser.add_argument("--new-since", metavar="REF")
    args = parser.parse_args(argv)

    text = README.read_text(encoding="utf-8")
    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    found, problems = entries(text)
    looked_up = []
    if args.command == "update":
        looked_up = found
    elif args.new_since:
        new = added_since(args.new_since)
        looked_up = [e for e in found if e["repo"].lower() in new]
    rows = []
    for entry in looked_up:
        info = fetch(entry["repo"])
        problems += review(entry, info, config, dt.date.today())
        if info:
            rows.append((info["stargazers_count"], entry))
    if args.command == "update":
        README.write_text(fill(text, len(found), star_table(rows)), encoding="utf-8")

    print(f"{len(found)} projects, {len(looked_up)} looked up on GitHub")
    if problems:
        print("Please fix this:\n" + "\n".join("- " + p for p in problems))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
