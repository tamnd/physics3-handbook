"""F1, Chapter 12, fig:san-opera. The path of the neutrinos of OPERA from CERN to the Gran Sasso laboratory: the
straight chord of 730.5 km through the Earth (opera2012) and the surface of a sphere of radius 6371 km over it, drawn
to scale along the path and stretched 10 times in height. The depth at the middle, 10.5 km, is _f1_12.SAG.
"""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib.physics import dimension

from _f1_12 import L_OPERA, R_EARTH, SAG

ALT = ("A long straight line in the accent with an arrow runs from CERN at the left to Gran Sasso at the right, marked "
       "730.5 km under it. Over it a curved line, the surface of the Earth, rises from CERN to a highest point in the "
       "middle and falls to Gran Sasso; the region between the curve and the line is shaded light. At the middle a "
       "vertical double arrow "
       "between the line and the surface is marked 10.5 km. A note says that the heights are stretched 10 times.")

X0, X1 = 0.35, 4.95
Y0 = 0.55
STRETCH = 10.0


@figure("f1-12-opera", size=(FULL, 1.75), alt=ALT)
def opera(c):
    half = L_OPERA / 2e3                                    # km
    k = (X1 - X0) / (2 * half)                              # inches per km along the path
    xm = (X0 + X1) / 2

    def surf(s):                                            # s in km from the middle
        return Y0 + STRETCH * k * (math.sqrt(R_EARTH**2 - s**2) - math.sqrt(R_EARTH**2 - half**2))

    n = 120
    top = [(xm + k * s, surf(s)) for s in (-half + 2 * half * i / n for i in range(n + 1))]
    c.path(top, color=None, closed=True, fill=tint("muted", 0.9), layer=0)
    c.path(top, color="ink", width=style.VECTOR)
    c.arrow((X0, Y0), (X1, Y0), color="accent", width=style.CURVE)
    c.point((X0, Y0), r=2.2)
    c.point((X1, Y0), r=2.2)
    c.text((X0, Y0), "CERN", pos="below", gap=4)
    c.text((X1, Y0), "Gran Sasso", pos="below", gap=4)
    c.text((xm, Y0), f"{L_OPERA / 1e3:.1f} km", pos="below", gap=4)
    h = surf(0.0)
    assert abs((h - Y0) / (STRETCH * k) - SAG) < 1e-6
    dimension(c, (xm, Y0), (xm, h), label=None, ext=False)
    c.text((xm + 0.05, (Y0 + h) / 2), f"{SAG:.1f} km", pos="right", gap=2)
    s1 = 1.25 / k
    c.text((xm + k * s1, surf(s1)), "surface of the Earth", pos="above right", gap=3)
    c.text((X0 + 0.05, h + 0.2), "heights stretched 10 times", pos="right", color="mutedtext")
