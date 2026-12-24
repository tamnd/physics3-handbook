"""F4, Chapter 9, fig:lgd-exr-orbit. The inclination of a circular orbit that keeps the Sun, against its height.

From eq:lgd-precession with GM = 3.986004e14 m^3/s^2, R = 6378.137 km and J2 = 1.0826e-3, as in fig:lgd-precession:
cos i = -0.98565 / ((3/2) n J2 (R/a)^2) with a = R + h, for h from 200 km up to the height where cos i reaches -1,
5974 km (asserted). The dot is the orbit of ex:lgd-sun-sync, 800 km and 98.60 degrees (asserted). The thin line at
180 degrees is the limit of a retrograde orbit in the plane of the equator.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

GM, R, J2 = 3.986004e14, 6378.137e3, 1.0826e-3
SUN = 360 / 365.2422


def factor(h):
    a = R + h
    return math.degrees(1.5 * math.sqrt(GM / a ** 3) * J2 * (R / a) ** 2) * 86400


def inclination(h):
    return math.degrees(math.acos(-SUN / factor(h)))


HMAX = (R + 800e3) * (factor(800e3) / SUN) ** (1 / 3.5) - R
assert round(HMAX / 1e3) == 5974 and abs(factor(HMAX) - SUN) < 1e-9
assert round(inclination(800e3), 2) == 98.60
H = np.linspace(200e3, HMAX, 600)
I = [inclination(h) for h in H]

ALT = ("The inclination of an orbit that turns once a year with the Sun, from 90 to 180 degrees, against the height "
       "from 0 to 7000 kilometres. The highlighted curve starts near 96 degrees at 200 kilometres, rises slowly "
       "through a dot at 800 kilometres and 98.60 degrees, then ever faster, and meets a thin line at 180 degrees "
       "near 6000 kilometres, where it ends.")


@figure("f4-09-exr-orbit", size=(FULL * 0.62, 2.0), alt=ALT)
def exr_orbit(c):
    f = ph.Frame(c, (0, 7000), (90, 185), box=(0, 0, 2.6, 1.6))
    f.axes("h", "i", "\\mathrm{km}", "{}^\\circ", xticks=[0, 2000, 4000, 6000], yticks=[90, 120, 150, 180],
           grid=False, xat=90, yat=0)
    c.path([f(0, 180), f(7000, 180)], color="ink", width=style.CONSTR)
    f.curve(([h / 1e3 for h in H], I), color="accent", width=style.CURVE)
    c.point(f(800, inclination(800e3)), color="ink", r=1.7)
    c.label(f(800, inclination(800e3)), "98.60^\\circ", pos="above", size="small", gap=3)
