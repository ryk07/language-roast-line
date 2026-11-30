#!/usr/bin/env python3
"""One-Line Language Roast entry.

Writes a single original roast line (at most 160 characters) to
/output/entry.txt, as the competition requires. Standard library only;
the output path is the absolute path the rules name, so the program
does not depend on the working directory it is run from.
"""

import os

ROAST = (
    "COBOL is 65 years old, still runs your bank, and will outlive "
    "every language that mocked it \u2014 out of pure spite."
)


def main():
    # The gate allows 1-160 characters, a single line, not only whitespace.
    assert 1 <= len(ROAST) <= 160, "roast line must be 1-160 characters"
    assert "\n" not in ROAST and ROAST.strip(), "roast must be one non-blank line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
