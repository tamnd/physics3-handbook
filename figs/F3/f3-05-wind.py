"""F3, Chapter 5, fig:grd-wind. The wind near the ground round a low in the northern hemisphere.

A model of the pressure, p = 996 + 20 (1 - exp(-(x^2/a^2 + y^2/b^2))) hPa with a = 600 km and b = 450 km: 996 hPa at
the centre, with the isobars of 1000, 1004, 1008 and 1012 hPa round it (grey lines, every 4 hPa). The wind at each
point of a grid is the wind along the isobars (the gradient of p turned a quarter turn anticlockwise, as for the
air round a low in the north) turned a further 20 degrees in toward the low, with a speed that grows with |grad p|,
so it is fastest where the isobars are closest together. The largest speed on the map is scaled to 15 m/s, and a key
arrow gives 10 m/s.
"""

import math

import numpy as np
from _f3_05 import arrow_grid, contours, grad, sample

from phb.figlib import WIDE, figure, style

A_KM, B_KM = 600.0, 450.0
BOX = (-1000.0, 1000.0, -800.0, 800.0)
LEVELS = [1000, 1004, 1008, 1012]
TURN = math.radians(20.0)                   # the turn in toward the low


def p(x, y):
    return 996.0 + 20.0 * (1.0 - math.exp(-(x * x / A_KM**2 + y * y / B_KM**2)))


GRID = sample(p, BOX, 160)
XS = np.arange(-750.0, 760.0, 250.0)
YS = np.arange(-675.0, 700.0, 225.0)
GMAX = max(math.hypot(*grad(p, x, y)) for x in XS for y in YS)
K = 15.0 / GMAX                             # m/s per (hPa/km)
SCALE = 7.5                                 # km of the map per m/s


def wind(x, y):
    gx, gy = grad(p, x, y)
    c, s = math.cos(math.pi / 2 + TURN), math.sin(math.pi / 2 + TURN)
    return K * np.array([c * gx - s * gy, s * gx + c * gy])


# anticlockwise round the low and a little in toward it: at a point east of the centre the wind blows north and west
w = wind(400.0, 0.0)
assert w[1] > 0 and w[0] < 0 and abs(math.degrees(math.atan2(-w[0], w[1])) - 20.0) < 1e-6
assert abs(p(0, 0) - 996.0) < 1e-12

ALT = ("A weather map of a low. Four grey oval lines of equal pressure surround the centre, marked L for the low, "
       "at 1000, 1004, 1008 and 1012 hectopascals; the pressure at the centre is 996. Arrows on a grid show the "
       "wind. They go round the low anticlockwise, close to the lines but turned a little in toward the centre. "
       "The arrows are longest between the lines that are closest together, and short near the centre and far "
       "out from it. A key arrow in a corner gives the length for 10 metres per second.")


@figure("f3-05-wind", size=(WIDE, 3.3), alt=ALT)
def wind_map(c):
    c.view(*BOX)
    contours(c, GRID, LEVELS, color="muted", width=style.VECTOR)
    for lev in LEVELS:                      # each value on its line at x = 150 km, between two columns of arrows
        yl = -B_KM * math.sqrt(-math.log(1 - (lev - 996) / 20) - (150.0 / A_KM) ** 2)
        assert abs(p(150.0, yl) - lev) < 1e-9
        c.label((150.0, yl), rf"{lev}\,\mathrm{{hPa}}" if lev == 1012 else rf"{lev}", pos="center", size="scriptsize",
                color="mutedtext", halo=True)
    x0, x1, y0, y1 = BOX
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.CONSTR, closed=True)
    arrow_grid(c, wind, XS, YS, scale=SCALE, cap=200.0, least=45.0,
               skip=lambda x, y: math.hypot(x, y) < 130 or (x < -600 and y > 400))
    c.label((0.0, 0.0), r"\mathrm{L}", pos="center", size="large", halo=True)
    c.label((0.0, -70.0), r"996", pos="below", size="footnotesize", halo=True)
    # the key: 10 m/s, and the scale of the map
    c.path([(-950.0, 720.0), (-950.0 + 10 * SCALE, 720.0)], color="ink", width=style.VECTOR, arrow="->")
    c.label((-950.0 + 5 * SCALE, 720.0), r"10\,\mathrm{m/s}", pos="below", size="footnotesize", gap=3)
    c.path([(-950.0, 560.0), (-450.0, 560.0)], color="ink", width=style.VECTOR)
    for xe in (-950.0, -450.0):
        c.path([(xe, 535.0), (xe, 585.0)], color="ink", width=style.VECTOR)
    c.label((-700.0, 560.0), r"500\,\mathrm{km}", pos="below", size="footnotesize", gap=3)
