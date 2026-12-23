"""S14, Chapter 13, fig:nla-slope-example (05-nla-slope-pulley, ex:nla-slope). The free-body diagrams of ex:nla-slope
with friction (SP_* of _s14_13b.py): a block of 2.0 kg pulled up a slope of rise 3, base 4 and length 5 by a hanging
mass of 1.8 kg, mu_k = 0.20. (a) The block on the slope: its weight 19.62 N down, the normal force 15.696 N at right
angles to the slope, the pull of the string 16.357 N up the slope, and the kinetic friction 3.139 N down the slope.
(b) The forces along the slope on one line, to K2/K times the scale: the pull of the string (16.357 N) up the slope,
and the part of the weight along the slope (11.772 N) and the friction (3.139 N) head to tail down the slope. The net force,
1.446 N up the slope, is the small amount by which the first is longer than the other two together. (c) The hanging mass: its weight 17.658 N down, the pull of the
string 16.357 N up. (a) and (c) are drawn to one scale, K units for each newton.
"""

import numpy as np

from _s14_10a import slope
from _s14_13b import SP_FG, SP_FK, SP_M2, SP_PAR, SP_PERP, SP_T, SP_W2, weight_block

from phb.figlib import figure
from phb.figlib import physics as ph

assert SP_M2 == 1.8

ALT = ("Three panels. (a) A block on a slope that rises to the right. A long arrow from its middle points straight "
       "down, m 1 g. An arrow from its bottom face points away from the slope at right angles to it, F N. From its "
       "upper end an arrow points up the slope, F T, and a short arrow from its lower end points down the slope, "
       "F f. (b) The forces along the slope on one line, up the slope to the right. A long arrow to the right, F T. "
       "Below it, from the same start, an arrow to the left, F parallel, and from its tip a short arrow further left, "
       "F f. The arrow F T is a little longer than the two arrows below it together. "
       "(c) A hanging block. An arrow from its middle points down, m 2 g, and a slightly shorter arrow from its top "
       "face points up, F T.")

K = 0.045                # (a) and (c): units of the drawing for each newton
K2 = 0.06                # (b)


@figure("s14-13-slope-example", size=(5.1, 2.6), panels=3, ratios=(1.2, 1.0, 0.55), alt=ALT)
def slope_example(a, b, c):
    a.caption = "on the block"
    s = slope((-1.0, 0.0), 2.0, 1.2)
    ph.surface(a, tuple(s.at(0.45)), tuple(s.at(1.6)))
    bx = ph.block_on(a, s, 1.05, w=0.4, h=0.24)
    tw = ph.force(a, bx.center, (0.0, -K * SP_FG), kind="weight")
    a.point(tuple(bx.center), r=1.6)
    a.label(tuple(tw), "m_1 g", pos="right", gap=3, color="series1")
    tn = ph.force(a, bx.side("bottom") + 0.08 * s.u, K * SP_PERP * s.n, kind="normal")
    a.label(tuple(tn), "F_N", pos="left", gap=3, color="series3")
    tt = ph.force(a, bx.side("right"), K * SP_T * s.u, kind="tension")
    a.label(tuple(tt), "F_T", pos="right", gap=3, color="series4")
    tf = ph.force(a, bx.corner("bottom left") + 0.025 * s.n, -K * SP_FK * s.u, kind="friction")
    a.label(tuple(tf), "F_f", pos="above left", gap=2, color="series2")
    a.view(-1.2, 1.0, -0.3, 2.25)

    b.caption = "along the slope"
    y0, y1 = 1.55, 1.25
    t1 = np.array([K2 * SP_T, y0])
    b.arrow((0.0, y0), tuple(t1), color="series4", width=ph.FORCE)
    b.label(tuple(t1), "F_T", pos="right", gap=3, color="series4")
    p1 = np.array([-K2 * SP_PAR, y1])
    p2 = p1 - (K2 * SP_FK, 0.0)
    b.arrow((0.0, y1), tuple(p1), color="series1", width=ph.FORCE)
    b.label(tuple(((0.0, y1) + p1) / 2), r"F_\parallel", pos="below", gap=3, color="series1")
    b.arrow(tuple(p1), tuple(p2), color="series2", width=ph.FORCE)
    b.label(tuple(p2), "F_f", pos="left", gap=3, color="series2")
    b.helper((0.0, y1 - 0.1), (0.0, y0 + 0.1))
    b.text((0.0, y0 + 0.32), "up the slope", pos="right", color="muted")
    b.view(-1.05, 1.25, -0.3, 2.25)

    c.caption = "on the hanging mass"
    hb = weight_block(c, (0.0, 1.6), 0.22, 0.22)
    tw = ph.force(c, hb.center, (0.0, -K * SP_W2), kind="weight")
    c.point(tuple(hb.center), r=1.6)
    c.label(tuple(tw), "m_2 g", pos="right", gap=3, color="series1")
    tt = ph.force(c, hb.side("top"), (0.0, K * SP_T), kind="tension")
    c.label(tuple(tt), "F_T", pos="right", gap=3, color="series4")
    c.view(-0.4, 0.45, -0.3, 2.25)
