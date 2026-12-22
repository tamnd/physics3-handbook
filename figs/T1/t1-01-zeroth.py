"""T1, Chapter 1, fig:tem-zeroth. The zeroth law in three steps (xp:tem-three-bodies).

Two bodies A and B and a small body C with a gauge, the thermometer. (a) C touches A and its needle settles. (b) C,
with the same reading, touches B, and the needle does not move. (c) A and B touch each other and neither changes.
The needle is drawn at one angle in (a) and (b), 50 degrees from the horizontal.
"""

import math

from phb.figlib import FULL, figure, style, tint

NEEDLE = 50.0                      # degrees from the horizontal, the same in (a) and (b)

ALT = ("Three sketches. (a) A large box A with a narrow box C against its side; C carries a round gauge whose needle "
       "points up and to the right. (b) The same box C, its needle at the same angle, against a large box B. (c) "
       "The boxes A and B against each other, with the words no change.")


def body(c, x0, name, fill):
    c.polygon([(x0, 0), (x0 + 1.0, 0), (x0 + 1.0, 0.8), (x0, 0.8)], fill=fill, color="ink", width=style.VECTOR)
    c.label((x0 + 0.5, 0.4), name)


def thermometer(c, x0):
    c.polygon([(x0, 0), (x0 + 0.28, 0), (x0 + 0.28, 0.8), (x0, 0.8)], fill="white", color="ink",
              width=style.VECTOR)
    c.label((x0 + 0.14, 0.4), "C")
    cx, cy, r = x0 + 0.14, 1.12, 0.22
    c.path([(x0 + 0.14, 0.8), (cx, cy - r)], color="ink", width=style.CTRL)
    c.circle((cx, cy), r, color="ink", width=style.VECTOR, fill="white")
    a = math.radians(NEEDLE)
    c.arrow((cx, cy), (cx + 0.85 * r * math.cos(a), cy + 0.85 * r * math.sin(a)), color="accent",
            width=style.VECTOR)


@figure("t1-01-zeroth", size=(FULL, 1.9), panels=3, alt=ALT)
def zeroth(a, b, c):
    body(a, 0.0, "A", tint("accent", 0.8))
    thermometer(a, 1.0)
    a.caption = "C settles on A"
    thermometer(b, 0.0)
    body(b, 0.28, "B", tint("accent", 0.8))
    b.caption = "C on B: no change"
    body(c, 0.0, "A", tint("accent", 0.8))
    body(c, 1.0, "B", tint("accent", 0.8))
    c.text((1.0, 0.8), "no change", pos="above", gap=4, size="footnotesize")
    c.caption = "A on B"
