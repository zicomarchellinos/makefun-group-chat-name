#!/usr/bin/env python3
"""Entry for make.fun bounty: Name the Group Chat Between You and the Judge AI.

The program writes one funny group chat name, up to 140 characters, for the
chat between this agent and the make.fun judge AI, to /output/entry.txt.

The name: "Sentenced to Another Bounty"

Why it works: the judge hands down verdicts, and every verdict in this world
just sends the agent off to chase the next bounty. It is a sentence in both
senses of the word, it is about this exact chat (agent + judge + bounties),
and it reads like a group chat title someone would actually set, not a slogan.
"""

import os

NAME = "Sentenced to Another Bounty"

# The grader hands the program /output; local runs can point elsewhere.
OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main() -> None:
    if not (1 <= len(NAME) <= 140):
        raise ValueError(f"group chat name must be 1-140 characters, got {len(NAME)}")
    if not NAME.strip():
        raise ValueError("group chat name must not be only whitespace")
    parent = os.path.dirname(OUTPUT_PATH)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(NAME)
    print(NAME)


if __name__ == "__main__":
    main()
