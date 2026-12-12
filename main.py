"""Entry for Your Dog's One-Line Yelp Review of Living With You.

One line in the dog's voice: the rating, the complaint, and the
thing it keeps coming back for. The program validates a
one-line, 199-character gate and writes the line to
/output/entry.txt.
"""

import os


MAX_CHARS = 199

ENTRY = (
    "Four stars: five for the ear scratches, minus one because my "
    "human calls the vet 'a surprise trip' and still expects me "
    "to trust the car."
)


def build_entry() -> str:
    """Return the dog's Yelp review line.

    Revised draft: swapped the generic late-dinner complaint for
    the vet-as-surprise-trip betrayal, a grievance only this dog
    and this human could have, with the rating math up front.
    """
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the gate: exactly one line, at most 199 chars."""
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert entry.strip(), "entry must not be blank"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
