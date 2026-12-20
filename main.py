"""Funniest One-Line Alarm Clock Review entry.

Why this line works:
- It reads instantly as a product review: five stars up front.
- The first half is specific to this alarm clock's violence, not
  mornings in general, and "check my pulse" escalates it physically.
- The snooze button becomes a dealer's free sample, so the punchline
  ("first nine minutes free") lands last and reframes snoozing as a
  habit the clock is deliberately hooking you on.
"""

import os

ENTRY = (
    "★★★★★ Wakes me so violently I check my pulse, then offers "
    "snooze like a dealer: first nine minutes free."
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1 to 140 characters, not only
    # whitespace. Fail loudly here rather than write an invalid file.
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip(), "entry must not be blank or whitespace-only"
    assert ENTRY == ENTRY.strip(), "entry must not have edge whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
