"""A1, Chapter 10, fig:mwy-globulars-sky. The 157 globular clusters of the catalogue of Harris (harris1996, edition of
2010) on the whole sky, in galactic coordinates on the Mollweide projection (equal in area), with the longitude growing
to the left and l = 0 (the direction of the centre of the Galaxy, in Sagittarius) in the middle.

The positions are data/A1/globular-clusters (columns l_deg and b_deg). The circle of accent colour is the set of points
30 degrees from (l, b) = (0, 0); the clusters inside it are drawn in the accent colour. The cap inside the circle is
(1 - cos 30 degrees) / 2 = 6.7 % of the sky, and it holds 86 of the 157 clusters (55 %), as summary.csv says. M3 and
M13, the clusters of the worked example and of the text, are named.
"""

import math
import os

import numpy as np

import _a1_06 as k
from _a1_10 import DATA, rows
from phb.figlib import FULL, figure, style

GC = rows(os.path.join(DATA, "globular-clusters", "extract", "globular-clusters.csv"))
L = np.array([float(r["l_deg"]) for r in GC])
B = np.array([float(r["b_deg"]) for r in GC])
LR, BR = np.radians(L), np.radians(B)
SEP = np.degrees(np.arccos(np.clip(np.cos(BR) * np.cos(LR), -1, 1)))   # the angle from (0, 0)
IN = SEP < 30
CAP = (1 - math.cos(math.radians(30))) / 2
assert len(GC) == 157 and int(IN.sum()) == 86 and abs(CAP - 0.067) < 0.001
NAMED = {r["id"]: (float(r["l_deg"]), float(r["b_deg"])) for r in GC if r["id"] in ("NGC 5272", "NGC 6205")}
assert len(NAMED) == 2
XM, YM = 2 * math.sqrt(2), math.sqrt(2)

ALT = ("A map of the whole sky in galactic coordinates, an oval with the plane of the Milky Way along its middle and "
       "the centre of the Galaxy at its centre. The 157 globular clusters are dots. A circle of radius 30 degrees "
       "around the centre of the Galaxy holds 86 of them, drawn in colour; it covers 7 percent of the sky. The other "
       "71 dots are spread thinly over the rest of the sky. The clusters M3, near the north galactic pole, and M13 "
       "are named.")


def mw(lon, lat):
    """The point of the map of the longitude and latitude in degrees."""
    x, y = k.mollweide(lon, lat)
    return np.stack([np.atleast_1d(x), np.atleast_1d(y)], axis=1)


@figure("a1-10-globulars-sky", size=(FULL, 2.95), alt=ALT)
def globulars_sky(c):
    for b in (-60, -30, 30, 60):
        lon = np.linspace(-180, 180, 181)
        c.path(mw(lon, np.full_like(lon, b)), color="light", width=style.GRID)
    for l in (-120, -60, 0, 60, 120):
        lat = np.linspace(-90, 90, 91)
        c.path(mw(np.full_like(lat, l), lat), color="light", width=style.GRID)
    lon = np.linspace(-180, 180, 181)
    c.path(mw(lon, np.zeros_like(lon)), color="muted", width=style.CONSTR)
    t = np.linspace(0, 2 * math.pi, 241)
    c.path(np.stack([XM * np.cos(t), YM * np.sin(t)], axis=1), color="ink", width=style.AXIS, closed=True)
    # the circle 30 degrees from the centre: the points (cos 30, sin 30 cos t, sin 30 sin t) of the sphere
    s30, c30 = math.sin(math.radians(30)), math.cos(math.radians(30))
    ring = mw(np.degrees(np.arctan2(s30 * np.cos(t), c30)), np.degrees(np.arcsin(s30 * np.sin(t))))
    c.path(ring, color="accent", width=style.CURVE, closed=True)
    for p, inside in zip(mw(L, B), IN):
        c.point(tuple(p), color="accent" if inside else "ink", r=1.3)
    # f"M{3}": the plain name of the cluster would be read as the folder of the volume M3 in data/ and sims/
    for name, key, dx in ((f"M{3}", "NGC 5272", (-0.32, 0.14)), ("M13", "NGC 6205", (-0.32, 0.16))):
        p = mw(*NAMED[key])[0]
        c.segment(tuple(p), tuple(p + dx), color="ink", width=style.CTRL)
        c.text(tuple(p + dx), name, pos="left", gap=2)
    c.text((0, YM), "north galactic pole", pos="above", gap=3)
    c.text((0, -YM), "south galactic pole", pos="below", gap=3)
    c.label((-XM, 0), r"l = 180^\circ", pos="left", gap=3)
    c.label((XM, 0), r"l = 180^\circ", pos="right", gap=3)
    c.text((-1.95, 0.0), "plane of the Milky Way", pos="above", gap=2, size="small")
    c.label(tuple(ring[np.argmin(ring[:, 1])]), r"30^\circ", pos="below", gap=3, color="accent")
