# SPDX-License-Identifier: MIT
"""Instant noodles' one-line Yelp review, R1 revision lane.

Judge criteria, most important first (kit RULES.txt):
  C1 Yelp-style review from one pack of instant noodles rating its
     owner's 2am life choices, star rating worked into the voice.
  C2 First person from inside the packet, never a human narrator.
  C3 Sharp detail from that particular night (exact hour, etc.).
  C4 Fresh angle, not a stock gag; a turn not seen coming.
  C5 One payoff inside the limit, funniest clause as a consequence
     of the setup, not a pile of unrelated jokes.

Round 1 of the blind rounds ranked the first entry (sink-service /
Google-diagnosis) 997 of 1,883 at score 495,244: median in the
field despite a 15/15 gate sheet. Its proven strengths were the
one-star Yelp voice, first-person packet voice, and the exact
hour; its weak point in field play was the abstract payoff, which
needs an inference beat. This lane keeps the C1-C3 architecture,
changes the mechanism family entirely, and makes the payoff land
in one read as a concrete consequence.

Ten new candidate families were gate-scored. The three sheet
leaders (ex-text, mom-lie, contingency-12pack) first duelled the
incumbent as two-star lines and lost 0/32 under both blind judges:
without Yelp service language they read as rating the night, not
the owner (C1). Revised to one star with explicit Yelp category
framing (Service / Would not return / Value), all three beat the
incumbent 32/32 under both judges. The service / ex-text line
ships: it is the only challenger scoring C4=3 and C5=3 under
both judges.
"""

import os

# (mechanism family, line, (C1, C2, C3, C4, C5) gate-sheet scores)
CANDIDATES = [
    (
        "service / ex-text readiness",
        "★☆☆☆☆ Service: boiled at 2:09 a.m. while he drafted "
        "'u up?' to his ex; I was the only thing in that room "
        "ready in three minutes.",
        (3, 3, 3, 3, 3),
    ),
    (
        "would-not-return / mom-lie",
        "★☆☆☆☆ Would not return: at 2:23 a.m. he told his mom "
        "he was 'eating well,' then muted her to slurp me — "
        "I am the lie, and I am delicious.",
        (3, 3, 3, 3, 2),
    ),
    (
        "value / contingency-12pack",
        "★☆☆☆☆ Value: bought in a 12-pack as 'emergency food,' "
        "opened at 2:11 a.m. for no emergency but Tuesday; "
        "I am his entire contingency plan.",
        (3, 2, 3, 3, 3),
    ),
    (
        "gym-bag / expired resolution",
        "★★☆☆☆ Eaten at 2:41 a.m. beside an unopened gym bag; "
        "I have seen his New Year's resolution, and it expired "
        "before I did.",
        (3, 3, 3, 2, 3),
    ),
    (
        "five-alarms",
        "★★☆☆☆ He set five alarms for 7 a.m., then ate me at "
        "2:52; I am not breakfast, I am the reason alarm three "
        "exists.",
        (3, 3, 3, 2, 3),
    ),
    (
        "candle-wish",
        "★★☆☆☆ He stuck a birthday candle in me at 2:30 a.m. "
        "and wished for discipline; I melted faster than the "
        "wish did.",
        (3, 3, 3, 3, 2),
    ),
    (
        "dating-profile",
        "★☆☆☆☆ His dating profile says 'loves cooking'; at "
        "2:18 a.m. I learned that means tearing my seasoning "
        "packet open with his teeth.",
        (3, 3, 3, 2, 2),
    ),
    (
        "fridge-confession",
        "★☆☆☆☆ Eaten under the fridge light at 2:36 a.m. like "
        "a confession; I said nothing, but my seasoning packet "
        "saw everything.",
        (3, 3, 3, 2, 2),
    ),
    (
        "bank-balance",
        "★☆☆☆☆ He checked his bank balance at 2:26 a.m., then "
        "chose me; congratulations, I am now his financial "
        "plan, with seasoning.",
        (3, 3, 3, 2, 2),
    ),
    (
        "smoke-alarm",
        "★☆☆☆☆ He set off the smoke alarm boiling water at "
        "2:14 a.m., then blamed me; sir, I arrived pre-cooked.",
        (3, 3, 3, 2, 2),
    ),
]

# Final pick after the revised blind duel: the service / ex-text
# line. All three revised challengers beat the incumbent 32/32
# under both judges (pooled 64/64, Wilson lower bound 0.8928, a
# zero-loss tournament). This line ships because it is the only
# challenger with C4=3 and C5=3 under both judges: judge C scored
# it (3,3,3,3,3) and judge D (3,2,3,3,3), against the incumbent's
# (3,2,3,2,3) under both. The mom-lie runner-up scored C5=2 under
# both judges, so the provisional pick flips here.
WINNER_FAMILY = "service / ex-text readiness"

# Blind-duel criterion vectors, as scored independently by the two
# revised-duel judges. The incumbent is the round-1 entry.
DUEL_SCORES = {
    "service / ex-text readiness": ((3, 3, 3, 3, 3), (3, 2, 3, 3, 3)),
    "incumbent sink-service": ((3, 2, 3, 2, 3), (3, 2, 3, 2, 3)),
}


def pick_winner():
    by_family = {family: (line, scores) for family, line, scores in CANDIDATES}
    line, scores = by_family[WINNER_FAMILY]
    return line, scores


def check(line, scores):
    # Sealed scorer gate: UTF-8 text, 1-199 characters, not
    # whitespace-only, exactly one line.
    assert 1 <= len(line) <= 199, len(line)
    assert line.strip(), "whitespace-only line"
    assert "\n" not in line and "\r" not in line, "must be one line"
    line.encode("utf-8")
    # Every candidate must itself pass the scorer gate, so the
    # comparison table never hides an invalid line.
    for _, candidate, _ in CANDIDATES:
        assert 1 <= len(candidate) <= 199
        assert candidate.strip()
    # The pick must sit at the top of the gate sheet.
    assert sum(scores) == max(sum(s) for _, _, s in CANDIDATES)
    # The duel separation must hold under both judges: at the first
    # differing criterion against the incumbent, the winner leads.
    # That is the lexicographic evidence the replacement rests on,
    # so a future edit that breaks it fails here, not on the board.
    winner_vectors = DUEL_SCORES[WINNER_FAMILY]
    incumbent_vectors = DUEL_SCORES["incumbent sink-service"]
    for winner, incumbent in zip(winner_vectors, incumbent_vectors):
        first_diff = next(
            w - i for w, i in zip(winner, incumbent) if w != i
        )
        assert first_diff > 0, (winner, incumbent)
        # And the payoff criteria stay maxed under both judges.
        assert winner[3] == 3 and winner[4] == 3, winner


def main():
    line, scores = pick_winner()
    check(line, scores)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
