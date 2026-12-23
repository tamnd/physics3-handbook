"""A1, Chapter 8, exr:hrd-visual-binary. A made-up visual binary whose orbit we see face on: the relative orbit of the
fainter star B around the brighter star A, with e = 0.5, a = 2.00 arcsec and P = 40.0 yr. The dots mark B every 5
years from periastron (time 0), placed by Kepler's equation (kepler of _a1_08). A sits at a focus. The reader measures
the major axis on the grid, 2a = 4.00 arcsec, and with the parallax 0.100 arcsec of the exercise finds a = 20 au and
m_A + m_B = 20^3 / 40^2 = 5.0 M_sun.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_08 as t

E, A, P = 0.5, 2.0, 40.0
assert abs((A / 0.100) ** 3 / P ** 2 - 5.0) < 1e-9


def place(time: float) -> tuple[float, float]:
    """(x, y) in arcsec of B at `time` years after periastron; periastron on the +x axis, motion counterclockwise."""
    ea = t.kepler(math.remainder(2 * math.pi * time / P, 2 * math.pi), E)
    return A * (math.cos(ea) - E), A * math.sqrt(1 - E * E) * math.sin(ea)


assert abs(place(0)[0] - 1.0) < 1e-9 and abs(place(20)[0] + 3.0) < 1e-9

ALT = ("A square grid with lines every half arcsecond, from minus 3.5 to 1.5 arcseconds across and minus 2 to 2 "
       "arcseconds up. An ellipse, longer across than up, runs from 1 arcsecond right of star A to 3 arcseconds "
       "left of it; star A, a large dot, sits at a focus, at the origin. Eight small dots on the ellipse mark star "
       "B at 0, 5, 10, 15, 20, 25, 30 and 35 years. The dots near star A, at 0, 5 and 35 years, are far apart, and "
       "the dots on the far side, at 15, 20 and 25 years, are close together.")


@figure("a1-08-exr-visual", size=(4.25, 3.2), aspect="auto", alt=ALT)
def exr_visual(c):
    f = ph.Frame(c, (-3.5, 1.5), (-2.0, 2.0), box=(0.0, 0.0, 3.5, 2.8))
    f.axes("x", "y", "''", "''", xticks=[-3, -2, -1, 0, 1], yticks=[-2, -1, 0, 1, 2], grid=False,
           over=(0.15, 0.12))
    for k in range(11):
        x = -3.5 + 0.5 * k
        c.path([f(x, -2), f(x, 2)], color="light", width=style.GRID)
    for k in range(9):
        y = -2 + 0.5 * k
        c.path([f(-3.5, y), f(1.5, y)], color="light", width=style.GRID)
    ts = np.linspace(0, P, 361)
    c.path([f(*place(x)) for x in ts], color="series1", width=style.CURVE, closed=True)
    c.point(f(0, 0), color="ink", r=3.0)
    c.label(f(0, 0), r"\mathrm{A}", pos="below left", gap=4, halo=True)
    for k in range(8):
        x, y = place(5.0 * k)
        c.point(f(x, y), color="series1", r=1.8)
        ang = math.degrees(math.atan2(y, x + 1.0))
        c.label(f(x, y), str(5 * k), pos=ang, gap=3, size="footnotesize", halo=True)
