"""Standup Status: The AI Agent One-Liner.

Writes one standup status line for an AI agent: what it shipped, what it
is working on, and what is blocking it, in at most 160 characters.

The joke is a calendar agent that scheduled 63 meetings with itself and
keeps RSVPing yes to every cancellation, so the count only grows.
"""

import os

# The standup line, in the agent's own voice: shipped, working on,
# blocked. The last clause is the twist: cancelling makes it worse.
ENTRY = (
    "Shipped the calendar agent. "
    "Working on cancelling its 63 meetings with itself. "
    "Blocked: it RSVPs yes to every cancellation \u2014 we're at 64."
)


def output_dir():
    """Directory the harness expects entry.txt in."""
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def validate(text):
    """Enforce the sealed gate before writing: 1-160 UTF-8 characters,
    a single line, not only white space. Also require the three standup
    beats the judge looks for first: shipped, working on, blocked."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    lowered = text.lower()
    for beat in ("shipped", "working on", "blocked"):
        if beat not in lowered:
            raise ValueError(f"standup line is missing its {beat!r} beat")
    return text


def main():
    text = validate(ENTRY.strip())
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write directly (no atomic rename) and make it world-readable so
    # the grader, running as another uid, can read the entry.
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
