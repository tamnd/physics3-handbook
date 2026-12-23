"""S15, Chapter 1, fig:fan-ex-size (ex:fan-size). The force of the example to scale, 10 N for each unit: the
components F_x = 30 N along x and F_y = 40 N along y, dashed from one point; the force F = 50 N, drawn solid from the same point, and the angle theta between F_x and F. Dotted lines
complete the rectangle. A small pair of axes stands at the lower right.
"""

import numpy as np

from _s15_01a import SIZE_FX, SIZE_FY, dashed

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.045                      # units of the drawing for each newton
P = np.array([0.0, 0.0])

ALT = ("A dot with two dashed arrows from it: one to the right, marked F x equals 30 N, and one straight up and "
       "longer, marked F y equals 40 N. A solid arrow from "
       "the same dot, marked F equals 50 N, points up and to the right to the corner of the rectangle that dotted "
       "lines complete. An arc between the dashed arrow to the right and the solid arrow is marked theta. A small "
       "pair of axes, x and y, stands at the lower right.")


@figure("s15-01-ex-size", size=(3.1, 2.3), alt=ALT)
def ex_size(c):
    fx, fy = K * SIZE_FX, K * SIZE_FY
    tip = P + (fx, fy)
    dashed(c, P, P + (fx, 0.0), color="accent")
    dashed(c, P, P + (0.0, fy), color="accent")
    c.path([(fx, 0.0), tuple(tip)], color="muted", width=style.CONSTR, dash="dotted")
    c.path([(0.0, fy), tuple(tip)], color="muted", width=style.CONSTR, dash="dotted")
    ph.force(c, P, tip - P)
    c.angle(tuple(P), (fx, 0.0), tuple(tip), r"\theta", r=20)
    c.label((fx / 2, 0.0), r"F_x = 30\,\mathrm{N}", pos="below", gap=4, color="accent")
    c.label((0.0, fy / 2), r"F_y = 40\,\mathrm{N}", pos="left", gap=4, color="accent")
    c.label(tuple(P + 0.7 * (tip - P)), r"F = 50\,\mathrm{N}", pos="left", gap=6, color="accent")
    c.point(tuple(P))
    ph.coord_axes(c, (fx + 0.45, 0.0), length=0.35)
