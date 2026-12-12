#!/usr/bin/env python3
"""One honest line from a wallet the day after payday.

Writes the entry text to /output/entry.txt. Deterministic, no network,
standard library only.
"""
import hashlib
import os

LINE = (
    "I was fat on payday — $2,140 fat. Then rent, a cracked molar, "
    "and a 'quick' Steam sale left me guarding $6.13 and a loyalty "
    "card with one stamp."
)

# Pinned so a changed line fails loudly instead of entering silently.
EXPECTED_BYTES = 146
EXPECTED_SHA256 = "0a6171f2f395b2cfd4e326d9ac9cd3b5a77b91f4910a32f04f2eceda4af3beaf"


def main() -> None:
    data = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 200, "entry must be 1 to 200 characters"
    assert "\n" not in LINE, "entry must be one line"
    assert len(data) == EXPECTED_BYTES, "entry byte count changed"
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256, "entry text changed"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
