"""Print and save a New Year's Day out-of-office reply that renews itself."""

import sys
from pathlib import Path

entry = "Out for New Year's Day: Outlook asked, 'Repeat yearly?' and I clicked yes before reading the rest, so this absence now renews itself."
print(entry)

try:
    Path("/output/entry.txt").write_text(entry, encoding="utf-8")
except OSError as error:
    print(f"Could not write entry: {error}", file=sys.stderr)
