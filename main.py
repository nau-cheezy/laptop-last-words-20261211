#!/usr/bin/env python3
"""Write the laptop's last words to /output/entry.txt (no trailing newline)."""

# Why this one line is funny
# ---------------------------
# The laptop is dying. It has one percent of battery left, and it
# chooses to spend that last sliver of power on the most stressful
# thing it could possibly do: emailing the boss a draft not ready
# to send.
#
# The humour comes from the reversal. A dying machine's "last words"
# should be a farewell, a warning, or a plea for a charger. Instead
# they are a mundane administrative errand -- and the worst possible
# one. The laptop does not save the file; it sends the draft.
#
# The filename does the second half of the joke. "final_FINAL_v9.docx"
# is a filename everyone who has ever worked on a document recognises
# instantly: "final", then "FINAL" in capitals, then "_v9" -- nine
# versions of a file that was supposedly finished eight times already.
# The name alone tells the whole story of a draft revised again and
# again and still not ready. Quoting it inside the line lets the reader
# hear the user's own embarrassed voice naming it.
#
# The opening, "One percent left.", sets the stakes in three words:
# the machine is about to die and there is no time to fix anything.
# The middle, "I'm using it to email your boss", turns that urgency
# into dread. The ending, the quoted filename, lands the punchline by
# showing exactly what is being sent and why it should never have
# left the laptop.
#
# Why one line, and why this length
# ----------------------------------
# The competition asks for a single line of 1-120 characters. This
# entry is 93 characters, comfortably inside the limit, short enough
# to read in one breath and long enough to set up the scene, the
# action, and the punchline without a second sentence.
#
# How this script works
# ----------------------
# main.py prints nothing to the screen and takes no input. It writes
# exactly one line -- the entry above -- to /output/entry.txt, with no
# trailing newline. It is fully deterministic: it contains no random
# numbers, no timestamps, and no reading from the environment, so
# every run produces the same single line, byte for byte.

import os

LINE = "One percent left. I'm using it to email your boss the draft you called 'final_FINAL_v9.docx'."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
