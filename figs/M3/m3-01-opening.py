"""M3, Chapter 1, fig:cns-opening. A bead on a smooth upright hoop, let go at rest at 170 degrees from the lowest
point, at 15 equal steps of time from the start to the far turning point. At each place an arrow shows the push of
the wire, R omega^2/g + cos theta times the weight, toward the centre when it is positive. The push is -0.98 mg at the
start (outward), zero near 49 degrees from the top, and 4.97 mg at the bottom."""

import math

import numpy as np

import _m3_01 as k
from phb.figlib import FULL, figure, style

TH0 = math.radians(170)
TS, THS, OMS = k.hoop_swing(TH0, 15)
R = 1.1
SCALE = 0.12            # the length of the arrow of a push of one weight, in units of the drawing
# the push at the bottom is close to five weights, as the caption says
assert abs(k.push(0.0, math.sqrt(2 * (1 - math.cos(TH0)))) - 4.97) < 0.01

ALT = ("An upright wire hoop on a short post, with a bead drawn at fifteen places at equal steps of time. The "
       "bead starts near the top on the right, and the dots crowd together there and near the top on the left, "
       "where it moves slowly; at the bottom they are far apart. At each place an arrow along the radius shows the "
       "push of the wire. Near the top the arrows are short and point outward. Partway down the push is zero. "
       "Below that the arrows point toward the centre and grow, to about five times the weight at the bottom.")


@figure("m3-01-opening", size=(FULL, 3.1), alt=ALT)
def opening(c):
    c.view(-2.65, 2.65, -1.62, 1.48)
    k.hoop(c, R, ground=-1.5)
    for th, om in zip(THS, OMS):
        p = k.on_hoop(th, R)
        n = -p / np.linalg.norm(p)                       # toward the centre
        f = k.push(th, om)
        if abs(f) > 0.05:
            s = p + math.copysign(0.06, f) * n            # from the edge of the bead
            c.arrow(s, s + SCALE * R * f * n, color="accent", width=style.VECTOR)
        k.bead(c, p, 0.06)
    start = k.on_hoop(TH0, R)
    c.text(start * 1.2, "let go here", pos="right", gap=4)
    zero = k.on_hoop(math.acos(2 / 3 * math.cos(TH0)), R)
    c.segment(zero * 1.04, zero * 1.2 + np.array([0.35, 0.0]), color="muted", width=style.CONSTR)
    c.label(zero * 1.2 + np.array([0.35, 0.0]), r"F_\mathrm{N} = 0", pos="right", gap=2)
    bottom = k.on_hoop(0.0, R)
    c.label(bottom + np.array([0.0, 0.06 + SCALE * R * 2.5]), r"\approx 5mg", pos="right", gap=4, color="accent")
    c.text(k.on_hoop(-TH0, R) * 1.2, "turns back", pos="left", gap=4)
