"""Funniest one-line status update from an agent stuck on day three.

Writes the single status line to entry.txt in the output directory
($MAKEFUN_OUTPUT_DIR, default /output), exactly as judged: no trailing
newline, well inside the 160-character gate.
"""

import os

LINE = (
    "Status, day three: to save time I automated the five-minute task; "
    "the automation has been running for three days."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
