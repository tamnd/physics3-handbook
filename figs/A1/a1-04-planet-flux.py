"""A1, Chapter 4, fig:tel-planet-flux. The flux of the Sun at the eight planets against their distance from the Sun,
on log axes: the line F = F_earth (1 au / r)^2 (eq:tel-inverse-square) with F_earth = 1361 W/m^2, and each planet at
its mean distance a, with a bar from its perihelion to its aphelion.

The distances are those of data/A1/planet-orbits (JPL, Standish and Williams). On log axes the inverse square is a
straight line of slope -2: each factor of 10 in distance is a factor of 100 in flux. The program checks the numbers
of the text: 586 W/m^2 at Mars, 1.51 W/m^2 at Neptune, and a ratio of about 6000 from Mercury to Neptune.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

import _a1_04 as t

P = t.planets()
BY = {p["planet"]: p for p in P}
assert len(P) == 8
assert round(t.flux_at(1.524)) == 586 and round(t.flux_at(30.07), 2) == 1.51
assert 5900 < t.flux_at(BY["Mercury"]["a_au"]) / t.flux_at(BY["Neptune"]["a_au"]) < 6100
assert round(t.flux_at(BY["Mars"]["a_au"])) == 586 and round(t.flux_at(BY["Neptune"]["a_au"]), 2) == 1.51

X0, X1 = math.log10(0.25), math.log10(50)
Y0, Y1 = 0.0, math.log10(30000)
XT = [0.3, 1, 3, 10, 30]
POS = {"Mercury": "above right", "Venus": "above right", "Earth": "above right", "Mars": "above right",
       "Jupiter": "above right", "Saturn": "above right", "Uranus": "above right", "Neptune": "above right"}

ALT = ("A graph on log axes of the flux of the Sun, from 1 to 30000 watts per square metre, against the distance "
       "from the Sun, from 0.25 to 50 astronomical units. A straight line falls with slope minus 2, through 1361 "
       "watts per square metre at 1 astronomical unit. The eight planets sit on the line from Mercury, at about "
       "9000, to Neptune, at about 1.5, each with a short bar along the line from its nearest to its farthest "
       "distance; the bar of Mercury is the longest.")


@figure("a1-04-planet-flux", size=(WIDE, 2.8), aspect="auto", alt=ALT)
def planet_flux(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1))
    f.axes("r", "F", "au", "W/m^2", xticks=[math.log10(x) for x in XT],
           xticklabels=[f"{x:g}" for x in XT], yticks=[0, 1, 2, 3, 4],
           yticklabels=["1", "10", "100", "1000", r"10^4"], over=(0.12, 0.25))
    for dec in range(-1, 2):
        for m in range(2, 10):
            x = dec + math.log10(m)
            if X0 < x < X1:
                c.tick(f(x, Y0), (0, 1), length=1.8)
    for dec in range(0, 5):
        for m in range(2, 10):
            y = dec + math.log10(m)
            if y < Y1:
                c.tick(f(X0, y), (1, 0), length=1.8)
    c.curve(f.pts([X0, X1], [math.log10(t.flux_at(10 ** X0)), math.log10(t.flux_at(10 ** X1))]))
    for p in P:
        lo, hi = p["perihelion_au"], p["aphelion_au"]
        c.path([f(math.log10(lo), math.log10(t.flux_at(lo))), f(math.log10(hi), math.log10(t.flux_at(hi)))],
               color="ink", width=2.2)
        q = f(math.log10(p["a_au"]), math.log10(t.flux_at(p["a_au"])))
        c.point(q, color="ink", r=1.8)
        c.text(q, p["planet"], pos=POS[p["planet"]], gap=3, halo=True)
