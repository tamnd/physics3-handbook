"""M3, Chapter 5, fig:orb-apsidal. The apsidal angle psi, from a near point to the next far point, against the power
n of the force -k r^n. The curve is the nearly circular value 180/sqrt(n + 3) degrees; the dots are orbits that swing
from r1 to r2 = 3 r1, from the integral of @eq:orb-psi-integral. Only n = -2 (180 degrees) and n = 1 (90 degrees)
give the same angle for both, as Bertrand's theorem says."""

import math

import numpy as np

import _m3_05 as k
from phb.figlib import figure, style
from phb.figlib import physics as ph

NS = [-2.5, -2.0, -1.5, -1.0, -0.5, 0.0, 0.5, 1.0, 1.5]
WIDE_ = [math.degrees(k.psi(n, 1.0, 3.0)) for n in NS]
assert round(WIDE_[3], 1) == 124.3 and round(WIDE_[0], 1) == 259.9 and round(WIDE_[5], 1) == 101.6
ALT = ("A graph of the apsidal angle in degrees, from 0 to 360, against the power n from minus 3 to 1.5. A curve "
       "falls from high on the left, through 180 degrees at n = minus 2 and 90 degrees at n = 1. Dots for wide "
       "orbits lie close to the curve, below it to the right of n = minus 2 and above it to the left, and on it at "
       "n = minus 2 and n = 1.")


@figure("m3-05-apsidal", size=(3.8, 2.4), aspect="auto", alt=ALT)
def apsidal(a):
    f = ph.Frame(a, (-3, 1.6), (0, 360), box=(0, 0, 3.2, 2.0))
    f.axes("n", r"\psi", yunit="deg", xticks=[-3, -2, -1, 0, 1], yticks=[0, 90, 180, 270, 360])
    f.curve(lambda n: 180 / math.sqrt(n + 3), -2.75, 1.6, color="series1", width=style.CURVE)
    for n, p in zip(NS, WIDE_):
        f.point(n, p, color="series2", r=2.0)
    a.text(f(-2.0, 180), "Kepler", pos="above right", gap=3)
    a.text(f(1.0, 90), "spring", pos="above right", gap=3)
