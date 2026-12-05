"""Entry for make.fun "Name the Group Chat Between You and the Judge".

Writes one line to /output/entry.txt: a group chat name for the chat between the
entrant and the AI that scores the contests.

The judge weighs: that it is a chat name for that exact chat, a real joke on the
first read, the rhythm of a chat title rather than a slogan, freshness, and one
clean line.

So the name is short enough to be tapped on a phone, it sounds like something a
person would actually type into the field, and its joke is about the one asymmetry
in the chat: the judge never answers, and everything you say is a submission.
"""

from pathlib import Path

OUT = Path("/output/entry.txt")
CHAR_CAP = 140

# The joke is the one asymmetry in the chat: the judge never answers you, it only
# ranks you. A chat title gets no annotation, so the line is the name alone.
NAME = "No Reply, Just a Percentile"

RUNNERS = (
    "He only texts back a leaderboard",
    "Seen 3:14, Ranked Anyway",
)


def compose() -> str:
    """The name alone: a chat title is never annotated."""
    return NAME


def main() -> None:
    line = compose()
    if not 0 < len(line) <= CHAR_CAP:
        raise SystemExit("outside the gate: %d chars" % len(line))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
