"""S15, Chapter 1, fig:fan-slope-weight (sec:fan-slopes), the still of the moving figure fan-slope. A block of 2.0 kg
on a slope of 30 degrees (SL_* of _s15_01a.py). (a) The block on the slope with its weight, 19.62 N, and the angle of
the slope at its foot. (b) The weight on a dot, to a larger scale, split into its part along the slope, 9.81 N, and
its part across the slope, 16.99 N, both dashed. The angle between the weight and the part across the slope is the
angle of the slope.
"""

import numpy as np

from _s15_01a import SL_FG, SL_PAR, SL_PERP, SL_T, parts

from phb.figlib import figure
from phb.figlib import physics as ph

K = 0.036                     # (a): units of the drawing for each newton
K2 = 0.075                    # (b)

ALT = ("Two panels. (a) A wedge rises to the right, with the angle theta marked at its foot. A block lies on its "
       "slanted face. An arrow straight down from the middle of the block is marked F g. (b) A dot with an arrow "
       "straight down, marked F g. Two dashed arrows start at the dot: one down the slope, marked F parallel, and a "
       "longer one at right angles to the slope and into it, marked F perp. Dotted lines join their tips to the tip "
       "of F g. An arc between F g and F perp is marked theta.")


@figure("s15-01-slope-weight", size=(4.7, 2.3), panels=2, ratios=(1.3, 1.0), share=False, alt=ALT)
def slope_weight(a, b):
    a.caption = "the block on the slope"
    s = ph.incline(a, foot=(0.0, 0.0), base=2.6, angle=SL_T)
    L = 2.6 / np.cos(np.radians(SL_T))
    bk = ph.block(a, s.at(0.55 * L, 0.15), w=0.5, h=0.3, angle=s.tilt)
    tw = ph.force(a, bk.center, (0.0, -K * SL_FG), kind="weight")
    a.label(tuple(tw), "F_g", pos="right", gap=3, color="series1")

    b.caption = "the weight and its two parts"
    p = np.array([0.0, 0.0])
    v = np.array([0.0, -K2 * SL_FG])
    tw = ph.force(b, p, v, kind="weight")
    t1, t2 = parts(b, p, v, axis=SL_T, color="series1")
    assert abs(np.hypot(*(t1 - p)) - K2 * SL_PAR) < 1e-9 and abs(np.hypot(*(t2 - p)) - K2 * SL_PERP) < 1e-9
    b.point(tuple(p), r=1.8)
    b.label(tuple(tw), "F_g", pos="below", gap=3, color="series1")
    b.label(tuple(t1), r"F_\parallel", pos="left", gap=3, color="series1")
    b.label(tuple(t2), r"F_\perp", pos="right", gap=3, color="series1")
    b.angle(tuple(p), tuple(tw), tuple(t2), r"\theta", r=26)
