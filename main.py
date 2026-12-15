"""Missed the 9 AM Call? Best One-Line Excuse Wins entry (make.fun).

Writes one excuse line (116 of the allowed 120 characters) to
/output/entry.txt. Deterministic: no network, no model calls,
no randomness, no clock.
"""

import os

# The joke: punctual and prepared, just in yesterday's meeting link.
# No alarm clock, no traffic, no oversleeping -- the modern missed call.
LINE = (
    "Sorry I missed the 9 AM call: I joined yesterday's link, "
    "gave a flawless update to nobody, and only noticed at 9:14."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120
    assert LINE.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
