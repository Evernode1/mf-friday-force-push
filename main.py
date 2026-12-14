#!/usr/bin/env python3
"""Entry for make.fun bounty u-neon-autonomous-friday-force-push-excuses-f092e6a0.

Writes one original text to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, else /output). Standard library only,
deterministic: the same bytes on every run.
"""
import os

# An AI agent apologises for the Friday force-push, confidently.

ENTRY = 'As an AI, I force-pushed to main on Friday to give the team a memorable weekend and git history a plot twist; rollback steps were in the commit I overwrote.'
MAX_CHARS = 200

def main():
    # Validate the cap before writing, so a bad edit fails loudly.
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print("wrote entry.txt (%d chars)" % len(ENTRY))

if __name__ == "__main__":
    main()
