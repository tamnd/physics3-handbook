"""S14, Chapter 10, fig:frc-braking-fbd (sec:frc-roads). A car brakes on a level road at the best rate the road
allows. (a) The car moving to the right (an open ink arrow, the velocity) with its acceleration to the left (a thin
solid arrow, as in Chapter 3). (b) The free-body diagram of the car as a dot: the normal force of the road up and the
weight down, of the same length K (F_N = m g in all, the four tyres together), and the friction of the road backward,
0.665 K long, the coefficient a/g = 0.665 of the Highway Code at 70 mph (MU70 of _s14_10b, ex:frc-highway-code).
"""

import numpy as np

from _s14_02a import open_arrow
from _s14_03a import acc_arrow
from _s14_08a import car_side
from _s14_10b import MU70

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.65                      # the length of the weight
D = 0.05                      # the dot of the free-body diagram
assert abs(MU70 - 0.6655) < 1e-4

ALT = ("Two panels. (a) A car seen from the side on hatched ground, facing right. Above it an open arrow points to "
       "the right, marked velocity. In front of the car a thin arrow points to the left, marked a. (b) A dot with "
       "three arrows: one up, marked normal force of the road; one down of the same length, marked weight; and one "
       "to the left, about two thirds as long, marked friction of the road.")


@figure("s14-10-braking-fbd", size=(5.3, 2.0), aspect="equal", alt=ALT)
def braking_fbd(c):
    y0 = 0.3
    ph.ground(c, 0.0, 2.6, y0)
    car_side(c, 0.3, y0, w=1.6, h=0.6)
    open_arrow(c, (0.7, y0 + 1.05), (1.4, y0 + 1.05), color="ink", w=0.035, head=0.13)
    c.text((1.4, y0 + 1.05), "velocity", pos="right", gap=4)
    acc_arrow(c, (2.55, y0 + 0.42), (2.05, y0 + 0.42))
    c.label((2.3, y0 + 0.42), r"\mathbf{a}", pos="above", gap=3)
    c.text((1.3, y0 - 0.2), "(a) the car", pos="below", gap=2)

    p = np.array([4.3, y0 + 0.75])
    c.circle(tuple(p), D, color="ink", width=style.CTRL, fill="muted!45")
    ph.force(c, p + (0.0, D), (0.0, K), kind="normal")
    ph.force(c, p - (0.0, D), (0.0, -K), kind="weight")
    tf = ph.force(c, p - (D, 0.0), (-MU70 * K, 0.0), kind="friction")
    c.text(tuple(p + (0.0, D + 0.7 * K)), "normal force of the road", pos="left", gap=4, color=ph.FORCES["normal"])
    c.text(tuple(p - (0.0, D + K / 2)), "weight", pos="right", gap=4, color=ph.FORCES["weight"])
    c.text(tuple(tf), "friction of the road", pos="left", gap=3, color=ph.FORCES["friction"])
    c.text((4.05, y0 - 0.2), "(b) free-body diagram", pos="below", gap=2)
