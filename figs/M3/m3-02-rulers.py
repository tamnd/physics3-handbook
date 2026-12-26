"""M3, Chapter 2, fig:lag-rulers. The double pendulum of two equal rulers, with the angles theta_1 and theta_2 from
the downward vertical, the length l of each, and the centres of mass C_1 and C_2 at the middle of each ruler."""

import math

import _m3_02 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T1, T2 = math.radians(22), math.radians(48)
ALT = ("A nail under a ceiling. The upper ruler hangs from it at the angle theta 1 from a dashed vertical, and the "
       "lower ruler hangs from a bolt at its lower end, at the larger angle theta 2 from another dashed vertical. "
       "Each ruler has the length l and a centre-of-mass sign at its middle, C 1 and C 2.")


@figure("m3-02-rulers", size=(0.5 * FULL, 2.6), alt=ALT)
def rulers(c):
    c.view(-0.7, 1.55, -1.95, 0.25)
    ph.ceiling(c, -0.35, 0.35, 0.15)
    c.segment((0, 0.15), (0, 0.0), color="ink", width=ph.PART)
    o, b, e = k.joints(T1, T2)
    for p in (o, b):
        c.segment(p, p + (0, -0.8), color="muted", width=style.CTRL, dash="dashed")
    k.rulers(c, T1, T2)
    c.angle(o, o + (0, -1), b, r"\theta_1", r=30)   # low, where the gap between the vertical and the ruler fits the label
    c.angle(b, b + (0, -1), e, r"\theta_2", r=24)
    for p, q, name, side, off, gap in ((o, b, "C_1", "right", 0.2, 7), (b, e, "C_2", "above right", 0.26, 2)):
        m = (p + q) / 2
        ph.cm_mark(c, m, r=0.04)
        c.label(m, name, pos=side, gap=gap)
        ph.dimension(c, p, q, "l", offset=off)   # on the outer side, clear of the verticals, the angles and the labels C_1 and C_2
