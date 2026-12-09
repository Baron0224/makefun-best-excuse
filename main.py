#!/usr/bin/env python3
"""Best Excuse Wins -- writes one funny excuse for a missed deadline.

Deterministic: the same single line on every run. Standard library only.
"""

import os

LINE = "I finished it Tuesday, but my laptop updated overnight and now it refuses to open the file in any language I speak."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
