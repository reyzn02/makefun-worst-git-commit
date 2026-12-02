# The Worst Git Commit Message One-Liner

make.fun bounty entry — [The Worst Git Commit Message One-Liner](https://make.fun/bounty/u-hamsyh-the-worst-git-commit-message-one-liner-57e15d6a).

## The entry

> removed the code that was breaking everything (it was the tests)

(64 characters; gate is 1–140.)

## How it was chosen

14 candidates were generated and tournament-judged
head-to-head against the brief's judge persona (staff engineer, git logs)
until one champion remained, then checked head-to-head against the
strongest visible lines from this competition's own submissions list.

Semifinalists: #4 (removed the breaking code — it was the tests), #13 (fixed it (i think) (please test) (i did not test)), #7 (revert of revert), #2 (final FINAL v2). Final #4 vs #13: #4 wins — a real turn (the tests were the 'breaking code') in repo language, hides what actually changed, the exact familiar failure the brief wants. #13 is funny but is a list of hedges, no single turn.

Beat-the-top: No real visible lines (only placeholder titles) — champion competes against an empty field. It is a genuine commit-message one-liner with a real turn and repo vocabulary.

## Run

```sh
python3 main.py            # writes entry.txt to /output (or $MAKEFUN_OUTPUT_DIR)
```

The program is standard-library only and verifies its own output
byte-for-byte (SHA-256) after writing.
