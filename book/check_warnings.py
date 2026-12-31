#!/usr/bin/env python3
"""Fail if the last build of the book logged any warning.

Usage, from book/ after latexmk:  python3 check_warnings.py [--boxes] [main.log]

Overfull/underfull boxes are layout notices rather than warnings, so they are
only counted by default. With --boxes they are listed and also cause a failure.
"""
import argparse
import re
import sys
from pathlib import Path

WARNING = re.compile(r"\bwarning\b.*:|\bwarning \(|^Missing character:", re.IGNORECASE)
BOX = re.compile(r"^(Over|Under)full \\[hv]box")

# Warnings that are expected. Keep this list short and say why.
ALLOWED = (
    # preamble.tex selects the BibTeX backend on purpose.
    "Package biblatex Warning: Using fall-back bibtex backend",
    # biblatex's BibTeX backend forgets the previous run's citations, so with
    # sorting=none it asks for another run forever, and that request also sets
    # LaTeX's "undefined references" summary. Nothing real is hidden: each
    # undefined reference or citation gets its own warning, which still fails.
    "Package biblatex Warning: Please (re)run BibTeX on the file(s)",
    "LaTeX Warning: There were undefined references.",
)


def main():
    parser = argparse.ArgumentParser(description="Fail if the LaTeX build logged any warning.")
    parser.add_argument("log", nargs="?", type=Path, default=Path("main.log"))
    parser.add_argument("--boxes", action="store_true", help="also fail on overfull/underfull boxes")
    args = parser.parse_args()

    if not args.log.is_file():
        sys.exit(f"{args.log} not found: build the book first")
    # pdfTeX logs are not guaranteed to be valid UTF-8
    lines = args.log.read_text(encoding="latin-1").splitlines()
    if not any(line.startswith("Output written on") for line in lines):
        sys.exit(f"{args.log} is incomplete: the build failed or is still running")

    problems = []
    boxes = 0
    for i, line in enumerate(lines):
        if BOX.match(line):
            boxes += 1
            if args.boxes:
                problems.append(line)
        elif WARNING.search(line) and not line.startswith(ALLOWED):
            # Messages wrap, so show the lines that follow, up to a blank one
            message = [line]
            for extra in lines[i + 1 : i + 4]:
                if not extra.strip():
                    break
                message.append(extra)
            problems.append("\n    ".join(message))

    blg = args.log.with_suffix(".blg")
    if blg.is_file():
        for line in blg.read_text(encoding="latin-1").splitlines():
            if line.startswith("Warning--"):
                problems.append(f"BibTeX: {line}")

    for problem in problems:
        print(problem)
    print(f"{len(problems)} problem(s); {boxes} overfull/underfull boxes")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
