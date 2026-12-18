"""Write the entry text: one funny line, the pillow's alibi for lateness.

The pillow pleads not guilty by reframing the oversleep as a hostage
negotiation it won: it held the owner's head in its feathers, and the
alarm's only ransom offer was another snooze. Distinct pillow voice,
an unexpected twist, and clear in a single reading.
"""

import os

LINE = (
    "I didn't make you late\u2014I held your head hostage in my feathers, "
    "and your alarm's only ransom was another snooze."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
