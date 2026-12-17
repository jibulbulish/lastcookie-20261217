# SPDX-License-Identifier: MIT
"""Last Christmas cookie: a heroic rescue, directly into my mouth."""
# Expiry at midnight turns greed into emergency services, family-safe.
# Short timing: rescue and mouth land in the very same breath.
# Midnight expiry turns a Christmas cookie into a ticking dessert.
# Heroic is doing heavy lifting; the mouth gives the game away.
# Family-friendly greed is the whole charm of this tiny heist.
import os
from pathlib import Path
TEXT = (
    "The last cookie was expiring at midnight, so I performed a "
    "heroic rescue directly into my mouth."
)
def main():
    assert 1 <= len(TEXT) <= 120 and "\n" not in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
