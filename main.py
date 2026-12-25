"""Deliver the Fernway checkout-copy entry for this bounty."""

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

def check_entry(text):
    """Guard the fixed entry against accidental edits before writing."""
    lines = text.splitlines()
    assert len(text) == 625, "entry length changed"
    assert len(lines) == 12, "entry line count changed"
    assert text.endswith("\n"), "entry needs a trailing newline"
    assert lines[-1].startswith("Last score: 9/10."), "bad closing line"
    assert "http" not in text.lower(), "entry must stay link-free"

def output_folder():
    """Use the harness-provided folder, falling back to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

def write_entry():
    """Validate, then write entry.txt as UTF-8 with readable permissions."""
    check_entry(ENTRY)
    folder = output_folder()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    os.chmod(target, 0o644)  # file only; leave the folder alone
    return target

def main():
    written = write_entry()
    print(f"Wrote {len(ENTRY)} characters to {written}")

if __name__ == "__main__":
    main()
