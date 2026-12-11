"""Restart Required to Update: The Honest One-Line Popup.

Machine (skill makefun-winning-patterns §1.12/§1.17): the popup itself speaks
in first person, as a bureaucrat who chose the worst moment on purpose.
One scene, played in real time: the user hits Send on the 2:47 a.m. proposal.
Engine numbers: 40 tabs / 0 saved. Final clause = NEW FACT (§1.4): the update
only fixes a printer the user doesn't own — the interruption is pointless,
which reframes the whole setup instead of echoing it.
"""

import os

LINE = (
    "Restart required to install updates. I waited until you hit Send on the "
    "2:47 a.m. proposal \u2014 40 tabs, 0 saved, and I only fix a printer you "
    "don't own."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)

# Read-back verification (parent revision): the written file must be
# byte-for-byte the line above, with no trailing newline added.
with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
    assert f.read() == LINE, "entry.txt differs from LINE"
