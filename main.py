#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry generator.

Writes one line (140 characters or fewer): the most convincing lie a
developer tells themselves right before shipping on a Friday.

Selection is deterministic. Five original candidates are scored 0-10 on
the five judge criteria, in the judge's order:

1. Friday-ship lie (on subject)
2. Funny (a real laugh)
3. Convincing (exact tired-shipper self-deception)
4. Fresh (beyond off-by-one / works-on-my-machine stock)
5. Tight (every word earns its place, punch at the end)

The winner is picked by a weighted total that respects that order
(weights 5, 4, 3, 2, 1). The gate is then checked before writing.
"""

import os
import sys

MAX_CHARS = 140
WEIGHTS = (5, 4, 3, 2, 1)  # criteria 1..5, most important first

# Each candidate: (line, scores for criteria 1..5, short note)
CANDIDATES = [
    (
        "ship it, flag's only on for 2% of users, and those 2% are famously too shy to report bugs with screenshots",
        (9, 9, 9, 8, 9),
        "Canary lie: small rollout feels safe. Shy bug reporters with screenshots is the laugh.",
    ),
    (
        "ship it, rollback is one click if prod dies, please ignore the migration that already dropped the old column",
        (10, 9, 10, 7, 9),
        "Rollback lie: one-click safety that an irreversible migration already voided. Sharpened after run 1: 'ship it' is the release-chat button push, 'please ignore' adds the polite desperation that gets the laugh.",
    ),
    (
        "deploying 4:58pm Friday is generous, really, the weekend on-call gets two whole days to watch it fail in peace",
        (9, 9, 7, 9, 9),
        "On-call lie: reframing a Friday dump as generosity. Funny, more self-serving than self-deceived.",
    ),
    (
        "nobody's on the app Friday night anyway, apart from everyone ordering dinner, dates, and rides home at once",
        (8, 8, 8, 8, 7),
        "Traffic lie: quiet-weekend assumption against the Friday-night peak.",
    ),
    (
        "changelog can wait till Monday, future me will totally remember why commit 'fix stuff lol' touched billing",
        (7, 9, 9, 8, 9),
        "Changelog lie: future-me memory. Billing punch lands, button-pushing force is weaker.",
    ),
]


def weighted_total(scores):
    return sum(score * weight for score, weight in zip(scores, WEIGHTS))


def pick_winner(candidates):
    ranked = sorted(
        candidates,
        key=lambda c: (weighted_total(c[1]), c[1]),
        reverse=True,
    )
    return ranked[0]


def check_gate(line):
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(line)}")
    # Total file size includes the trailing newline written below.
    if len(line) + 1 > MAX_CHARS:
        raise ValueError("entry plus newline would exceed the gate")
    line.encode("utf-8")  # raises if not encodable as UTF-8 text


def write_entry(line):
    payload = line + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
        return "/output/entry.txt"
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8", newline="\n") as fh:
            fh.write(payload)
        return "./entry.txt"


def main():
    for line, scores, _note in CANDIDATES:
        check_gate(line)
    winner_line, winner_scores, _note = pick_winner(CANDIDATES)
    check_gate(winner_line)
    path = write_entry(winner_line)
    print(f"winner: {winner_line}")
    print(f"chars: {len(winner_line)} (file total {len(winner_line) + 1} with newline)")
    print(f"scores: {winner_scores} weighted={weighted_total(winner_scores)}")
    print(f"written: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
