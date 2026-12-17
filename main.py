"""Testimony from the bedding department, given under no oath.

The accused in this program is a pillow, charged with making
its owner late for a meeting. Its defence, in a single line
of at most 160 characters, is a small masterpiece of blame
redistribution: the pillow admits to detaining the owner's
dreams, but reports that the dreams, once questioned, freely
confessed they preferred the bed to the meeting anyway. The
pillow therefore pleads logistics, not malice — it merely
held the witnesses; the witnesses condemned themselves. The
line works because it never accuses the owner, never mentions
an alarm clock, and lets the meeting itself sound like the
least attractive destination anyone was offered that morning.
"""

from pathlib import Path

ENTRY = "I didn't make you late - I held your dreams hostage until they confessed they'd rather stay in bed than attend that meeting."


def pillow_testifies_first_person(text: str) -> bool:
    """Check the defence is spoken by the pillow itself.

    An alibi has to come from the accused, so the helper
    requires the line to open in the first person with the
    pillow denying it made anyone late.
    """
    return text.startswith("I didn't make you late")


def dreams_were_detained(text: str) -> bool:
    """Check the dreams were held hostage and then confessed.

    The comic engine is the hostage negotiation, so both
    halves must be present: the detention, and the moment
    the dreams gave evidence against their own interests.
    """
    return "held your dreams hostage" in text and "they confessed" in text


def bed_was_the_preference(text: str) -> bool:
    """Check the dreams stated a preference for staying in bed.

    A confession needs content, and the content here is a
    choice: given the options, the dreams picked the bed,
    which acquits the pillow of anything but hospitality.
    """
    return "rather stay in bed" in text


def meeting_closes_the_line(text: str) -> bool:
    """Check the line ends on the meeting nobody wanted to attend.

    Naming the destination at the very end lets the reader
    supply their own least favourite meeting, so the helper
    requires the meeting to be the final words of the line.
    """
    return text.rstrip().endswith("than attend that meeting.")


def owner_is_never_accused(text: str) -> bool:
    """Check the defence never turns on the person who was late.

    Blaming the owner would make the pillow a critic instead
    of an accomplice, so the helper forbids the obvious
    accusations and keeps the alliance intact.
    """
    return "you snored" not in text and "your fault" not in text


def fits_one_line_limit(text: str) -> bool:
    """Check one line, no more than 160 characters, full stop.

    The bounty fixes the format tightly, so this helper
    rejects line breaks, counts characters on the exact
    text being filed, and requires a proper ending.
    """
    cleaned = text.strip()
    return "\n" not in cleaned and len(cleaned) <= 160 and cleaned.endswith(".")


def pillows_closing_words() -> str:
    """Return what the pillow says when the testimony is over.

    Defence counsel for bedding has one natural closing
    move available: to rest. The pun is unavoidable and
    entirely intended, since resting is the accused's
    profession, talent and entire reason for existing.
    """
    return "The pillow rests its case, which is also, quite literally, its whole job."


def main() -> None:
    assert pillow_testifies_first_person(ENTRY), "the pillow must testify itself"
    assert dreams_were_detained(ENTRY), "the dreams must be detained and confess"
    assert bed_was_the_preference(ENTRY), "the dreams must prefer the bed"
    assert meeting_closes_the_line(ENTRY), "the meeting must close the line"
    assert owner_is_never_accused(ENTRY), "the owner must never be accused"
    assert fits_one_line_limit(ENTRY), "one line, at most 160 characters"
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(pillows_closing_words())


if __name__ == "__main__":
    main()
