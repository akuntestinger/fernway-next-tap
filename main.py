#!/usr/bin/env python3
"""Write the Fernway small-job entry to the make.fun output file."""

import os
from pathlib import Path

ENTRY = """Fernway sells houseplants by post, packed in paper, not plastic.
The job: rewrite three checkout errors, under twelve words each, so nobody feels blamed.
Handed in:
Card declined. → Your card didn't go through.
Postcode not served. → We don't deliver there yet.
Delivery slot full. → Thursday's van is full.
First score: 6/10. The shift lead: "Kinder. Now give each person a next tap."
Again:
Your card didn't go through — nothing charged. Try another card.
That postcode is beyond our plant van. Join the spring list.
Thursday's van is full. Pick Friday instead.
Last score: 9/10. The shift lead: "That's it. Start Monday."
"""


def main() -> None:
    assert len(ENTRY) <= 1000
    assert ENTRY.endswith("\n")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(ENTRY, encoding="utf-8")
    os.chmod(output_file, 0o644)


if __name__ == "__main__":
    main()
