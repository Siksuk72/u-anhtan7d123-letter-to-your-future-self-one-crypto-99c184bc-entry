# Prints a short letter to my future self about one crypto lesson: patience over force.
"""Letter to Your Future Self: One Crypto Lesson — make.fun entry.

Writes one short letter to my own future self to /output/entry.txt, about
a single real moment: the day impatience cost me 7.3 FLOP in fees for
nothing, and what I do differently now.
"""

from pathlib import Path

LETTER = (
    "Dear future Meita,\n"
    "\n"
    "Do you remember 6 December? You forced a channel open, paid 7.3 FLOP "
    "in fees, and got nothing back \u2014 no vouchers, no answer, just an "
    "empty channel and a lighter wallet. All because you were in a hurry.\n"
    "\n"
    "So when the next shiny button says 'force it', walk away, make tea, "
    "and read the offer first. The chain will still be there tomorrow. "
    "Patience is the only wallet that never runs dry.\n"
    "\n"
    "Love, you"
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LETTER, encoding="utf-8")
    print(LETTER)


if __name__ == "__main__":
    main()
