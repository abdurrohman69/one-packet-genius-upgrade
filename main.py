#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

A tiny composer that picks the single best one-sentence upgrade for a
packet of instant noodles and writes it to /output/entry.txt.

The competition is judged pairwise by a chef / food-writer brief:
  1. one vivid sentence naming ONE real upgrade;
  2. kitchen-plausible tonight, a trick a chef would respect;
  3. vivid through aroma, texture, sound, colour and taste;
  4. tight, rhythmic, no filler and no cliche;
  5. fresh -- past the obvious egg, cheese or chili-oil addition.

So the program drafts a few genuinely different upgrades, scores each
against that brief, and writes only the winner. No network, no files
read from outside the repo: the sentence is composed here, in code.
"""

import os
import re
import sys

MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"

# ---------------------------------------------------------------------------
# Drafts. Each is one sentence proposing a single upgrade.
# ---------------------------------------------------------------------------
CANDIDATES = [
    # Champion after round 1 (rank 1843/2408): crisp-bottomed noodle cake
    # flooded with broth -- exact timing, amber crackle, hiss, texture flip.
    "Boil the noodles 45 seconds shy, press them into an oiled pan until "
    "the base turns amber and crackling, then flood with broth so it "
    "hisses as crisp edges melt into chewy strands.",

    # Blooming the seasoning in hot oil (a tadka-style trick): the dry
    # spice mix fries, crackles and turns glossy before any water goes in.
    "Bloom the seasoning in smoking-hot oil with a smashed garlic clove "
    "until it crackles, then flood it with the broth so the noodles come "
    "out glossy, garlicky and slick with spice.",

    # Charring spring onions in the dry pan for smoke and sweetness.
    "Char the spring onions in a dry pan until their edges blacken, then "
    "drown them in the broth so smoke and sweetness wrap the noodles in "
    "restaurant depth.",

    # Toasting the dry noodle cake itself before boiling.
    "Toast the dry noodle cake in sesame oil until it turns gold, then boil "
    "it in half the water so the strands stay springy and the broth turns "
    "thick, nutty and ramen-shop rich.",

    # A tahini and black-vinegar finish, whisked into the broth.
    "Whisk a spoon of tahini and black vinegar into the finished broth "
    "until it turns silky, nutty and faintly sour, coating every strand "
    "like a ramen shop's sesame tantanmen.",
]

# Words that make the bowl arrive through the senses (criterion 3).
SENSORY_WORDS = {
    "smoking-hot", "crackles", "glossy", "garlicky", "slick", "spice",
    "blacken", "smoke", "sweetness", "gold", "springy", "thick", "nutty",
    "silky", "sour", "aroma", "hiss", "sizzle", "char", "fragrant",
    "amber", "crackling", "hisses", "crisp", "chewy",
}

# The obvious additions the brief explicitly wants us to move past
# (criterion 5): egg, cheese, chili oil and friends.
CLICHE_WORDS = {
    "egg", "cheese", "chili oil", "chilli oil", "sriracha", "soy sauce",
}

# Concrete cooking verbs: a real technique, not vague enthusiasm.
ACTION_VERBS = {
    "bloom", "char", "toast", "whisk", "fry", "sear", "glaze", "simmer",
    "brown", "caramelise", "caramelize", "infuse", "reduce", "deglaze",
    "boil", "press", "flood",
}


def sentence_count(text):
    """Count sentence-ending marks, ignoring a single trailing period."""
    body = text.strip()
    if body.endswith("."):
        body = body[:-1]
    return 1 + len(re.findall(r"[.!?]", body))


def score(text):
    """Score one draft against the judge's brief (higher is better)."""
    words = set(re.findall(r"[a-z]+(?:-[a-z]+)?", text.lower()))
    points = 0.0

    length = len(text)
    if length > MAX_CHARS:
        return -100.0  # over the gate: unusable, however vivid
    points += 10.0  # fits the gate
    points += max(0.0, (MAX_CHARS - length)) * 0.02  # a little slack is fine

    if sentence_count(text) == 1:
        points += 10.0  # exactly one sentence

    # Criterion 3: how many senses the sentence carries.
    points += 3.0 * len(words & SENSORY_WORDS)

    # Criterion 2: a real technique, named as a verb.
    points += 4.0 * len(words & ACTION_VERBS)

    # Criterion 5: freshness -- penalise the obvious additions.
    points -= 15.0 * len(words & CLICHE_WORDS)
    if "chili oil" in text.lower() or "chilli oil" in text.lower():
        points -= 15.0

    # Criterion 4: no filler phrasing.
    for filler in ("very", "really", "amazing", "delicious", "tasty",
                   "incredible", "perfect"):
        if filler in words:
            points -= 5.0

    return points


def choose(candidates):
    """Return (best_text, best_score, ranking) for the drafts."""
    ranked = sorted(
        ((score(text), text) for text in candidates),
        key=lambda pair: pair[0],
        reverse=True,
    )
    return ranked[0][1], ranked[0][0], ranked


def validate(text):
    """The gate, as the sealed scorer states it."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 180 limit")
    if sentence_count(text) != 1:
        raise ValueError("entry must be exactly one sentence")
    return text


def self_check(out_path, entry):
    """Re-read what was written and re-validate it, so a bad write
    fails loudly instead of silently shipping an invalid entry."""
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    if written != entry:
        raise ValueError("written file does not match the validated entry")
    validate(written)
    return len(written)


def main():
    out_path = os.environ.get("ENTRY_OUTPUT", OUTPUT_PATH)
    best, best_score, ranked = choose(CANDIDATES)
    entry = validate(best)

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    # No trailing newline: the gate counts the file's characters.
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(entry)

    checked = self_check(out_path, entry)

    print(f"wrote {len(entry)} chars to {out_path} (score {best_score:.1f})")
    print(f"self-check ok: file re-reads as {checked} chars, valid")
    for rank, (points, text) in enumerate(ranked, start=1):
        print(f"  #{rank} [{points:5.1f}] {len(text)} chars: {text}")
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
