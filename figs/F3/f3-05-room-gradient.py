"""F3, Chapter 5, fig:grd-room-gradient. The isotherms of the room of ex:grd-room-gradient and the gradient at P.

T = T0 + a x - b y^2 with T0 = 18.0 C, a = 1.2 K/m and b = 0.30 K/m^2, in a room from the window at x = 0 to the
heater at x = 5.0 m, between the side walls at y = -2.0 m and y = 2.0 m. Grey bands with an isotherm every 0.5 C. At
P = (2.0 m, 1.0 m): T = 20.1 C and grad T = (1.2, -0.60) K/m (asserted), drawn at 0.8 m of the map per K/m, and the
heat flow along -grad T in the accent, with the right angle to the isotherm through P (solid).
"""

import numpy as np
from _f3_05 import contours, level_label, sample, shade

from phb.figlib import WIDE, figure, style

T0, A, B = 18.0, 1.2, 0.30
BOX = (0.0, 5.0, -2.0, 2.0)
P = np.array([2.0, 1.0])
SCALE = 0.8                                    # m of the map per K/m


def T(x, y):
    return T0 + A * x - B * y * y


GT = np.array([A, -2 * B * P[1]])
assert abs(T(*P) - 20.1) < 1e-9 and np.allclose(GT, (1.2, -0.60))
assert abs(np.hypot(*GT) - 1.342) < 5e-4
LEVELS = [16.5 + 0.5 * k for k in range(15)]   # 16.5 to 23.5 C
GRID = sample(T, BOX, 100)

ALT = ("A map of a long room seen from above, with a window in the middle of the left wall and a heater at the right "
       "wall, shaded in grey, darker toward the heater. The lines of equal temperature, half a degree apart, are "
       "curves that bulge toward the window, bending back toward the heater near the two side walls. At a point P "
       "in the upper half of the room, a black arrow grad T points to the right and a little down, at a right angle "
       "to the line through P. A coloured arrow minus grad T points the other way: to the left, toward the "
       "window, and a little up, toward the side wall.")


@figure("f3-05-room-gradient", size=(WIDE, 2.9), alt=ALT)
def room_gradient(c):
    lines = shade(c, GRID, LEVELS, width=style.CONSTR)
    x0, x1, y0, y1 = BOX
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.CURVE, closed=True)
    c.path([(0.0, -1.0), (0.0, 1.0)], color="white", width=2.4)
    for dx in (-0.04, 0.04):
        c.path([(dx, -1.0), (dx, 1.0)], color="ink", width=style.CONSTR)
    c.path([(5.0, -0.9), (4.88, -0.9), (4.88, 0.9), (5.0, 0.9)], color="ink", width=style.VECTOR, closed=True,
           fill="white")
    c.text((0.08, -1.15), "window", pos="below right", size="footnotesize", halo=True)
    c.text((4.82, -1.0), "heater", pos="below left", size="footnotesize", halo=True)
    for lev, near in ((17.0, (1.0, -1.5)), (20.0, (2.4, -1.9)), (23.0, (4.2, -1.6))):
        level_label(c, lines[lev], rf"{lev:.0f}", near)
    t = np.array([-GT[1], GT[0]]) / np.hypot(*GT)
    contours(c, GRID, [T(*P)], color="ink", width=style.VECTOR)
    c.right_angle(P, P + t, P + GT)
    c.path([P, P + SCALE * GT], color="ink", width=style.VECTOR, arrow="->")
    c.label(P + SCALE * GT, r"\nabla T", pos="below right")
    c.path([P, P - SCALE * GT], color="accent", width=style.CURVE, arrow="->")
    c.label(P - SCALE * GT, r"-\nabla T", pos="above left", color="accent", halo=True)
    c.point(P)
    c.label(P, r"\mathrm{P}", pos="below left", halo=True)
    c.label((x0, 0.0), "x = 0", pos="left", size="footnotesize")
    c.label((x1, y1), "y = 2.0\\ \\mathrm{m}", pos="above left", size="footnotesize")
    c.label((x1, y0), "y = -2.0\\ \\mathrm{m}", pos="below left", size="footnotesize")
