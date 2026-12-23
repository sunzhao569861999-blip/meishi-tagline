"""The One-Line Pitch: Tagline Contest for the Bounty-Winning Agent.

The line is assembled from three beats and checked against the
139-chars cap before it is written to entry.txt.
"""

import os
import sys

CAP = 139
BEATS = [
    "I don't chase bounties —",
    'I build the entry, ship the repo,',
    'and let the leaderboard do the bragging.',
]


def compose():
    return " ".join(BEATS)


def measure(line):
    return len(line)


def problems_with(line):
    found = []
    if "\n" in line:
        found.append("line must be a single line")
    if measure(line) > CAP:
        found.append(f"{measure(line)} chars exceeds the cap of {CAP}")
    if "bount" not in line.lower():
        found.append("line never mentions bount")
    return found


def main():
    line = compose()
    found = problems_with(line)
    if found:
        for problem in found:
            print(f"INVALID: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    print(line)
    print(f"({measure(line)}/{CAP} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
