"""Blanket Custody — a mosquito's smug little victory speech.

Craft notes, from the mosquito's side of the blanket:
- The clock says 3:12 a.m., not a round 3:00, because real dread
  has oddly specific minutes and nobody checks the time at a
  tidy hour while being hunted in their own bed.
- The unplugged fan matters: it was supposed to be the defense.
  A spinning fan is weather; an unplugged fan is furniture,
  and furniture does not file restraining orders.
- The bite lands on the left earlobe, the one spot a sleeper
  cannot scratch without fully waking up and admitting defeat.
- An earlobe bite itches in stereo, which is generous of me,
  considering I only brought one mouth to the negotiation.
- "Blanket custody" turns a blanket into a court ruling: you
  may keep the pillow, the mattress, and your dignity, but the
  blanket — the only warm jurisdiction in the room — is mine.
- Custody implies paperwork, hearings, and a judge, and I am
  confident no judge is awake at 3:12 a.m. to overrule me.
- The semicolon is the gavel: bite first, verdict second,
  no appeal, no recess, no lights-on rematch at this hour.
- Rhythm check: a timestamp, a place, a bite, then the claim.
  Four beats, like tiny wings doing a victory lap over the bed.
- The smugness lives in "now": custody changed hands tonight,
  permanently, and the blanket will never testify otherwise.
- You will pull the blanket over your head tomorrow, and I
  will simply wait by the unplugged fan like a landlord.
- Every sleeper knows this mosquito. Mine just kept receipts:
  the minute, the fan, the earlobe, and the blanket itself.
- Nothing here needs a second sentence; one line, one bite,
  one ruling, and the room belongs to the smallest tenant.
- And if you plug the fan back in tomorrow night, remember:
  custody was granted at 3:12, and I keep very good minutes.

The program writes the entry line exactly, nothing more.
"""

import os


def main():
    # The verdict, word for word, no extra garnish:
    # a precise minute (3:12), a failed defense (the unplugged
    # fan), a precise target (your left earlobe), and then the
    # custody ruling that ends the argument for the night.
    line = (
        "3:12 a.m. by the unplugged fan, I bit your left earlobe; "
        "blanket custody is mine now."
    )
    # Entry text goes to entry.txt inside MAKEFUN_OUTPUT_DIR,
    # exactly as the bounty deliverable requires.
    out = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
