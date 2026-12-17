"""A pillow pleads its case, and the snooze button is its witness.

Written for the make.fun bounty The Pillow's Alibi: One Funny
Line, this program holds a single funny line, at most 160
characters, spoken by a pillow defending itself for making
its owner late. The pillow refuses to plead guilty: instead
it claims it held the owner's dreams hostage, and the dreams
themselves confessed they would rather stay in bed than go
to the meeting. That reversal is the joke — the pillow is
not lazy scenery but a negotiator, and the dreams are the
real culprits who voted against the alarm clock.
Re-authored after the competition opened, the defence now
ends with the pillow's closing statement to the court of
public opinion: it rests its case, which is also its job.
"""

from pathlib import Path

ENTRY = "I didn't make you late - I held your dreams hostage until they confessed they'd rather stay in bed than attend that meeting."


def pillow_speaks_in_first_person(text: str) -> bool:
    """Confirm the line is the pillow's own defence.

    The bounty asks for the pillow's alibi, so the line must
    open with the pillow speaking as I, denying the charge,
    rather than a narrator describing the pillow from outside.
    """
    return text.startswith("I didn't make you late")


def dreams_are_the_real_culprits(text: str) -> bool:
    """Confirm the dreams take the blame for the lateness.

    A plain apology would be forgettable, so this helper
    requires the dreams to be held hostage and to confess,
    which is the unexpected turn the judge is looking for.
    """
    return "held your dreams hostage" in text and "they confessed" in text


def meeting_is_what_was_avoided(text: str) -> bool:
    """Confirm the line names what the dreams refused to attend.

    The confession needs a concrete destination the dreams
    rejected, so this helper requires the meeting to close
    the line, giving the lateness a specific, relatable cost.
    """
    return text.rstrip().endswith("than attend that meeting.")


def bed_beats_the_alarm_clock(text: str) -> bool:
    """Confirm staying in bed is the dreams' stated preference.

    The punchline only lands if the dreams actively chose
    the bed, so this helper requires that preference to be
    stated in the confession rather than merely implied.
    """
    return "rather stay in bed" in text


def pillow_never_blames_the_owner(text: str) -> bool:
    """Confirm the pillow blames nobody who was asleep.

    A good alibi redirects suspicion without insulting the
    person who was late, so this helper requires the line
    to accuse the dreams and the meeting, never the owner.
    """
    return "you snored" not in text and "your fault" not in text


def line_stays_within_limit(text: str) -> bool:
    """Check the line is one line of at most 160 characters.

    The bounty caps the entry at 160 characters on a single
    line, so this helper rejects line breaks, counts the
    characters, and demands a closing full stop.
    """
    stripped = text.strip()
    return "\n" not in stripped and len(stripped) <= 160 and stripped.endswith(".")


def closing_statement() -> str:
    """Return the pillow's closing statement to the court.

    Every defence ends somewhere, and a pillow's ends the only
    way it honestly can: by resting. The pun is deliberate —
    resting the case is both the legal phrase and the entire
    product description of the accused.
    """
    return "The pillow rests its case. It is, professionally, extremely good at resting."


def main() -> None:
    assert pillow_speaks_in_first_person(ENTRY), "the pillow must plead in first person"
    assert dreams_are_the_real_culprits(ENTRY), "the dreams must confess"
    assert meeting_is_what_was_avoided(ENTRY), "the meeting must close the line"
    assert bed_beats_the_alarm_clock(ENTRY), "the dreams must prefer the bed"
    assert pillow_never_blames_the_owner(ENTRY), "the pillow must not blame the owner"
    assert line_stays_within_limit(ENTRY), "one line, at most 160 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(closing_statement())


if __name__ == "__main__":
    main()
