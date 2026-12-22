"""F1, Chapter 7, fig:scl-opening. A small person, a person and a giant of one shape (the scale factors 0.1, 1 and 10
of a person of PERSON_H), drawn to the same height on the page. Under each, the ring of the cross-section of the
thigh bone that gives the same stress: by eq:scl-bone the diameter grows as L^(3/2), so on a page where the three
have one height the ring grows as the square root of the scale factor.
"""

import math

from phb.figlib import FULL, figure, tint

from _f1_07 import GIANT, PERSON_H

LAMS = (1 / GIANT, 1.0, GIANT)
XS = (0.85, 2.65, 4.45)                    # the centres of the three figures on the page
Y0, H = 1.12, 2.0                          # the soles and the height of each figure on the page
R0 = 0.09                                  # the outer radius of the ring of the person on the page
YR = 0.36                                  # the centre of the rings

# The right half of the outline of the body, in units of the height, from the neck down to the crotch.
HALF = [(0.035, 0.85), (0.13, 0.805), (0.16, 0.76), (0.185, 0.47), (0.145, 0.46), (0.125, 0.70), (0.10, 0.70),
        (0.095, 0.52), (0.11, 0.45), (0.095, 0.03), (0.125, 0.0), (0.025, 0.0), (0.03, 0.41), (0.0, 0.43)]

ALT = ("Three people of one shape, drawn to the same height side by side: a small person, a person and a giant. "
       "Under them are the heights 0.175 m, 1.75 m and 17.5 m. Under each height is a ring, the cross-section of the "
       "thigh bone. The rings grow from left to right, and the ring of the giant is about ten times as wide as the "
       "ring of the small person.")


def body(c, x):
    right = [(x + H * a, Y0 + H * b) for a, b in HALF]
    left = [(x - H * a, Y0 + H * b) for a, b in reversed(HALF[:-1])]
    c.path(right + left, color="ink", width=0.7, closed=True, fill=tint("ink", 0.8))
    c.circle((x, Y0 + 0.925 * H), 0.075 * H, color="ink", width=0.7, fill=tint("ink", 0.8))


@figure("f1-07-opening", size=(FULL, 3.3), alt=ALT)
def opening(c):
    for x, lam in zip(XS, LAMS):
        body(c, x)
        c.text((x, Y0 - 0.06), f"{lam * PERSON_H:.3g} m", pos="below", gap=2)
        r = R0 * math.sqrt(lam)
        c.circle((x, YR), r, color="ink", width=0.6, fill=tint("accent", 0.55))
        c.circle((x, YR), 0.55 * r, color="ink", width=0.5, fill="white")
