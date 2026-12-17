#!/usr/bin/env python3
"""What Your Smart Fridge Judges You For at 2 AM.

A tiny, dependency-free entry generator for a one-sentence late-night
comedy bounty. The premise is narrow on purpose: a smart fridge has
just watched its door open for the fourth time at two in the morning,
and it reports the incident to the family group chat.

The joke is built from three beats that land in a single breath:

1. A timestamped, numbered incident report (``2:07 AM, visit #4``),
   which frames the fridge as a weary night-shift security guard
   logging repeat offences rather than a passive appliance.
2. The universally relatable hope behind every repeat visit: that
   somehow, in the last twenty minutes, brand-new food has magically
   appeared on the shelves. It has not. It never does.
3. The food itself reacting to the surveillance. The cheesecake
   plays dead; the leftover rendang, having survived three previous
   inspections, escalates to witness protection.

Everything stays clean and family-friendly: nobody is shamed for
being hungry, the fridge is affectionately exasperated rather than
cruel, and the punchline belongs to the leftovers.

Output contract
---------------
Running this module writes the judged sentence, encoded as UTF-8 and
terminated by a single newline, to ``entry.txt`` inside the directory
named by the ``OUTPUT_DIR`` environment variable. When ``OUTPUT_DIR``
is unset or empty, the default directory is ``/output``, giving the
canonical path ``/output/entry.txt``. The output directory is created
if it does not already exist, so the script is safe to run in a fresh
container or a clean temporary folder. The sentence itself is well
inside the bounty's 1-180 character gate, even counting the trailing
newline.

The program uses only the Python standard library and performs no
network access, no randomness, and no clock reads: every run produces
byte-identical output, which makes verification trivially repeatable.
"""

import os
from pathlib import Path

# The judged sentence. One sentence, one breath: incident report,
# dashed hope, and two leftovers in hiding.
ENTRY_TEXT = (
    "Family, 2:07 AM, visit #4: no new food has magically appeared, "
    "the cheesecake is playing dead, and the rendang has entered "
    "witness protection."
)

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"


def output_path() -> Path:
    """Return the path of the entry file for this run.

    The directory comes from ``OUTPUT_DIR`` when that variable holds a
    non-empty value; otherwise the default ``/output`` is used.
    """
    directory = os.environ.get("OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return Path(directory) / OUTPUT_FILENAME


def main() -> None:
    """Write the judged sentence to the entry file as UTF-8."""
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
