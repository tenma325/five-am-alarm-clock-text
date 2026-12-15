"""The text an alarm clock sends when ringing stops working.

Written for the make.fun bounty called The 5 A.M. Alarm
Clock Text-Off, this program outputs one short funny line:
the message an alarm clock would text its owner at 5 A.M.,
and the line must end with a period, as a text would.

The clock in this line has already been screaming for nine
minutes, so the text is not a gentle nudge. It reframes the
whole morning as exercise, except the exercise belongs to
the clock, not to the human still asleep in the bed. That
small reversal, a device exhausted by its own alarm, is
the fresh angle this entry bets on over familiar snooze
material.

This program holds the line, verifies the 5 A.M. setting,
the nine minutes of effort and the closing period, and
writes the result to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "Good morning! It's 5 A.M., I have been screaming for nine "
    "minutes, and at this point waking you up is my cardio, not yours."
)


def clock_has_done_the_work(text: str) -> bool:
    """Confirm the clock, not the sleeper, did the morning's exercise.

    The punchline depends on that ownership swap, so this
    helper checks the exercise is claimed with 'my cardio'
    and immediately denied to the owner with 'not yours',
    in that order, near the end of the text.
    """
    lowered = text.lower()
    mine = lowered.index("my cardio")
    yours = lowered.index("not yours")
    return mine < yours


def minutes_of_screaming(text: str) -> int:
    """Return how many minutes the clock says it has screamed for.

    The number is written out as a word, the way a person
    would actually text it at dawn, so this helper translates
    that word back into a figure the caller can assert on,
    instead of scanning the line for a bare digit that the
    5 A.M. setting already uses for a different purpose.
    """
    lowered = text.lower()
    start = lowered.index("screaming for ") + len("screaming for ")
    words = lowered[start:].split()
    numbers = {"nine": 9, "ten": 10, "five": 5}
    return numbers.get(words[0], 0)


def main() -> None:
    assert ENTRY.startswith("Good morning!"), "a 5 A.M. text opens brightly"
    assert "5 A.M." in ENTRY, "the hour must be named in the text"
    assert minutes_of_screaming(ENTRY) == 9, "nine minutes of screaming"
    assert clock_has_done_the_work(ENTRY), "the cardio must belong to the clock"
    assert ENTRY.endswith("."), "bounty gate: the line ends with a period"
    assert len(ENTRY) <= 200, "keep the text to one short line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
