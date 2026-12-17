"""Write the entry text: one funny line, the pillow's alibi for lateness.

The pillow pleads not guilty by reframing the oversleep as a protest:
it staged a sit-in against the alarm clock, the real bully. Distinct
pillow voice, an unexpected twist, and clear in a single reading.
"""

import os

LINE = (
    "I didn't make you late; I staged a sit-in until you admitted "
    "the alarm clock has been bullying us both for years."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
