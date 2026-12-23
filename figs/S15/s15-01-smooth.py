"""S15, Chapter 1, fig:fan-smooth (ex:fan-smooth). A block of 2.0 kg slides down a smooth slope of 30 degrees with no
friction (SL_* and SM_A of _s15_01a.py). The slope rises to the left, so that down the slope is to the right. (a) The
block on the slope, with a thin arrow for its acceleration down the slope. (b) The free-body diagram on a dot: the
weight, 19.62 N, split into its dashed parts along the slope, 9.81 N, and across it, 16.99 N; the normal force, as
long as the part across; and a small pair of axes, x down the slope and y out of it.
"""

import numpy as np

from _s15_01a import SL_FG, SL_PAR, SL_PERP, SL_T, parts

from phb.figlib import figure
from phb.figlib import physics as ph

K2 = 0.07                     # (b): units of the drawing for each newton

ALT = ("Two panels. (a) A wedge rises to the left, with the angle theta marked at its foot on the right. A block "
       "lies on its slanted face. A thin arrow beside the block, parallel to the slope and pointing down it, is "
       "marked a. (b) A dot with two solid arrows: one straight down, marked F g, and one at right angles to the "
       "slope and away from it, marked F N. Two dashed arrows start at the dot: one down the slope, marked F "
       "parallel, and one into the slope, as long as F N, marked F perp. Dotted lines join their tips to the tip of "
       "F g. A small pair of axes at the lower right has x down the slope and y out of it.")


@figure("s15-01-smooth", size=(5.2, 2.3), panels=2, ratios=(1.2, 1.0), share=False, alt=ALT)
def smooth(a, b):
    a.caption = "the block on the smooth slope"
    s = ph.incline(a, foot=(2.6, 0.0), base=2.6, angle=SL_T, rising="left")
    L = 2.6 / np.cos(np.radians(SL_T))
    bk = ph.block(a, s.at(0.6 * L, 0.15), w=0.5, h=0.3, angle=s.tilt)
    p0 = s.at(0.6 * L + 0.2, 0.48)
    a.arrow(tuple(p0), tuple(p0 - 0.6 * s.u), color="ink", label="a", pos="above right")

    b.caption = "the free-body diagram"
    p = np.array([0.0, 0.0])
    v = np.array([0.0, -K2 * SL_FG])
    tw = ph.force(b, p, v, kind="weight")
    tn = ph.force(b, p, K2 * SL_PERP * s.n, kind="normal")
    t1, t2 = parts(b, p, v, axis=-SL_T, color="series1")
    assert abs(np.hypot(*(t1 - p)) - K2 * SL_PAR) < 1e-9 and abs(np.hypot(*(t2 - p)) - K2 * SL_PERP) < 1e-9
    b.point(tuple(p), r=1.8)
    b.label(tuple(tw), "F_g", pos="below", gap=3, color="series1")
    b.label(tuple(tn), "F_N", pos="above right", gap=2, color="series3")
    b.label(tuple(t1), r"F_\parallel", pos="right", gap=3, color="series1")
    b.label(tuple(t2), r"F_\perp", pos="left", gap=3, color="series1")
    ph.coord_axes(b, (1.1, -1.1), length=0.45, angle=-SL_T, color="muted")
