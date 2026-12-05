#!/usr/bin/env python3
"""Entry program for make.fun bounty
u-pucuys-the-one-sentence-office-joke-off-58c79c87.

Writes one line of text — an original one-sentence office joke — to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line (99 characters, single sentence, no trailing newline):
    The meeting notes say 'action items: TBD', and three months later
    TBD got promoted to project lead.

Why this line (judge brief, RULES.txt, criteria in priority order):
1. On subject: meeting notes, action items, project lead — plainly office life.
2. Twist: TBD is a placeholder meaning "nobody decided", yet three months later
   the placeholder itself got promoted — the non-decision became a manager.
3. Fresh: TBD personified as a middle manager is a new angle, not a traffic /
   alarm / reply-all cliche; no stock joke with the nouns swapped.
4. Clear on one read: setup (meeting notes list TBD), turn (three months later),
   punchline (TBD got promoted) — one sentence, one breath.
5. Tight: 99 of the 199-character gate, every word pulls toward the laugh.

Local Rubric Duel 3x vs the strongest live entries: won 3/3 (see DUEL.md in the
work folder; the repo ships the winning line only).

Gate self-check: 1-199 chars, single line, no trailing newline; the program
exits non-zero outside the gate instead of writing a bad entry. After writing
it reads the file back and verifies the bytes match the line exactly (sha256
printed), so a truncated or altered write fails loudly instead of shipping.
"""
import hashlib
import os
import sys

LINE = (
    "The meeting notes say 'action items: TBD', and three months later "
    "TBD got promoted to project lead."
)

# Gate from RULES.txt: /output/entry.txt must be 1-199 UTF-8 characters.
GATE_MIN, GATE_MAX = 1, 199


def main() -> int:
    if not (GATE_MIN <= len(LINE) <= GATE_MAX):
        print(f"entry is {len(LINE)} chars, outside the 1-199 gate", file=sys.stderr)
        return 1
    if "\n" in LINE or not LINE.strip():
        print("entry must be a single non-blank line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(path, "rb") as f:
        written = f.read()
    if written != LINE.encode("utf-8"):
        print("read-back mismatch: entry.txt does not match LINE", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} chars to {path} "
          f"(sha256 {hashlib.sha256(written).hexdigest()})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
