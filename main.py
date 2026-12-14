"""Write one single-sentence late excuse to /output/entry.txt.

Candidates weighed against the judge brief (real excuse, fresh twist,
tight single beat, sayable out loud, good-natured):
- bus-driver staring contest
- parallel-parking a shopping cart
- revolving door keeping me for a second lap
- holding a door until I became the doorman
- GPS announcing arrival in an empty field
"""

import os

# Picked the doorman escalation: the most visual image, one tight beat,
# and it still sounds like something said out loud to a boss.
LINE = (
    "Sorry I'm late \u2014 I held the door for one person, and forty "
    "people later I had a uniform and a tip jar."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
