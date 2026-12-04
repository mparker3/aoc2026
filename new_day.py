#!/usr/bin/env python3
"""Scaffold a new Advent of Code day directory and push it to git."""

import argparse
import subprocess
import sys
from pathlib import Path

TEMPLATE = """\
import argparse
from pathlib import Path


def part1(lines: list[str]):
    pass


def part2(lines: list[str]):
    pass


def _main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        '-s', '--sample',
        action='store_true',
        help='Run against sample.txt instead of input.txt',
    )
    args = parser.parse_args()

    input_name = 'sample.txt' if args.sample else 'input.txt'
    input_path = Path(__file__).with_name(input_name)
    with open(input_path) as file:
        lines = [line.rstrip('\\n') for line in file]

    print(f'Part 1: {part1(lines)}')
    print(f'Part 2: {part2(lines)}')


if __name__ == '__main__':
    _main()
"""


def run_git(repo_root: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=repo_root, check=True)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create a new day<n> folder from template and push it to git."
    )
    parser.add_argument("day", type=int, help="Day number (e.g. 2)")
    parser.add_argument(
        "--no-git",
        action="store_true",
        help="Create the files without committing or pushing to git",
    )
    args = parser.parse_args()

    if args.day < 1:
        parser.error("day must be a positive integer")

    repo_root = Path(__file__).resolve().parent
    day_name = f"day{args.day}"
    day_dir = repo_root / day_name

    if day_dir.exists():
        print(f"Error: {day_dir} already exists.", file=sys.stderr)
        return 1

    day_dir.mkdir()
    (day_dir / "solution.py").write_text(TEMPLATE)
    (day_dir / "sample.txt").touch()
    (day_dir / "input.txt").touch()

    print(f"Created {day_name}/ (solution.py, sample.txt, input.txt)")

    if not args.no_git:
        run_git(repo_root, "add", day_name)
        run_git(repo_root, "commit", "-m", f"Add {day_name} scaffold", "--", day_name)
        run_git(repo_root, "push")
        print(f"Committed and pushed {day_name}/ (input.txt ignored)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
