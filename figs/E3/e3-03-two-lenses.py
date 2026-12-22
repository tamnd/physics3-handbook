"""E3, Chapter 3, fig:lns-two-lenses (ex:lns-two-lenses). Two thin lenses L_1 at x = 0 and L_2 at x = 20 mm, each
with f = 50 mm, units mm. A ray parallel to the axis at the height 8 mm is traced with the matrices of a thin lens and
of a gap: it reaches L_2 at 4.8 mm and leaves with the angle -0.256. It meets the axis at F', 18.75 mm behind L_2
(the back focal length). The effective focal length is 31.25 mm, so the second principal plane H' lies 31.25 mm in
front of F', 7.5 mm behind L_1, where the entering ray extended forward meets the leaving ray extended back. By
symmetry the first principal plane H lies 12.5 mm behind L_1. All these numbers are asserted.
"""

import numpy as np

from _e3_03 import W, axis, lens, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

F1 = F2 = 50.0
D = 20.0
Y0 = 8.0


def lens_m(f):
    return np.array([[1.0, 0.0], [-1.0 / f, 1.0]])


def gap_m(d):
    return np.array([[1.0, d], [0.0, 1.0]])


M = lens_m(F2) @ gap_m(D) @ lens_m(F1)
EFL = -1.0 / M[1, 0]
BFL = -M[0, 0] / M[1, 0]
H2_AT = D + BFL - EFL                 # the plane H' from L_1
N = gap_m(D) @ lens_m(F1)
h_l2, ang = (lens_m(F2) @ (N @ np.array([Y0, 0.0])))
assert round(EFL, 2) == 31.25 and round(BFL, 2) == 18.75 and round(H2_AT, 2) == 7.5
assert round(D - H2_AT, 2) == 12.5 and round(h_l2, 6) == 4.8 and round(ang, 6) == -0.256
# H by symmetry: a ray parallel to the axis from the right, traced the other way.
H1_AT = EFL - BFL
assert round(H1_AT, 2) == 12.5
FP = D + BFL
assert abs(h_l2 + ang * BFL) < 1e-12 and abs(h_l2 + ang * (H2_AT - D) - Y0) < 1e-12

ALT = ("Two converging lenses L1 and L2 on one axis, 20 millimetres apart. A ray parallel to the axis bends down at "
       "L1, bends again at L2 and meets the axis at F', 18.75 millimetres behind L2. Dashed lines extend the "
       "entering ray forward and the leaving ray back. They cross at the plane H', 7.5 millimetres behind L1 and "
       "31.25 millimetres in front of F'. The plane H lies 12.5 millimetres behind L1.")


@figure("e3-03-two-lenses", size=(W(1.0), 2.6), alt=ALT)
def two_lenses(c):
    c.view(-14.0, 46.0, -17.4, 14.6)
    axis(c, -13.5, 45.5)
    for x in (0.0, D):
        lens(c, x, 11.0, bulge=1.4)
    c.label((0.0, 11.0), "L_1", pos="above")
    c.label((D, 11.0), "L_2", pos="above")
    for x, name in ((H2_AT, "H'"), (H1_AT, "H")):
        c.segment((x, 0.0), (x, 11.0), color="muted", width=style.CTRL, dash="dashed")
        c.label((x, 11.0), name, pos="above")
    p1, p2, fp = np.array([0.0, Y0]), np.array([D, h_l2]), np.array([FP, 0.0])
    x_end = 45.0
    ray(c, (-13.0, Y0), p1, width=style.VECTOR, at=0.5)
    ray(c, p1, p2, width=style.VECTOR, at=0.6)
    ray(c, p2, (x_end, h_l2 + ang * (x_end - D)), width=style.VECTOR, at=0.45)
    meet = np.array([H2_AT, Y0])
    c.segment(p1, meet, color="accent", width=style.CTRL, dash="dashed")
    c.segment(p2, meet, color="accent", width=style.CTRL, dash="dashed")
    c.point(meet)
    c.point(fp, "F'", pos="above right")
    ph.dimension(c, (H2_AT, 0.0), (FP, 0.0), offset=-3.5)
    c.label((29.5, -3.5), r"31.25\ \mathrm{mm}", pos="below")
    ph.dimension(c, (0.0, -13.5), (H1_AT, -13.5), r"12.5\ \mathrm{mm}", offset=-1e-9, ext=False)
    ph.dimension(c, (D, -13.5), (FP, -13.5), r"18.75\ \mathrm{mm}", offset=-1e-9, ext=False)
    for x, y in ((0.0, -11.6), (D, -11.6), (H1_AT, 0.0), (FP, 0.0)):  # below the lenses, clear of the glass
        c.segment((x, y), (x, -13.9), color="muted", width=style.CONSTR)
