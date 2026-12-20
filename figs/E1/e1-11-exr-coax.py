"""E1, Chapter 11, fig:lac-exr-coax (exr:lac-coax, exr:lac-energy-coax). The end of a coaxial cable: an inner wire of
radius a carries the current I toward you, and a thin outer tube of radius b carries it back away from you. Between
them the field is B = mu0 I / (2 pi r) on circles round the axis (Ampere's law); outside the tube the enclosed current
is zero, so B = 0. The flux through a strip of length l between a and b gives L/l = (mu0 / 2 pi) ln(b/a)."""

import math

from _e1_11 import wire_cut

from phb.figlib import HALF, figure, style

A_IN, B_OUT, R_LINE = 0.35, 1.3, 0.8
assert A_IN < R_LINE < B_OUT

ALT = ("The end of a coaxial cable: a small circle in the middle with a dot, the inner wire carrying the current "
       "toward you, and a large thin ring, the outer tube, with crosses on it where the current goes away from you. "
       "A dashed circle between them with an arrow going anticlockwise is a field line of B. Two radius lines are "
       "marked a, to the edge of the inner wire, and b, to the outer tube.")


@figure("e1-11-exr-coax", size=(HALF, 2.4), alt=ALT)
def exr_coax(c):
    c.circle((0, 0), B_OUT + 0.04, color="ink", width=style.CURVE)
    c.circle((0, 0), B_OUT - 0.04, color="ink", width=style.CURVE)
    for k in range(4):
        t = math.radians(45 + 90 * k)
        wire_cut(c, (B_OUT * math.cos(t), B_OUT * math.sin(t)), out=False, r=0.1)
    c.circle((0, 0), A_IN, color="ink", width=style.VECTOR, fill="white")
    c.point((0, 0), color="ink", r=1.6)
    c.circle((0, 0), R_LINE, color="accent", width=style.VECTOR, dash="dashed")
    c.arrow((R_LINE, -0.05), (R_LINE, 0.05), color="accent")
    c.label((R_LINE, 0), r"\mathbf{B}", pos="right", color="accent")
    ta, tb = math.radians(200), math.radians(110)
    c.segment((0, 0), (A_IN * math.cos(ta), A_IN * math.sin(ta)), color="ink", width=style.CTRL)
    c.label((A_IN * math.cos(ta), A_IN * math.sin(ta)), "a", pos="left")
    c.segment((0, 0), ((B_OUT - 0.04) * math.cos(tb), (B_OUT - 0.04) * math.sin(tb)), color="ink", width=style.CTRL)
    c.label((0.55 * B_OUT * math.cos(tb), 0.55 * B_OUT * math.sin(tb)), "b", pos="left")
    c.label((0, 0), "I", pos="below right")
