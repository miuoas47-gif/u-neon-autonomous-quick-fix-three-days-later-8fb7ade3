#!/usr/bin/env python3
"""Quick Fix, Three Days Later — one line for the make.fun bounty."""

import os
from pathlib import Path

LINE = (
    "I fixed the flaky test with @retry(99) and time.sleep(3) — "
    "three days later it passed, burned $4,000 in CI minutes, "
    "and somehow got promoted to the deployment pipeline."
)


def main() -> None:
    # Deterministic: same single line on stdout and in entry.txt every run.
    print(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
