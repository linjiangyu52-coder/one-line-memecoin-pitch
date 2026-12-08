"""One-Line Memecoin Pitch entry: $SOCK.

Writes the pitch (coin name + one straight-faced sentence) to
/output/entry.txt, the file the make.fun program/v1 harness grades,
then reads it back and checks it against the gate: UTF-8 text of
1 to 160 characters, a single line, not only whitespace.
Standard library only, no network, deterministic.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

PITCH = (
    "$SOCK \u2014 The only asset guaranteed to disappear in the dryer "
    "and reappear on the blockchain, with 100% of holders owning "
    "exactly one of each pair."
)


def verify(path: str, expected: str) -> None:
    """Read the entry back and check it against the competition gate."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    assert text == expected, "entry.txt does not match the pitch"
    assert 1 <= len(text) <= 160, f"length {len(text)} outside 1-160"
    assert text.strip(), "entry is only whitespace"
    assert "\n" not in text, "entry must be a single line"
    print(f"Verified: {len(text)} characters, single line, gate OK")


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(PITCH)
    print(f"Wrote {len(PITCH)} characters to {OUTPUT_PATH}")
    verify(OUTPUT_PATH, PITCH)


if __name__ == "__main__":
    main()
