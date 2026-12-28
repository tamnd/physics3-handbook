"""M3, Chapter 4, fig:noe-bowl-ueff. The effective potential of @eq:noe-bowl-ueff per unit mass for the marble of
@ex:noe-bowl, against theta from 15 to 80 degrees. The level line of its energy meets the curve at 24.5 and 60
degrees; the dot marks the minimum, at 38 degrees."""

import math

import numpy as np

import _m3_04 as k
from phb.figlib import figure, style
from phb.figlib import physics as ph

U = lambda d: k.bowl_ueff(math.radians(d))
DMIN = math.degrees(k.bisect(lambda th: math.sin(th) ** 4 / math.cos(th) - k.LZ ** 2 / (k.G * k.R ** 3), 0.1, 1.4))
DLOW = math.degrees(k.TH_LOW)
E = U(60.0)
assert abs(DMIN - 38.06) < 0.05 and abs(DLOW - 24.5) < 0.05
ALT = ("A graph of the effective potential per unit mass, from minus 1 to 0.6 joules per kilogram, against the "
       "angle from 15 to 80 degrees. The curve falls steeply from the left, has a minimum near 38 degrees, and rises "
       "gently to the right. A level line at about minus 0.56 meets it at 24.5 and 60 degrees.")


@figure("m3-04-bowl-ueff", size=(3.6, 2.4), alt=ALT)
def bowl_ueff(a):
    f = ph.Frame(a, (15, 80), (-1.0, 0.6), box=(0, 0, 3.0, 2.0))
    f.axes(r"\theta", r"U_\mathrm{eff}/m", xunit="deg", yunit="J/kg", xticks=[20, 40, 60, 80],
           yticks=[-1.0, -0.5, 0, 0.5])
    f.curve(U, 15.5, 80, color="series1", width=style.CURVE)
    f.curve((np.array([DLOW, 60.0]), np.array([E, E])), color="series2", width=style.VECTOR, dash="dashed")
    f.point(DLOW, E, color="series2")
    f.point(60.0, E, color="series2")
    f.point(DMIN, U(DMIN), color="ink")
    a.label(f(DLOW, E), r"24.5^\circ", pos="below left", gap=3, size="footnotesize", color="mutedtext")
    a.label(f(60.0, E), r"60^\circ", pos="above right", gap=3, size="footnotesize", color="mutedtext")
    a.label(f(DMIN, U(DMIN)), r"38^\circ", pos="below", gap=3, size="footnotesize", color="mutedtext")
