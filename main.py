"""One-line text from your cat at 3 A.M.

Brief order: (1) a cat's 3 A.M. text to its human, (2) funny
payoff, (3) human, like a real text not a meme, (4) original,
(5) dry and specific. Gate: 1-120 characters, one line.
"""

import os

LIMIT = 120

CANDIDATES = [
    "I have stared at the closed door for an hour. Open it "
    "so I can decide not to go through.",
    "wake up. hallway's empty, bowl's half full, and I "
    "have questions about both.",
    "the red dot is back on the wall. bring the chair, we "
    "finish this tonight.",
    "I knocked your water glass to the edge. It has not "
    "fallen. This is your final warning.",
    "feed me now, human, for I am the king of this house "
    "and the night is mine.",
]

# Cat-specific props and grievances (criterion 5).
CAT_DETAIL = ("door", "bowl", "red dot", "water glass",
              "hallway", "chair")
# Texting voice: lowercase starts, short bursts, commands
# issued to staff (criterion 3).
TEXT_VOICE = ("wake up", "open it", "bring the", "feed me")
STOCK = ("king of this house", "human slave", "meow",
         "i am the boss")


def score(line):
    low = line.lower()
    total = 0
    total += 4 * min(3, sum(d in low for d in CAT_DETAIL))
    total += 5 * min(1, sum(v in low for v in TEXT_VOICE))
    # The cat reversing itself in the final clause is the
    # oldest true cat joke there is; reward the reversal.
    tail = low.rstrip(".!?").rsplit(".", 1)[-1].strip()
    total += 8 if "not to" in tail or "both" in tail else 0
    total += 4 if line[0].islower() else 0
    # Contractions read as typed at 3 A.M., not composed.
    total += 2 * min(2, low.count("'s "))
    total += 4 if 70 <= len(line) <= 110 else 0
    total -= 15 * sum(s in low for s in STOCK)
    if len(line) + 1 > LIMIT:
        total -= 200
    return total


def pick():
    return sorted(CANDIDATES, key=lambda c: (-score(c), c))[0]


def main():
    line = pick()
    assert 1 <= len(line) + 1 <= LIMIT
    assert "\n" not in line
    payload = line + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8") as fh:
            fh.write(payload)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(payload)
    print(line)


if __name__ == "__main__":
    main()
