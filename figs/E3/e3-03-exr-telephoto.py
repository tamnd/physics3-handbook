"""E3, Chapter 3, fig:lns-exr-telephoto (exr:lns-telephoto). A telephoto pair, units mm: a converging lens L_1 with
f_1 = 50 mm at x = 0 and a diverging lens L_2 with f_2 = -25 mm at x = 30 mm. A ray parallel to the axis at the height
12 mm is traced with the matrices of a thin lens and of a gap: it reaches L_2 at 4.8 mm, leaves with the angle -0.048
and meets the axis at F', 100 mm behind L_2 (asserted). The plane H' is not drawn: the exercise asks for it.
"""

import numpy as np

from _e3_03 import W, axis, lens, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

F1, F2, D, Y0 = 50.0, -25.0, 30.0, 12.0


def lens_m(f):
    return np.array([[1.0, 0.0], [-1.0 / f, 1.0]])


def gap_m(d):
    return np.array([[1.0, d], [0.0, 1.0]])


h2, ang = lens_m(F2) @ gap_m(D) @ lens_m(F1) @ np.array([Y0, 0.0])
BFL = -h2 / ang
assert round(h2, 6) == 4.8 and round(ang, 6) == -0.048 and round(BFL, 6) == 100.0
FP = D + BFL

ALT = ("Two lenses on one axis, 30 millimetres apart: a converging lens L1 on the left and a diverging lens L2 on "
       "the right. A ray parallel to the axis bends towards the axis at L1. It bends away from the axis at L2, so it "
       "falls more slowly, and it meets the axis far behind L2 at the point F'.")


@figure("e3-03-exr-telephoto", size=(W(0.85), 1.52), alt=ALT)
def telephoto(c):
    c.view(-17.0, 141.0, -25.0, 20.5)
    axis(c, -16.0, 140.0)
    lens(c, 0.0, 15.0, bulge=2.2)
    lens(c, D, 15.0, kind="concave", bulge=2.2)
    c.label((0.0, 15.0), "L_1", pos="above")
    c.label((D, 15.0), "L_2", pos="above")
    p1, p2 = np.array([0.0, Y0]), np.array([D, h2])
    x_end = 139.0
    ray(c, (-16.0, Y0), p1, width=style.VECTOR, at=0.55)
    ray(c, p1, p2, width=style.VECTOR, at=0.55)
    ray(c, p2, (x_end, h2 + ang * (x_end - D)), width=style.VECTOR, at=0.45)
    c.point((FP, 0.0), "F'", pos="above right")
    for x in (0.0, D):  # below the lenses, clear of the glass
        c.segment((x, -16.0), (x, -19.6), color="muted", width=style.CONSTR)
    ph.dimension(c, (0.0, -18.8), (D, -18.8), r"30\ \mathrm{mm}", offset=-1e-9, ext=False)
