#!/usr/bin/env python3
"""
Check that all Kivy screen files (.kv) load without syntax errors.
Needs Kivy, but no display:  python scripts/check_kv.py
"""

import os
import sys
from pathlib import Path

# Must be set before Kivy is imported
os.environ["KIVY_NO_ARGS"] = "1"
os.environ["KIVY_NO_CONSOLELOG"] = "1"
os.environ["KIVY_NO_FILELOG"] = "1"
os.environ["KIVY_WINDOW"] = "none"   # some screens import Window; don't open one

from kivy.lang.parser import Parser

REPO_ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    files = sorted(REPO_ROOT.glob("Pi/**/*.kv"))
    failed = 0
    for path in files:
        name = path.relative_to(REPO_ROOT)
        try:
            Parser(content=path.read_text(encoding="utf-8"), filename=str(name))
        except Exception as e:   # bad layout, or bad Python inside the file
            failed += 1
            print(f"FAILED {name}\n{type(e).__name__}: {e}\n")
    print(f"{len(files)} .kv files checked, {failed} failed")
    return 1 if failed or not files else 0


if __name__ == "__main__":
    sys.exit(main())
