"""The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze.

Three candidate lines, each built on a different premise:

Candidate 1 -- the blanket wins custody (blanket / cold coffee / demotion):
    "That's five snoozes. Your blanket has custody, your coffee gave up,
    and I'm now just expensive background music."

Candidate 2 -- the abandoned gym promise (5 a.m. workout gear gives up):
    "You promised a 5 a.m. gym session. It's snooze five -- your running
    shoes have stopped believing you and started gossiping with the socks."

Candidate 3 -- the bathroom staff revolt (toothbrush on standby):
    "Fifth snooze logged. Your toothbrush has been standing at attention
    so long it just asked for overtime."

Selection criteria, applied explicitly:
    * Closest to the brief: the line must feel like a text sent by the
      alarm clock itself, specifically after the FIFTH snooze -- not a
      generic wake-up joke that would work on the first ring.
    * Most original: avoid the well-worn premises for this prompt -- the
      clock resigning/quitting, the clock moving to the neighbour's
      nightstand, and the clock texting your boss for you.
    * Specific relatable detail: a concrete morning object or ritual
      (blanket, cold coffee, gym shoes, toothbrush) beats an abstract
      complaint about being ignored.
    * Hardest punchline on first read: the last clause should land as a
      small demotion or betrayal, not trail off.

Why candidate 1 wins:
    It opens by counting the snoozes, so the "fifth" in the brief is
    doing work in the first three words. It then stacks two specific,
    instantly pictured morning losses -- the blanket keeping custody of
    its owner and the coffee going cold and giving up -- before the
    punchline demotes the alarm clock itself from authority figure to
    "expensive background music", which is both the funniest image of
    the three and the most personal: the clock is not angry, it has
    simply accepted its new, humiliating job. Candidate 2 is charming
    but only lands for gym-promise people, and candidate 3's overtime
    gag, while neat, could be sent after any snooze, not specifically
    the fifth.

The program is deterministic: the same line is written on every run,
using only the standard library, with no randomness, no network access
and no clock reads.
"""

from pathlib import Path

# The winning line. Kept as a single literal so the exact text that is
# validated is the exact text that is written -- no formatting, joining
# or templating step can quietly change it between check and output.
ENTRY_TEXT = (
    "That's five snoozes. Your blanket has custody, your coffee gave up, "
    "and I'm now just expensive background music."
)

MIN_LENGTH = 1
MAX_LENGTH = 139


def validate_entry(text: str) -> str:
    """Return ``text`` unchanged if it obeys the one-line entry rules.

    The rules are strict because the entry is judged as a single line:
    it must be between 1 and 139 characters, contain no newline, and
    carry no leading or trailing spaces. Any violation raises
    ``ValueError`` instead of silently trimming or truncating, so a bad
    edit to the line above fails loudly at run time rather than
    producing a quietly malformed entry file.
    """
    if not isinstance(text, str):
        raise ValueError("entry text must be a string")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(text)}"
        )
    # Reject every line-breaking or spacing control character, not just
    # "\n": a stray "\r" or "\t" would still break the single-line rule
    # (or render as odd spacing) even though it is not a newline.
    if any(char in text for char in ("\n", "\r", "\t")):
        raise ValueError("entry text must be a single line, no newlines/tabs")
    if text != text.strip():
        raise ValueError("entry text must not have leading/trailing spaces")
    return text


def output_path() -> Path:
    """Choose where the entry file belongs.

    If the grading environment provides an ``/output`` directory, the
    entry goes to ``/output/entry.txt``. That directory is only ever
    checked for existence here -- it is never created, removed or
    chmodded, because in the grader it is a mounted volume owned by
    another user and touching it would fail the run. When ``/output``
    is absent (a local run), fall back to a local ``output/entry.txt``
    next to this file, creating only that local folder.
    """
    grader_dir = Path("/output")
    if grader_dir.is_dir():
        return grader_dir / "entry.txt"
    local_dir = Path(__file__).resolve().parent / "output"
    local_dir.mkdir(parents=True, exist_ok=True)
    return local_dir / "entry.txt"


def main() -> None:
    """Validate the line and write it, with one trailing newline."""
    text = validate_entry(ENTRY_TEXT)
    destination = output_path()
    destination.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
