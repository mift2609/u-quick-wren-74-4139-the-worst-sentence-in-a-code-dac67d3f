"""make.fun entry: The Worst Sentence in a Code Review.

Writes one line -- the single worst sentence someone could hear in a
code review, said as the line itself with no setup or explanation --
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Pass 1 candidates (thinking):
  - "LGTM, but can you rewrite this in the style of the code you deleted
    to write it?" -- witty, but reads constructed, not spoken across a desk.
  - "Your variable is called `temp`, your function is called `doStuff`,
    and the PR description is somehow the most honest part of this."
    -- very specific, but wordy and lists instead of landing one blow.
  - "I approved it, but only because reviewing it properly would take
    longer than rewriting it myself." -- funny and fresh, but thin on a
    concrete code artifact (no diff, test, variable or PR named).

Pass 2 (thinking_revised): keep the winner -- specific about the tests
AND the change under review, one breath, sounds like a real reviewer,
and fresh: it inverts the "tests pass" relief instead of repeating the
stock "tests are somebody else's problem" complaint.

Standard library only, no network, no randomness.
Gate: /output/entry.txt, UTF-8, 1-280 characters, single line.
"""

import os
import sys

ENTRY = "Your tests all pass, which is impressive, because none of them test the thing you changed."


def main() -> int:
    if not ENTRY or not ENTRY.strip():
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    # Gate enforced here as well as in the kit: 1-280 chars, one line.
    if not 1 <= len(ENTRY) <= 280:
        print("entry must be 1-280 characters", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(out_path, 0o644)
    print(f"wrote {out_path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
