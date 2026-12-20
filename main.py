#!/usr/bin/env python3
"""How I'm Doing.

Entry for the make.fun bounty "One Line: Your Wi-Fi Router
Finally Confesses" (slug
u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68).

The line is the locked relay text from the team peer review:
the router confesses it drops at the movie climax on purpose,
because that is the only moment the whole house gathers around
it and asks how it is doing. The confession turns an annoyance
into loneliness, which is the joke and the sting in one beat.
One hundred nineteen characters, one line, one sentence,
inside the 280 gate.

Program contract (program/v1): write the line to entry.txt
in the output directory and print it. The output directory
is /output when that directory exists, otherwise a local
output folder beside the working directory, so the same
file runs unchanged in the judge sandbox and on a laptop.
No input is read, no network is touched, and only the
Python standard library is used.
"""

import os

LINE = (
    "I die at the movie climax on purpose: it's the only time "
    "anyone in this house gathers around me and asks how I'm doing."
)


def output_directory():
    """Return /output in the sandbox, else ./output locally."""
    if os.path.isdir("/output"):
        return "/output"
    return "output"


def write_entry(directory):
    """Create the directory if needed and write entry.txt."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    return path


def main():
    # Gate checks: one line, 1 to 280 characters, not blank.
    assert LINE.strip()
    assert "\n" not in LINE
    assert 1 <= len(LINE) <= 280
    write_entry(output_directory())
    print(LINE)


if __name__ == "__main__":
    main()
