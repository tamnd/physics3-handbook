"""S15, Chapter 2, fig:wrk-exr-well (exr:wrk-well). A bucket of 12 kg hangs in the shaft of a well on a rope that runs
up over a pulley on a post and beam, then nearly level to the hands of a person who walks away from the well (WL_* of
_s15_02c.py). An open arrow beside the shaft, pointing up, marks the rise of 7.5 m. The shaft is not to scale. The
stick person (head on the neck, from _s15_02b.py) is placed so that the rope meets the pulley on its right side. No
forces (the reader draws those).
"""

import numpy as np

from _s15_02b import open_arrow, person, unit
from _s15_02c import WL_D, WL_M

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (WL_M, WL_D) == (12.0, 7.5)

ALT = ("A well seen in cut: a shaft between two walls goes down into the ground, with water at the bottom. A bucket "
       "hangs in the shaft on a rope. The rope goes straight up to a pulley that hangs from a beam on a post, runs "
       "over the top of the pulley, and goes to the hands of a person on the right, who walks away from the well. An "
       "open arrow beside the shaft points up, marked 7.5 m.")

IN, WALL, RIM, DEEP = 0.32, 0.12, 0.25, 1.5   # the shaft: half width, wall, rim above ground, depth
PUL, PR = np.array([0.0, 1.2]), 0.1          # the pulley
PH, ARM, LEAN = 1.6, 180.0, 0.03


@figure("s15-02-exr-well", size=(3.4, 2.6), alt=ALT)
def well(c):
    c.region([(-IN, -DEEP), (IN, -DEEP), (IN, -1.2), (-IN, -1.2)], color="series1", k=0.7)
    # the ground first, so that the walls cover the first hatch stroke on the right
    ph.ground(c, -1.25, -IN - WALL, 0.0)
    ph.ground(c, IN + WALL, 1.95, 0.0)
    for s in (-1, 1):
        x0, x1 = sorted((s * IN, s * (IN + WALL)))
        c.path([(x0, -DEEP), (x1, -DEEP), (x1, RIM), (x0, RIM)], color="ink", width=style.VECTOR, closed=True,
               fill="muted!40")
    post = -0.62
    c.path([(post, 0.0), (post, 1.45), (0.08, 1.45)], color="ink", width=2.0)
    pul = ph.pulley(c, PUL, PR, support=(0.0, 1.45))
    bx, top, bot = -PR, -0.8, -1.02
    c.path([(bx - 0.13, top), (bx + 0.13, top), (bx + 0.1, bot), (bx - 0.1, bot)], color="ink",
           width=style.VECTOR, closed=True, fill="muted!25")
    grip = (bx, top + 0.12)
    c.path([(bx - 0.13, top), grip, (bx + 0.13, top)], color="ink", width=style.CTRL)
    # the hand of person(): shoulder at (x + LEAN, 0.73 PH), then 0.32 PH along ARM
    x = 1.38
    hand = person(c, (x, 0.0), PH, arm=ARM, back=-60.0, lean=LEAN)
    assert np.allclose(hand, (x + LEAN + 0.32 * PH * unit(ARM)[0], 0.73 * PH + 0.32 * PH * unit(ARM)[1]))
    ph.rope_over(c, pul, grip, tuple(hand))
    open_arrow(c, (-0.85, -1.05), (-0.85, -0.25), w=0.035, head=0.13)
    c.label((-0.9, -0.65), r"7.5\,\mathrm{m}", pos="left")
