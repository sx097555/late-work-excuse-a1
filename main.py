#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest — make.fun entry.

Writes the chosen one-line late-for-work excuse to /output/entry.txt.

Three candidates, compared in the judging order the bounty states:
1) really an excuse for being late, 2) how hard the twist lands,
3) sounds like something a person would actually say at the office
door, 4) how tightly it is written, 5) how far it strays from the
usual traffic / alarm clock / flat tyre material.

  A) "Sorry I'm late — my smart fridge locked my car keys inside
     itself until I agreed to buy oat milk." (97 chars)
     -> excuse: yes, keys held hostage; twist: negotiating with an
        appliance, strong but surreal; door-voice: a little too
        much like a stand-up bit; tight at 97 chars; far from the
        cliches. Runner-up.
  B) "Sorry I'm late — I got in the wrong Uber and spent 40 minutes
     convincing a stranger I wasn't his blind date." (108 chars)
     -> excuse: yes, with the lost time spelled out (40 minutes);
        twist: double — wrong car AND mistaken identity, and the
        awkward negotiation is the punchline; door-voice: the most
        natural, a real anecdote someone would actually tell their
        boss; tight at 108 chars; furthest from the cliches, no
        traffic, no alarm, no tyre anywhere. WINNER.
  C) "Sorry I'm late — the lift stopped on floor 13, and the only
     other passenger was a mime who refused to press any button."
     (119 chars)
     -> excuse: yes, stuck lift; twist: a mime refusing to press a
        button is visual, but the mime gag is a known trope;
        door-voice: plausible; tightness: 119 chars, right at the
        cap; cliche distance: fine, but "stuck in a lift" is a
        familiar late excuse. Third.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 I got in the wrong Uber and spent "
    "40 minutes convincing a stranger I wasn't his blind date."
)

MAX_CHARS = 120

# The brief's fifth criterion: stay far from the usual material.
# Guard it in code so a future edit cannot sneak a cliche back in.
CLICHE_WORDS = ("traffic", "alarm", "flat tyre", "flat tire", "traffic jam")


def validate(entry: str) -> None:
    """The bounty gate requires 1 to 120 characters of UTF-8 text."""
    assert "\n" not in entry, "entry must be a single line"
    assert entry == entry.strip(), "entry must not have leading/trailing space"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} chars (limit {MAX_CHARS})"
    lowered = entry.lower()
    for word in CLICHE_WORDS:
        assert word not in lowered, f"entry uses banned cliche: {word}"


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"entry written ({len(ENTRY)} chars, {len(ENTRY.split())} words): {ENTRY}")


if __name__ == "__main__":
    main()
