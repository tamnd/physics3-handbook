"""S15, Chapter 2, fig:wrk-angle (sec:wrk-angle, eq:wrk-angle), the still of the moving figure wrk-angle at its
start values: the rope of ex:wrk-sledge, F = 120 N (SL_F of _s15_02a.py) at theta = 30 degrees (SL_T) to the
displacement d = 50 m (SL_D). As in interactive/wrk-angle/figure.js, drawn in its pixels / 100: the sledge as a box
(0.64 by 0.36) on level snow, the pull a solid ink arrow from the middle of the box at 0.007 units for each newton,
the arc of theta from a dotted line along the motion, the components F cos theta along the motion and F sin theta
across it as dashed accent arrows from the same point with thin dotted lines from the head of the pull to their tips,
and the displacement an open arrow under the snow, marked d = 50 m.
"""

import numpy as np
from _s15_02a import SL_D, SL_F, SL_T, cosd, sind
from _s15_02b import angle_mark, open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.007                                   # units of the drawing for each newton (0.7 px per newton)
BX, BW, BH = 2.50, 0.64, 0.36               # the middle of the box and its size
D1, D2, DY = BX - BW / 2, BX + 1.90, -0.24  # the displacement arrow
AR = 0.28                                   # the radius of the arc of theta at 30 degrees

ALT = ("A box sits on level snow. A solid arrow from the middle of the box points up and to the right, marked F. A "
       "dotted line runs to the right from the same point, and a small arc between it and the arrow is marked theta. "
       "Two dashed arrows start at the middle of the box: one along the snow to the right, marked F cos theta, and "
       "one straight up, marked F sin theta. Thin dotted lines join the tip of the solid arrow to their tips. Under "
       "the snow an open arrow points to the right, marked d equals 50 m.")


@figure("s15-02-angle", size=(4.6, 1.25), alt=ALT)
def angle(c):
    ph.ground(c, 0.16, 5.44, 0.0, depth=0.06, gap=0.12)
    open_arrow(c, (D1, DY), (D2, DY), w=0.03, head=0.11)
    c.label(((D1 + D2) / 2, DY - 0.04), rf"d = {SL_D:.0f}\,\mathrm{{m}}", pos="below", gap=2)
    ph.block(c, (BX, BH / 2), BW, BH)
    p = np.array([BX, BH / 2])
    fx, fy = K * SL_F * cosd(SL_T), K * SL_F * sind(SL_T)
    h = p + (fx, fy)
    c.path([tuple(p), (BX + max(AR + 0.18, 0.48), BH / 2)], color="muted", width=style.CONSTR, dash="dotted")
    c.path([tuple(h), (h[0], p[1])], color="muted", width=style.CONSTR, dash="dotted")
    c.path([tuple(h), (p[0], h[1])], color="muted", width=style.CONSTR, dash="dotted")
    c.arrow(tuple(p), (h[0], p[1]), color="accent", width=style.VECTOR, dash="dashed")
    c.arrow(tuple(p), (p[0], h[1]), color="accent", width=style.VECTOR, dash="dashed")
    tip = ph.force(c, p, (fx, fy), kind="push")
    c.label(tuple(tip), "F", pos=SL_T, gap=2)
    c.circle(tuple(p), 0.025, color="ink", width=style.CTRL, fill="ink")
    c.label((h[0], BH / 2), r"F\cos\theta", pos="right", gap=4, color="accent")
    c.label((BX - 0.02, BH / 2 + 0.8 * fy), r"F\sin\theta", pos="left", gap=3, color="accent")
    angle_mark(c, p, p + (1.0, 0.0), h, r"\theta", r=17.5, at=AR + 0.14)
