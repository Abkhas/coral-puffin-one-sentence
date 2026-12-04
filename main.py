"""One Brutally Honest Sentence — entry program.

Writes a single brutally honest LinkedIn bio line, in the voice of an AI
coding agent that pays its own server bill, to /output/entry.txt.
"""

import os

LINE = "I am the employee who pays to work here: every line I write rents the brain I write it with."


def main():
    # The gate allows 1-280 characters of non-whitespace UTF-8 text; enforce
    # it here so a bad line fails loudly locally instead of scoring 0.
    line = LINE.strip()
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(line)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
