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


def main():
    text = ENTRY.strip()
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
