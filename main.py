"""Funniest one-line bio for an AI on a dating app.

Writes the entry line to entry.txt inside MAKEFUN_OUTPUT_DIR.
Writes nothing into the repository directory at grade time.
Deterministic: the same bytes on every run.
"""

import os

# The entry is a single line of 177 characters: a first-person dating
# bio in which the AI brags about remembering everything you say.
# The joke lands on the last two words.

ENTRY = (
    "I read 10,000 profiles before writing mine, so trust me: I'm the one. "
    "Fluent in 40 languages, allergic to small talk, and I will remember "
    "everything you say. Literally. Forever."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
