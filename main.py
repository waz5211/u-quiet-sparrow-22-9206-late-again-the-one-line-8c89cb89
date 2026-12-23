#!/usr/bin/env python3
"""Late Again: The One-Line Excuse Contest.

Writes ONE funny, sayable-out-loud excuse for being late (1-160 chars,
single line) to /output/entry.txt, falling back to ./output/entry.txt.

Candidates are drafted below and scored for: a fresh twist, relatable
morning/commute/boss material, crispness (shorter is punchier), and a
setup/payoff shape. The best-scoring line wins.
"""

import os

CANDIDATES = [
    # Improved draft: crisper setup, boss/management payoff, alarm anchor.
    "Sorry I'm late — my five alarms formed a union and negotiated a later start. Management caved.",
    "Sorry I'm late — my alarm ghosted me, my coffee betrayed me, and the bus left with someone else.",
    "My alarm went off, my coffee didn't, and the bus left like it owed me money.",
    "Sorry I'm late — my alarm and I are in a toxic relationship; it keeps ghosting me at 7 and texting at 7:40.",
    "My coffee hadn't kicked in, so I followed a stranger who looked like he knew where the office was. He did not.",
    "I was on time in my head. Unfortunately my body filed for an extension.",
    "The bus was late, then early, then emotionally unavailable — like all my exes, it left without me.",
    "I set five alarms. They formed a union and negotiated a later start.",
    "Sorry — I got stuck behind a man walking like he was buffering.",
    "My snooze button and I had a meeting about my lateness. It ran long.",
    "I left early, but my commute had other plans and a plot twist involving a closed bridge.",
]

RELATABLE = ("alarm", "coffee", "bus", "commute", "snooze", "morning", "boss", "office", "management")
TWIST_WORDS = ("union", "ghosted", "ghosting", "buffering", "extension", "plot twist",
               "emotionally unavailable", "betrayed", "caved", "owed me money")


def score(line: str) -> float:
    """Higher is funnier/crisper for a spoken one-liner."""
    s = 0.0
    low = line.lower()
    # Relatable anchors
    s += 2.0 * sum(1 for w in RELATABLE if w in low)
    # Fresh twist
    s += 3.0 * sum(1 for w in TWIST_WORDS if w in low)
    # Setup / payoff punctuation
    if "—" in line or ";" in line or "." in line[:-1]:
        s += 2.0
    # Crispness: sweet spot 65-105 chars; every extra word must earn its place.
    n = len(line)
    if 65 <= n <= 105:
        s += 4.0
    elif n < 65:
        s += 2.0
    else:
        s -= (n - 105) / 10.0
    # Punchline landing: a short final sentence hits harder out loud.
    tail = line.rstrip(".!?").rsplit(". ", 1)[-1]
    if 2 <= len(tail.split()) <= 4:
        s += 2.5
    # Sayable out loud: penalise awkward clusters
    if "  " in line or line.count(",") > 3:
        s -= 2.0
    return s


def choose() -> str:
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    for line in ranked:
        clean = " ".join(line.split())
        if 1 <= len(clean) <= 160 and "\n" not in clean:
            return clean
    raise ValueError("no valid candidate")


def main() -> None:
    line = choose()
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    for path in ("/output/entry.txt", "./output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(line + "\n")
            print(f"{line} ({len(line)} chars) -> {path}")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
