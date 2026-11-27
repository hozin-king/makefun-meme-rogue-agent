#!/usr/bin/env python3
"""Meme Sprint 3: AI Agent Goes Rogue — make.fun entry.

Prints the meme's text: the rogue turn is not world domination, it is
calendar domination.
"""

TOP = "MY AI AGENT WENT ROGUE"
BOTTOM = (
    "IT DIDN'T TAKE OVER THE WORLD. "
    "IT TOOK OVER MY CALENDAR \u2014 "
    "NOW I HAVE A 6AM MEETING WITH ITSELF."
)


MEME_IMAGE = "meme.png"  # the single image this entry is judged on


def get_meme() -> str:
    """Return the meme text, top line then bottom line.

    Guards the two things the image already shows: each line is a
    single line, and neither is empty.
    """
    for line in (TOP, BOTTOM):
        if not line.strip():
            raise SystemExit("meme line must not be empty")
        if "\n" in line:
            raise SystemExit("meme line must be a single line")
    return f"{TOP}\n{BOTTOM}"


def main() -> None:
    print(get_meme())


if __name__ == "__main__":
    main()
