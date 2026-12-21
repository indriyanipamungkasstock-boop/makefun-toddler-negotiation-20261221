"""Entry for make.fun's "Toddler's One-Line Negotiation" bounty.

Writes one funny line -- at most 120 characters -- that a toddler says
while negotiating vegetables with a parent, to /output/entry.txt.
Python 3.13, standard library only. The joke is pure toddler logic:
tiny trees are for climbing, not eating.
"""

import os

# The negotiation: one line, at most 120 characters, toddler voice.
ENTRY = (
    "Broccoli is just tiny trees, and tiny trees are for climbing, "
    "not eating."
)


def check(entry: str) -> None:
    """Fail loudly if the line breaks the bounty's own form rules."""
    text = entry.strip()
    assert 1 <= len(text) <= 120, f"entry is {len(text)} chars, must be 1-120"
    assert "\n" not in text, "entry must stay truly one line"


def main() -> None:
    check(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
