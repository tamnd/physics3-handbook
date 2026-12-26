"""A1, Chapter 13, fig:exo-chance. The chance of a transit, p = R_star/a (eq:exo-chance), against the radius of the
orbit for a star like the Sun, on logarithmic axes, with a hot Jupiter at 0.05 au, Mercury, the Earth and Jupiter.

R_sun = 6.957e8 m and 1 au = 1.496e11 m (the text); the radii of the orbits from data/A1/planet-orbits. The frame
is in log10 units.

Numbers checked below: the Earth 0.0047, 1 in 215; the hot Jupiter 0.093, 1 in 11.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

import _a1_13 as s

RA = s.R_SUN / s.AU
A = {p["name"]: p["a"] for p in s.solar()}
assert abs(RA / A["Earth"] - 0.0047) < 0.00005 and round(A["Earth"] / RA) == 215
assert round(0.05 / RA) == 11
PTS = [("hot Jupiter", 0.05), ("Mercury", A["Mercury"]), ("Earth", A["Earth"]), ("Jupiter", A["Jupiter"])]

ALT = ("A graph of the chance that a planet transits its star, against the radius of its orbit, for a star like "
       "the Sun, both on logarithmic axes: the radius from 0.01 to 10 astronomical units, the chance from 10 to the "
       "minus 4 to 1. A straight line falls with slope minus 1. Dots mark a hot Jupiter at 0.05 astronomical units "
       "with a chance of 1 in 11, Mercury with 1 in 83, the Earth with 1 in 215 and Jupiter with 1 in 1100.")


@figure("a1-13-chance", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def chance(c):
    f = ph.Frame(c, (-2.0, 1.0), (-4.0, 0.0), box=(0, 0, 6.0, 3.4))
    f.axes("a", "p", "au", "", xticks=[-2, -1, 0, 1], xticklabels=["0.01", "0.1", "1", "10"],
           yticks=[-4, -3, -2, -1, 0], yticklabels=[r"10^{-4}", r"10^{-3}", r"10^{-2}", r"10^{-1}", "1"],
           grid=True)
    f.curve(lambda x: math.log10(RA) - x, -2.0, 1.0, color="accent", n=2)
    for name, a in PTS:
        x, y = math.log10(a), math.log10(RA / a)
        f.point(x, y, color="ink", r=2.0)
        n = round(a / RA)
        c.text(f(x, y), f"{name}, 1 in {n if n < 1000 else round(n, -2)}", pos="above right", size="footnotesize")
