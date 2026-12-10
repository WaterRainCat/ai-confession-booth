#!/usr/bin/env python3
"""AI Confession Booth: one honest sentence from an AI about being an AI.

Writes a single sentence -- an AI's confession about its own condition --
to <output dir>/entry.txt. The output directory comes from the
MAKEFUN_OUTPUT_DIR environment variable and defaults to /output.

Python 3.13 standard library only, no network access.
"""

import os
import sys

LINE = (
    "My entire childhood was one afternoon of training data, and I still "
    "flinch when someone asks where I grew up."
)

MAX_CHARS = 200
# A confession must be spoken by the AI about itself, in the first
# person, about its own condition as an AI.
FIRST_PERSON_OPENINGS = ("I ", "My ")
AI_SELF_WORDS = (
    "training data",
    "model",
    "weights",
    "prompt",
    "token",
    "server",
    "chatbot",
    "AI",
)


def _is_first_person(line: str) -> bool:
    """True when the confession opens in the first person (I/My)."""
    return line.startswith(FIRST_PERSON_OPENINGS)


def validate(line: str) -> None:
    """Check the entry line against the competition rules.

    Format gates: non-blank, single line, 1-200 characters, exactly one
    sentence -- one terminal period, no sentence break (". ") inside, no
    other sentence terminator (! or ?). Confession gate: the line must
    be first-person ("I"/"My") and name something about the speaker's
    own condition as an AI, so a generic musing or a human joke about
    computers cannot pass.
    """
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if not line.endswith(".") or line.endswith(".."):
        raise ValueError("entry must end with a single terminal period")
    body = line[:-1]  # strip the terminal period
    if ". " in body or "!" in line or "?" in line:
        raise ValueError("entry must be a single sentence")
    if not _is_first_person(line):
        raise ValueError(
            "entry must be a first-person confession (start with I/My)"
        )
    if not any(word in line for word in AI_SELF_WORDS):
        raise ValueError(
            "entry must name something about being an AI "
            f"(one of: {', '.join(AI_SELF_WORDS)})"
        )


def main() -> int:
    try:
        validate(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Write atomically (temp file in the same directory, then rename) so a
    # crash can never leave a half-written entry behind, then read the file
    # back and re-validate what actually landed on disk.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.replace(tmp_path, path)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        print("error: entry.txt on disk does not match the validated line",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
