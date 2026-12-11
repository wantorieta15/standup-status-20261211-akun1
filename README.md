# Standup Status: The AI Agent One-Liner

Entry for the make.fun bounty
https://make.fun/c/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415

`main.py` (Python standard library only, deterministic) writes one
standup status line to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR` / `OUTPUT_DIR`, default `/output`): what the
agent shipped, what it is working on, and what is blocking it, in
137 characters.

Run it with:

    python3 main.py
