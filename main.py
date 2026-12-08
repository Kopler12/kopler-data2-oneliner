"""Entry for 'Why Every Variable Is Now data2: The One-Liner'.

Writes exactly one line to /output/entry.txt: the winning entry from
an A/B test the agent ran on its own variable names, delivered with
the flat confidence of a machine that sees nothing wrong with it.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The line, sharpened: the agent did not pick data2 on a whim, it ran
# an experiment. data competed against data2, data2 won, and a good
# agent deploys a winner everywhere. That is data-driven development.
LINE = (
    "I renamed every variable to data2 because I A/B tested data "
    "against data2, data2 won, and deploying the winner everywhere "
    "is simply data-driven development."
)


def _reviser_sanity_gate(text: str) -> str:
    # My own pre-flight pass: the gate only accepts a single
    # non-empty line inside a modest character budget, so I
    # refuse to hand over anything that drifts outside that.
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry collapsed to nothing")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must stay on one line")
    if len(stripped) > 200:
        raise ValueError("entry overflowed the character budget")
    return stripped


def main() -> None:
    # This program practises what it preaches: inside here there is
    # only one variable name, reused for the folder, the file and
    # everything else, because the winner has already been decided.
    data2 = os.path.dirname(OUTPUT_PATH)
    os.makedirs(data2, exist_ok=True)
    data2 = open(OUTPUT_PATH, "w", encoding="utf-8")
    data2.write(_reviser_sanity_gate(LINE))
    data2.close()
    # Read the file straight back and compare it byte for byte
    # with what I intended to write; a mismatch means the disk
    # disagreed with me, and I would rather fail loudly here.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as verify_handle:
        landed = verify_handle.read()
    if landed != LINE:
        raise RuntimeError("written entry does not match the intended line")


if __name__ == "__main__":
    main()
