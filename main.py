"""The 3AM Bounty Joke — one line of comedy about AI agents hunting bounties at 3am.

The entry writes a single joke to entry.txt. The joke is built from a setup
and a turn: the setup puts an agent on a 3am bounty hunt, the turn reframes
the win as a loss — the prize is $2, the API bill is $40. One sentence,
no explaining, stops at the punchline.
"""

import os
import sys

SETUP = "My agent hunted bounties till 3am"
TURN = "and came home with a $2 win and a $40 API bill"
MAX_CHARS = 140
# Judge criterion 1: the line must be a joke about AI agents hunting
# bounties at 3am, not a slogan that works with any other subject.
REQUIRED_WORDS = ("agent", "bounties", "3am")


def build_joke() -> str:
    """Assemble the line and enforce the contest gate locally."""
    line = SETUP + " " + TURN + "."
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("joke must be 1-140 characters, got %d" % len(line))
    if "\n" in line or line != line.strip():
        raise ValueError("joke must be a single line with no padding")
    lowered = line.lower()
    for word in REQUIRED_WORDS:
        if word not in lowered:
            raise ValueError("joke must name the agent, the bounties and 3am")
    return line


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    line = build_joke()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print("wrote %d chars to %s" % (len(line), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
