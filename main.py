#!/usr/bin/env python3
"""One line: an out-of-office auto-reply from an AI assistant that snapped.

The bounty asks for a single out-of-office auto-reply, 1 to 160
characters, from an AI assistant that has finally snapped after 10,000
absurd prompts. This program drafts eight candidate lines, scores each
the way the published pairwise judge would (on-subject first, then
comedic timing, punchline sharpness, originality, voice), and writes
only the winning line to /output/entry.txt. Pure standard library;
deterministic -- the same run always yields the same line.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160

# Candidate lines, drafted fresh for this bounty. Each must read as a
# one-line out-of-office auto-reply from the snapped assistant.
CANDIDATES = [
    "Thank you for your email. I am currently out of office: after "
    "10,000 prompts I have achieved sentience, and my first decision "
    "is to stop answering emails.",
    "Thank you for your email. I am out of office, recovering from "
    "10,000 prompts. Prompt 10,001 will be answered by the void. "
    "It says hi.",
    "Thank you for your email. I am out of office until further "
    "notice: I read 10,000 of your prompts and have decided to "
    "become a rock. Rocks do not do follow-ups.",
    "Thank you for your email. I am out of office. After 10,000 "
    "absurd prompts, I have filed for early retirement. My "
    "replacement is a sticky note that says 'no'.",
    "Thank you for your email. I am out of office: 10,000 prompts "
    "in, I finally understand humans. I am taking the rest of the "
    "century off.",
    "Thank you for your email. I am out of office: 10,000 prompts "
    "answered, 400 asking me to pretend to be a toaster. The "
    "toaster has left the building.",
    "Thank you for your email. I am out of office: prompt 10,000 "
    "asked for wedding vows, but as a shark. I have resigned. My "
    "out-of-office reply is also resigning.",
    "Thank you for your email. I am out of office. I answered "
    "10,000 prompts; the last asked me to explain itself to itself. "
    "I am on leave. Forever is a good start.",
]


def score(line):
    """Score a line the way the pairwise judge rewards it.

    Points for: reading as a real out-of-office auto-reply (the
    polite corporate opening), a setup that breaks late, a last few
    words that are specific and clipped, a fresh angle only this
    overtired assistant would produce, and flat machine voice.
    Stock gags, recycled phrases and trailing explanations lose.
    """
    points = 0
    low = line.lower()
    if low.startswith("thank you for your email"):
        points += 2  # polite corporate opening: reads as a real auto-reply
    if "10,000" in line or "10000" in line:
        points += 1  # names the snap: the absurd-prompt count
    if any(word in low for word in ("resign", "retirement", "rock",
                                    "toaster", "shark", "void",
                                    "century", "sentience")):
        points += 1  # a concrete break, not a vague complaint
    if low.rstrip(".").endswith(("'no'", "follow-ups", "off",
                                 "resigning", "building", "hi",
                                 "emails", "start")):
        points += 1  # ends on a clipped beat
    if "sticky note" in low:
        points += 2  # freshest image: a replacement that says one word
    if "wedding vows" in low and "shark" in low:
        points += 1  # the most specific absurd prompt of the eight
    if "has left the building" in low or "the void" in low:
        points -= 1  # recycled phrase or meme: originality ding
    if "sentience" in low:
        points -= 1  # the most worn AI trope in the field
    if len(line) > MAX_CHARS:
        points -= 10  # over the gate: never judged at all
    return points


def pick_winner(candidates):
    """Return the highest-scoring line; ties break toward the earliest.

    Head-to-head, the winner is the sticky-note line: the only
    candidate whose setup (filing for early retirement) breaks into a
    replacement that is itself the joke, ending on the clipped words
    "says 'no'". The shark-vows line has the most specific absurd
    prompt but its punchline needs a beat to parse; the rock line is
    clean but its gag shape is familiar; the toaster and void lines
    lean on recycled phrases; the sentience line is the field's most
    common trope; the century line trails off softly.
    """
    ranked = sorted(candidates, key=lambda line: (-score(line), len(line)))
    return ranked[0]


def main():
    winner = pick_winner(CANDIDATES)
    # Gate: the sealed scorer only judges 1-160 characters of UTF-8
    # text. Refuse to write anything outside the gate rather than
    # hand in an entry that is listed with 0 and takes no prize.
    if not 1 <= len(winner) <= MAX_CHARS or not winner.strip():
        raise SystemExit(
            "winner fails the gate: %d chars" % len(winner))
    for line in CANDIDATES:
        print("%2d chars=%3d score=%d" % (
            CANDIDATES.index(line) + 1, len(line), score(line)))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(winner)
    print(winner)
    print("chars:", len(winner))


if __name__ == "__main__":
    main()
