"""F3, Chapter 5, fig:grd-spring-2d. The force of springs in two directions as -grad U, from ex:grd-spring.

The ball is at r = (0.030 m, 0.040 m), shown in cm. (a) k_x = k_y = 40 N/m: U = 20 (x^2 + y^2) J with x, y in m, level
curves are circles, and F = (-1.2, -1.6) N points straight at O. (b) k_x = 40 N/m and k_y = 160 N/m: the level
curves are ellipses with half the size along y, F = (-1.2, -6.4) N = 6.512 N at -100.6 degrees, while O lies at
-126.9 degrees from the ball (asserted). Both panels show the level curves of U at the same values, as grey bands
(darker is larger), and the level curve through the ball (solid). The forces are drawn at 0.6 cm per N.
"""

import math

import numpy as np
from _f3_05 import contours, sample, shade

from phb.figlib import FULL, figure, style

R = np.array([3.0, 4.0])                    # cm
KX = 40.0
SCALE = 0.6                                  # cm of the drawing per N
BOX = (-6.0, 6.0, -5.0, 5.5)
LEVELS = [0.01, 0.025, 0.05, 0.08, 0.12, 0.17, 0.23]   # J


def U(kx, ky):
    return lambda x, y: 0.5 * (kx * (x / 100) ** 2 + ky * (y / 100) ** 2)


def F(kx, ky):
    return np.array([-kx * R[0] / 100, -ky * R[1] / 100])


assert np.allclose(F(40, 40), (-1.2, -1.6)) and np.allclose(F(40, 160), (-1.2, -6.4))
_f = F(40, 160)
assert abs(np.hypot(*_f) - 6.512) < 5e-4 and abs(math.degrees(math.atan2(_f[1], _f[0])) + 100.6) < 0.05
assert abs(math.degrees(math.atan2(-R[1], -R[0])) + 126.9) < 0.05

ALT = ("Two maps of the potential energy of a ball held by springs to a centre O, shaded grey, darker where the "
       "energy is larger. (a) The springs are the same in each direction: the level curves are circles about O. "
       "At the ball, up and to the right of O, a coloured arrow F points straight at O, at a right angle to the "
       "circle through the ball. (b) The springs are four times as stiff up and down: the level curves are "
       "ellipses, flat along the x axis. At the same point a longer coloured arrow F points mostly down, at a "
       "right angle to the ellipse through the ball, and a dashed line from the ball to O shows that the force "
       "does not point at O.")


def panel(c, kx, ky, cap):
    u = U(kx, ky)
    grid = sample(u, BOX, 120)
    shade(c, grid, LEVELS, width=style.CONSTR)
    x0, x1, y0, y1 = BOX
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.AXIS, closed=True)
    contours(c, grid, [u(*R)], color="ink", width=style.VECTOR)
    f = F(kx, ky)
    tip = R + SCALE * f
    if ky != kx:
        c.path([R, (0, 0)], color="ink", width=style.CTRL, dash="dashed")
    t = np.array([-f[1], f[0]])
    c.right_angle(R, R + t, tip)
    c.path([R, tip], color="accent", width=style.CURVE, arrow="->")
    c.label(tip, r"\mathbf{F}", pos="left" if ky != kx else "below right", color="accent", halo=True)
    c.point(R)
    c.point((0, 0))
    c.label((0, 0), r"\mathrm{O}", pos="below left", halo=True)
    c.caption = cap


@figure("f3-05-spring-2d", size=(FULL, 2.6), panels=2, alt=ALT)
def spring_2d(a, b):
    panel(a, KX, KX, "the same stiffness")
    panel(b, KX, 4 * KX, "four times as stiff along $y$")
