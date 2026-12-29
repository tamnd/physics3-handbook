"""S15, Chapter 11, fig:moi-pulley (sec:moi-second-law, ex:moi-pulley), the still of the moving figure moi-pulley. A
mass of 0.20 kg hangs from a light string wound on the rim of a solid disc of 1.0 kg and radius 0.10 m, on a fixed
axle with no friction (PUL_* of _s15_11b.py). (a) The wheel on its bracket, the string down from its right edge, the
block, a curved arrow alpha for the clockwise turn and a thin arrow a down beside the block. (b) The free-body diagram
of the mass, to scale at K units of the drawing for each newton: F_T = 1.40 N up and m g = 1.96 N down, with the
positive axis down. (c) The free-body diagram of the wheel, not to scale: F_T = 1.40 N down at the right edge,
M g = 9.81 N down at the centre and the push of the axle F_A = 11.2 N up at the centre.
"""

import numpy as np

from _s15_11b import PUL_AXLE, PUL_T, PUL_W, PUL_WW, axis_mark, turn_arrow, unit

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (f"{PUL_T:.2f}", f"{PUL_W:.2f}", f"{PUL_WW:.2f}", f"{PUL_AXLE:.1f}") == ("1.40", "1.96", "9.81", "11.2")

K = 0.45                      # units of the drawing for each newton, in (b)
R = 0.32                      # the radius of the wheel in the drawing

ALT = ("Three panels. (a) A wheel hangs from a beam by a bracket. A string comes down from the right edge of the "
       "wheel to a block, marked m equals 0.20 kg. A curved arrow beside the wheel shows a clockwise turn, marked "
       "alpha, and a thin arrow to the left of the block points down, marked a. The wheel is marked M equals 1.0 kg, and a "
       "dashed radius is marked R equals 0.10 m. (b) The forces on the mass: a dot with an arrow up, marked F T "
       "equals 1.40 N, and a longer arrow down, marked m g equals 1.96 N. An axis arrow beside it points down, "
       "marked plus. (c) The forces on the wheel, not to scale: a circle with an arrow down from its right edge, "
       "marked F T equals 1.40 N, an arrow down from its centre, marked M g equals 9.81 N, and a longer arrow up "
       "from its centre, marked F A equals 11.2 N.")


@figure("s15-11-pulley", size=(4.55, 2.4), panels=3, ratios=(1.5, 1.0, 1.3), share=False, alt=ALT)
def pulley_fig(a, b, c):
    a.caption = "the wheel and the mass"
    top = 2.35
    o = np.array([0.0, 1.75])
    ph.ceiling(a, -0.45, 0.45, top)
    ph.pulley(a, tuple(o), r=R, support=(0.0, top))
    yb = 0.75
    a.path([(R, o[1]), (R, yb + 0.14)], color="ink", width=style.CTRL)
    bk = ph.block(a, (R, yb), 0.3, 0.28)
    a.label((R + 0.15, yb), r"m = 0.20\,\mathrm{kg}", pos="right", gap=3)
    a.path([tuple(o), tuple(o + R * unit(200.0))], color="muted", width=style.CONSTR, dash="dashed")
    a.label(tuple(o + R * unit(200.0)), r"R = 0.10\,\mathrm{m}", pos="below left", gap=2)
    a.label(tuple(o + (-R, 0.0) + (0.0, 0.25)), r"M = 1.0\,\mathrm{kg}", pos="left", gap=6)
    turn_arrow(a, o, R + 0.12, 15.0, 75.0, ccw=False)
    a.label(tuple(o + (R + 0.12) * unit(45.0)), r"\alpha", pos="above right", gap=2)
    a.arrow((R - 0.32, yb + 0.25), (R - 0.32, yb - 0.25), color="ink", width=style.CURVE)
    a.label((R - 0.32, yb), "a", pos="left", gap=3)
    a.view(-1.1, 1.45, 0.0, 2.45)

    b.caption = "on the mass"
    p = np.array([0.0, 1.2])
    tt = ph.force(b, p, (0.0, K * PUL_T), kind="tension")
    tw = ph.force(b, p, (0.0, -K * PUL_W), kind="weight")
    b.point(tuple(p), r=1.8)
    b.label(tuple(tt), r"F_T = 1.40\,\mathrm{N}", pos="right", gap=3, color="series4")
    b.label(tuple(tw), r"m g = 1.96\,\mathrm{N}", pos="right", gap=3, color="series1")
    b.path([(-0.35, 1.45), (-0.35, 0.95)], color="ink", width=style.AXIS, arrow="->")
    b.label((-0.35, 0.95), "+", pos="left", gap=3)
    b.view(-0.55, 1.2, 0.0, 2.45)

    c.caption = "on the wheel"
    q = np.array([0.0, 1.2])
    c.circle(tuple(q), R, color="ink", width=style.CURVE, fill="muted!20")
    axis_mark(c, q, 0.04)
    rim = q + (R, 0.0)
    t1 = ph.force(c, rim, (0.0, -0.4), kind="tension")
    t2 = ph.force(c, q, (0.0, -0.85), kind="weight")
    t3 = ph.force(c, q, (0.0, 0.98), kind="push")
    c.label(tuple(t1), r"F_T = 1.40\,\mathrm{N}", pos="right", gap=3, color="series4")
    c.label(tuple(t2), r"M g = 9.81\,\mathrm{N}", pos="left", gap=3, color="series1")
    c.label(tuple(t3), r"F_A = 11.2\,\mathrm{N}", pos="left", gap=3)
    c.view(-0.9, 1.0, 0.0, 2.45)
