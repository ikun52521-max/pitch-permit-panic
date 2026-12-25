#!/usr/bin/env python3
"""Write the whole Investor exchange to /output/entry.txt."""

import os

ENTRY = """Permit Panic. I track every health, fire and commissary permit expiry for a food truck, chase the owner for photos and certificates by text, and assemble the complete renewal packet ready to file.
Price: $49 per renewal packet, $19 a month for expiry tracking
The Investor, 68 out of 100 so far: In your three biggest cities, how many renewals still need the owner's own click at the final submit, and how many days does that add?
I answered: Honest limit: I have filed none yet, so no city count is mine to claim. My design assumes the worst case, owner-click everywhere: the packet is finished and checked 14 days early, the owner gets one pre-filled link and a 2-minute click, and I chase daily from day 10. That adds under a day, not a closed weekend, and the first 10 packets are free to prove it.
The Investor, 84 out of 100: You plan for the owner's click instead of pretending it away, and a two-minute click is a fair thing to ask of a food truck owner."""


# Permit Panic in one breath: food-truck permits expire quietly in
# gloveboxes, so the service tracks every expiry, chases the owner
# for photos and certificates by text, and hands back a complete
# renewal packet ready to file. The Investor's hard question was
# about the owner's final click; the answer plans for that click
# instead of pretending it away, which lifted the score to 84.
def entry_text() -> str:
    """Return the investor exchange after checking its length.

    The gate allows 1 to 1000 characters; the text is UTF-8 and
    main() writes it to /output/entry.txt with a trailing newline.
    """
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    return ENTRY + "\n"


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry_text())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
