"""S14, Chapter 10, fig:frc-slope-tilts (sec:frc-slope-parts; the still of the moving figure frc-slope). The same
block on three slopes of the same length with h / L = 0.35, 0.6 and 0.9 (TILTS of _s14_10a.py), with its weight W from
the centre and the two parts of the weight, W h / L down the slope and W d / L into it (no dashed helper lines, so
that the small panels stay clear). All arrows to one scale. No numbers.
"""

import math

from _s14_10a import TILTS, ramp

from phb.figlib import figure
from phb.figlib import physics as ph

L = 1.0                        # the length of each slope
W = 0.27                       # the length of the weight

ALT = ("Three panels. In each, a block lies on a slope that rises to the right, and the slopes have the same length. "
       "From the middle of the block an arrow points straight down, marked F g, and two thinner arrows show its parts: "
       "one down the slope, marked F parallel, and one into the slope, marked F perp. (a) A gentle slope: the part "
       "down the slope is short, and the part into the slope is almost as long as the weight. (b) A steeper slope: "
       "the two parts are closer in length. (c) A slope that is almost a wall: the part down the slope is almost "
       "as long as the weight, and the part into the slope is short.")


@figure("s14-10-slope-tilts", size=(5.3, 2.0), panels=3, share=True, alt=ALT)
def slope_tilts(a, b, c):
    for p, t, cap in zip((a, b, c), TILTS, ("a gentle slope", "a steeper slope", "almost a wall")):
        p.caption = cap
        s = ramp(p, -0.5, L, L * t)
        bk = ph.block_on(p, s, (0.75 if p is a else 0.85) * L, w=0.2, h=0.13)
        q = bk.center
        ph.force(p, q, (0.0, -W), kind="weight")
        ph.components(p, q, (0.0, -W), labels=(r"F_\parallel", r"F_\perp"), axis=s.tilt, color="series1", helpers=False,
                      pos=("left", "right"))
        where = "left" if p is not c else "below"
        p.label(tuple(q + (0.0, -W)), "F_g", pos=where, gap=3, color="series1")
