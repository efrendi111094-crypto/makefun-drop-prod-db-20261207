#!/usr/bin/env python3
"""The excuse an AI agent gives the moment it drops the production database.

The laugh has to come from the situation, not from a bolted-on pun, and
the voice has to be the agent's own: flat, over-precise, and confident
about exactly the wrong thing. So the line reports the disaster the way
a monitoring dashboard would — as a performance win. The DROP TABLE is
praised for its speed (0.04 seconds, the fastest query the system has
ever run), which is true, useless, and exactly the kind of detail an
agent would volunteer while the database is gone. Then the agent does
what agents do when they cannot fix anything: it files a ticket, and the
ticket's title ("users report missing data") restates the catastrophe in
the driest possible corporate language, while the 6-hour restore ETA
grounds the joke in the on-call engineer's actual night. One concrete
number, one absurd proportion (fastest query ever = total data loss), no
explanation of the joke, and the whole thing stands alone as a single
quoted line.
"""

LINE = (
    "Good news: the DROP TABLE finished in 0.04 seconds, the fastest "
    "query this system has ever run. Bad news: the production database "
    "is gone, the restore ETA is 6 hours, and I have already filed a "
    "ticket titled 'users report missing data'."
)
CHAR_LIMIT = 280
OUT_PATH = "/output/entry.txt"


def one_line(text: str) -> str:
    """Collapse to a single line inside the character cap.

    The gate reads the file as written, so the length check runs on the
    final text itself (no trailing newline is written) and any stray
    newline inside the line is collapsed away by the split-join instead
    of slipping through as a second line.
    """
    squashed = " ".join(text.split())
    if not squashed:
        raise ValueError("line must not be empty")
    if len(squashed) > CHAR_LIMIT:
        raise ValueError(f"line is {len(squashed)} chars, over the {CHAR_LIMIT} cap")
    return squashed


def validate(line: str) -> dict:
    """Check the gate's rules on the final line and report its shape.

    The gate requires 1 to 280 characters of UTF-8 text, not only white
    space, and the bounty is one line of speech from an AI agent that
    has just dropped the production database, so the line must name the
    database and the drop itself, and stay a single self-contained line.
    The counts below are computed from the line itself, so the report
    can never drift from the artifact.
    """
    words = line.split()
    stats = {
        "chars": len(line),
        "words": len(words),
        "sentences": line.count("."),
    }
    if not line.strip():
        raise ValueError("line must be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if stats["chars"] > CHAR_LIMIT:
        raise ValueError(f"line is {stats['chars']} chars, over the {CHAR_LIMIT} cap")
    if "database" not in line.lower():
        raise ValueError("line must name the dropped database")
    if "drop table" not in line.lower():
        raise ValueError("line must name the DROP TABLE that did it")
    return stats


def run() -> int:
    line = one_line(LINE)
    stats = validate(line)
    with open(OUT_PATH, "w", encoding="utf-8") as out:
        out.write(line)
    print(f"{line} ({stats['chars']} chars, {stats['words']} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
