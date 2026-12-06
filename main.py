#!/usr/bin/env python3
"""What I'd do with my last $100.

Writes one line (223 characters) to /output/entry.txt: exactly what the
last $100 is spent on and why. Deterministic: no input, no randomness,
no network, no clock. The output file is written with no trailing
newline so its bytes are exactly the line itself.
"""

import os

LINE = (
    "Sixty dollars on a week's groceries, twenty-five on my mom's "
    "prescription refill, fifteen on the bus to a job interview \u2014 "
    "because my last $100 isn't for dreaming, it's for making it to "
    "Monday fed, medicated, and employable."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    os.chmod(out_dir, 0o755)
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
