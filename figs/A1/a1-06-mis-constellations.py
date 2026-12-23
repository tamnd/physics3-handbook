"""A1, Chapter 6, fig:dst-mis-constellations. Two constellations seen side on: the distance of each of their stars
against its place on the sky from east (left) to west (right), with the parallaxes of Hipparcos (van Leeuwen 2007;
V from ESA 1997; data/A1/nearby-stars). The place is the offset in right ascension from the middle of the figure,
times the cosine of its declination, in degrees.

(a) Orion: nine stars from Bellatrix at 77 pc to Hatysa at 714 pc. (b) The Big Dipper: Merak, Phecda, Megrez,
Alioth and Mizar lie between 24 and 27 pc, Dubhe at 38 pc and Alkaid at 32 pc. The dot of a star grows with its
brightness on the sky. The bars span the distances for the parallax plus and minus its standard error.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_01 as k
import _a1_06 as t

ORION = t.hipparcos("orion")
DIPPER = t.hipparcos("dipper")
assert len(ORION) == 9 and len(DIPPER) == 7
DO = {r["name"]: t.distance(r["plx_mas"]) for r in ORION}
DD = {r["name"]: t.distance(r["plx_mas"]) for r in DIPPER}
assert round(min(DO.values())) == 77 and round(max(DO.values())) == 714
assert all(24 < DD[n] < 27 for n in ("Merak", "Phecda", "Megrez", "Alioth", "Mizar"))
assert round(DD["Dubhe"]) == 38 and round(DD["Alkaid"]) == 32

# (stars, title, centre RA and Dec in degrees, x range, distance range, y ticks, sides of the names)
PANELS = {
    "orion": (ORION, "Orion", (83.8, 0.0), (-7.0, 7.0), (0.0, 900.0), [0, 200, 400, 600, 800],
              {"Betelgeuse": "below", "Rigel": "right", "Bellatrix": "right", "Saiph": "above left", "Meissa": "right",
               "Mintaka": "right", "Alnilam": "left", "Alnitak": "above", "Hatysa": "right"}),
    "dipper": (DIPPER, "Big Dipper", (186.0, 56.0), (-14.0, 14.0), (0.0, 45.0), [0, 10, 20, 30, 40],
               {"Dubhe": "above", "Merak": "below", "Phecda": "below", "Megrez": "above", "Alioth": "above",
                "Mizar": "below", "Alkaid": "above"}),
}
BOX = (0.0, 0.0, 2.2, 2.4)

ALT = ("Two graphs of the distance of the stars of a constellation, in parsecs, against their place on the sky from "
       "east on the left to west on the right. Left, Orion: Bellatrix at 77 parsecs, Betelgeuse at 153, Saiph at "
       "198, Mintaka at 212, Alnitak at 226, Rigel at 265, Meissa at 337, Alnilam at 606 and Hatysa at 714, with "
       "error bars that reach about 830 parsecs for Alnilam. Right, the Big Dipper on a scale up to 45 parsecs: "
       "five stars between 24 and 27 parsecs, Alkaid at 32 and Dubhe at 38, with small error bars.")


def offset(r: dict, centre: tuple[float, float]) -> float:
    """The place of a star on the sky east (negative) or west (positive) of the centre, in degrees."""
    return -(r["ra_deg"] - centre[0]) * math.cos(math.radians(centre[1]))


def panel(c, key: str):
    rows, title, centre, xr, yr, yt, sides = PANELS[key]
    f = ph.Frame(c, xr, yr, box=BOX)
    f.axes("", r"d", "", "pc", xticks=[], yticks=yt, over=(0.12, 0.12))
    c.text(f(xr[0], yr[0]), "east", pos="below right", gap=3, size="footnotesize", color="muted")
    c.text(f(xr[1], yr[0]), "west", pos="below left", gap=3, size="footnotesize", color="muted")
    c.text(f((xr[0] + xr[1]) / 2, yr[1]), title, pos="above", gap=2)
    for r in rows:
        x = offset(r, centre)
        d, near, far = t.d_range(r["plx_mas"], r["e_plx_mas"])
        t.bar(c, f(x, near), f(x, far), color="ink")
        c.point(f(x, d), color="ink", r=k.star_r(r["vmag"]))
        c.text(f(x, d), r["name"], pos=sides[r["name"]], gap=k.star_r(r["vmag"]) + 1.8, size="footnotesize",
               halo=True)


@figure("a1-06-mis-constellations", size=(5.3, 2.9), panels=2, share=False, aspect="auto", alt=ALT)
def mis_constellations(a, b):
    panel(a, "orion")
    panel(b, "dipper")
