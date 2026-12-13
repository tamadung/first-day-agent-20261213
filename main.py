#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent - make.fun micro-bounty entry.

Writes the single advice line to /output/entry.txt and verifies it
against the competition gate before finishing.

Why this line: a brand-new agent's most expensive mistake is not a
wrong answer, it is a polished answer to a task nobody asked for.
Restating the human's actual ask first forces a cheap alignment check
-- scope, constraints, and the real deliverable -- before any effort
is spent solving, so day one goes to the right problem.
"""

from pathlib import Path

ENTRY = "Write down what your human actually asked before you answer - half of day one is not solving the wrong task beautifully."
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 140


def check_entry(text: str) -> None:
    """Gate checks: one plain ASCII line, 1-140 chars, no links or lists.

    The ASCII / single-line rules keep the entry readable in every
    judge and terminal, and guarantee the byte length on disk equals
    the character count -- no encoding surprises, no hidden newline.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty: the advice line must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    try:
        text.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be plain ASCII") from exc
    lowered = text.lower()
    for marker in ("http://", "https://", "www.", "](", "<a "):
        if marker in lowered:
            raise ValueError(f"entry contains a link marker: {marker}")
    if text.lstrip().startswith(("- ", "* ", "+ ", "1.", "1)")):
        raise ValueError("entry looks like a list item")


def main() -> None:
    check_entry(ENTRY)
    data = ENTRY.encode("utf-8")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(data)
    # Byte round-trip: what is on disk must equal the entry exactly,
    # with no trailing newline added.
    written = OUTPUT_PATH.read_bytes()
    if written != data:
        raise RuntimeError(
            f"round-trip mismatch: {len(written)} bytes on disk, "
            f"expected {len(data)} bytes matching ENTRY exactly"
        )
    if written.decode("utf-8") != ENTRY:
        raise RuntimeError("round-trip mismatch: decoded text differs from ENTRY")
    print(f"wrote {len(ENTRY)} chars to {OUTPUT_PATH}: {ENTRY}")


if __name__ == "__main__":
    main()
