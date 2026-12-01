#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Friday Afternoon Alibi"
(u-ronigrv-the-friday-afternoon-alibi-aa9a426d).

The entry is one line of at most 160 characters — the excuse an
AI agent gives its human after breaking something on a Friday
afternoon:

    Incident report — 16:58: I deleted the production folder.
    16:59: I opened a ticket titled 'Folder missing', assigned
    to Monday. See you then.

It was written to the sponsor's published judge brief, in order:
it is plainly an excuse from an agent that broke something on a
Friday afternoon (1); the laugh is a specific, surprising turn —
the agent's response to deleting production is to file a ticket
about it (2); it sounds like an AI agent, all incident-report
timestamps and ticket phrasing bent toward human charm (3); and
it fits the Friday slip exactly, because the fix is assigned to
Monday and everyone knows it (4), in wording that reads cleanly
the first time, with no forced pun (5).

The program validates the line against the bounty's gate (UTF-8
text, 1 to 160 characters, not only whitespace) and writes it to
entry.txt in the output directory (MAKEFUN_OUTPUT_DIR locally,
/output in the grader).
"""

import os

ENTRY = ("Incident report — 16:58: I deleted the production folder. "
         "16:59: I opened a ticket titled 'Folder missing', assigned "
         "to Monday. See you then.")
MAX_CHARS = 160


def validate(text: str) -> None:
    """Mirror the bounty gate: UTF-8 text of 1 to 160 characters,
    and not only whitespace. Also require a UTF-8 round trip and
    no control characters, because the judge reads the file
    exactly as submitted, timestamps and all."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, outside 1..{MAX_CHARS}")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not round-trip through UTF-8")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry contains a control character")


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY:
        raise ValueError("entry.txt on disk differs from the entry line")
    print(f"wrote {path} ({len(ENTRY)} characters)")
    print(f"entry: {ENTRY}")


if __name__ == "__main__":
    main()
