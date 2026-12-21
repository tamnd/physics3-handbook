"""A1, Chapter 1, fig:sky-hipparchus. Spica and the autumn equinox A on the ecliptic at the times of Timocharis (about
280 BCE, top) and of Hipparchus (about 130 BCE, bottom).

A map of the sky to the south, east on the left, in degrees along and across the ecliptic. Spica keeps its place: its
ecliptic latitude, -2.05 degrees, comes from the J2000 place of the Bright Star Catalogue (stars() of _a1_01) and the
obliquity 23.44 degrees. The equinox A, where the celestial equator crosses the ecliptic at the angle 23.44 degrees,
is 8 degrees east of Spica in the measure of Timocharis and 6 degrees in that of Hipparchus (ptolemy1998). The shift,
150 years at 50.288 arcseconds a year, is 2.10 degrees (ex:sky-hipparchus-shift). The equator is drawn straight, as
it is near the crossing.
"""

import math

import _a1_01 as k

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

EPS = 23.44
SPICA = k.star_by_name("Spica")


def ecl_lat(ra: float, dec: float, eps: float = 23.4393) -> float:
    a, d, e = (math.radians(v) for v in (ra, dec, eps))
    return math.degrees(math.asin(math.sin(d) * math.cos(e) - math.cos(d) * math.sin(e) * math.sin(a)))


BETA = ecl_lat(SPICA["ra_deg"], SPICA["dec_deg"])
assert abs(BETA + 2.05) < 0.01
assert abs(150 * 50.288 / 3600 - 2.10) < 0.005 and abs((8 - 6) - 2.10) < 0.15

X0, X1 = -12.5, 3.5            # the map: x = minus the ecliptic longitude from Spica (east on the left), in degrees
YLO, YHI = -3.3, 2.4           # the band of each row about its ecliptic
ROWS = [(0.0, "Timocharis, about 280 BCE", 8.0), (-8.6, "Hipparchus, about 130 BCE", 6.0)]

ALT = ("Two strips of the sky to the south, east on the left, one above the other. In each a dashed line is the "
       "ecliptic and a second dashed line, the celestial equator, crosses it at the autumn equinox A at an angle of "
       "23.44 degrees. Spica is a star 2 degrees below the ecliptic, at the same place in both strips. Top, at the "
       "time of Timocharis, about 280 BCE: A is about 8 degrees east of Spica. Bottom, at the time of Hipparchus, "
       "about 130 BCE: A is about 6 degrees east of Spica. The equinox has moved west along the ecliptic by about 2 "
       "degrees.")


def equator_pts(xa: float, y0: float):
    """The equator through A at (xa, y0), clipped to the band of the row: north of the ecliptic to the east (left)."""
    t = math.tan(math.radians(EPS))
    xs = [max(X0, xa - (YHI) / t), min(X1, xa - YLO / t)]
    return [(x, y0 - t * (x - xa)) for x in xs]


@figure("a1-01-hipparchus", size=(WIDE, 3.3), alt=ALT)
def hipparchus(c):
    c.view(X0 - 0.3, X1 + 2.8, ROWS[1][0] + YLO - 0.4, YHI + 1.0)
    for y0, who, d in ROWS:
        xa = -d
        c.text((X0, y0 + YHI + 0.35), who, pos="right", gap=0)
        k.ecliptic(c, [(X0, y0), (X1, y0)])
        for x in range(math.ceil(X0), math.floor(X1) + 1):
            c.tick((x, y0), (0, 1), length=2.0, color="muted")
        k.equator(c, equator_pts(xa, y0))
        c.point((xa, y0), color="ink", r=2.0)
        c.label((xa, y0), "A", pos="above", gap=4, halo=True)
        c.path([(0, y0), (0, y0 + BETA)], color="muted", width=style.CONSTR, dash="dotted")
        k.star(c, (0, y0 + BETA), SPICA["vmag"])
        c.text((0, y0 + BETA), "Spica", pos="right", gap=5)
        ph.dimension(c, (xa, y0 + 1.25), (0, y0 + 1.25), rf"\approx {d:.0f}^\circ", offset=0)
        c.text((X1, y0), "ecliptic", pos="right", gap=3, color="accent")
    c.text(equator_pts(-8.0, 0.0)[1], "celestial equator", pos="right", gap=2)
    # the place of A at the time of Timocharis, carried down to the second row
    yb = ROWS[1][0]
    ya = yb - 2.0
    c.path([(-8.0, -0.3), (-8.0, YLO)], color="muted", width=style.CONSTR, dash="dotted")
    c.path([(-8.0, yb + YHI), (-8.0, ya)], color="muted", width=style.CONSTR, dash="dotted")
    c.arrow((-8.0, ya), (-6.0, ya), color="accent", width=1.0)
    c.label((-7.0, ya), r"\approx 2^\circ", pos="below", gap=2)
    c.text((-5.8, ya), "west", pos="right", gap=2, color="accent")
    k.compass(c, (X1 + 1.3, yb + YLO + 0.2))
