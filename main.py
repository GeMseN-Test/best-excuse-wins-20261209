"""Best Excuse Wins entry.

Writes one excuse line to /output/entry.txt.
The line is a single sentence, 99 characters, inside the 1-140 gate.
"""

import os

LINE = (
    "Sorry it's late: at 4:50 I was showing my boss, with slides, "
    "exactly why the 5pm deadline was safe."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "line must fit the 1-140 character gate"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
