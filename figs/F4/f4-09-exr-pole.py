"""F4, Chapter 9, fig:lgd-exr-pole. The north geomagnetic pole and the north dip pole from 1900 to 2025.

A map centred on the North Pole (cross), with the distance from it proportional to the colatitude and the longitude
as the angle (0 degrees down, 90 W to the left), out to 68 N; thin circles at 70 N and 80 N and meridians every 30
degrees. Accent dots: the geomagnetic pole of each of the 26 models of IGRF-14 (coefficients() of _f4_09), the point
where -g of the degree 1 meets the sphere, from 78.61 N, 68.79 W in 1900 to 80.79 N, 72.76 W in 2025, 254 km apart
(asserted). Ink dots: the dip pole, where H = 0 in the whole model on the sphere r = a, found by a grid search and
refined on smaller grids, from 70.05 N, 95.97 W in 1900 to 85.70 N, 138.78 E in 2025, 2524 km apart (asserted).
"""

import math

import numpy as np
from _f4_09 import coefficients, field

from phb.figlib import figure, style

YEARS = list(range(1900, 2026, 5))
RMAX = 22.0


def geomagnetic(y):
    g, h = coefficients(f"{y}.0")
    b = math.sqrt(g[(1, 0)] ** 2 + g[(1, 1)] ** 2 + h[(1, 1)] ** 2)
    return 90 - math.degrees(math.acos(-g[(1, 0)] / b)), math.degrees(math.atan2(-h[(1, 1)], -g[(1, 1)]))


def horizontal(g, h, lat, lon):
    br, bt, bp = field(g, h, np.radians(90 - lat), np.radians(lon))
    return np.hypot(bt, bp)


def dip(y):
    g, h = coefficients(f"{y}.0")
    la, lo = np.meshgrid(np.arange(60, 90, 0.5), np.arange(-180, 180, 1.0), indexing="ij")
    k = np.unravel_index(np.argmin(horizontal(g, h, la, lo)), la.shape)
    c, s = (la[k], lo[k]), 1.0
    for _ in range(14):
        la, lo = np.meshgrid(c[0] + s * np.linspace(-1, 1, 21), c[1] + 4 * s * np.linspace(-1, 1, 21), indexing="ij")
        la = np.minimum(la, 89.999)
        v = horizontal(g, h, la, lo)
        k = np.unravel_index(np.argmin(v), v.shape)
        c, s = (float(la[k]), float(lo[k])), s * 0.3
    return c[0], (c[1] + 180) % 360 - 180


def apart(p, q):
    a1, o1, a2, o2 = map(math.radians, (*p, *q))
    return 6371.2 * math.acos(math.sin(a1) * math.sin(a2) + math.cos(a1) * math.cos(a2) * math.cos(o1 - o2))


GEO = [geomagnetic(y) for y in YEARS]
DIP = [dip(y) for y in YEARS]
assert all(abs(u - v) < 0.01 for u, v in zip(GEO[0] + GEO[-1], (78.61, -68.79, 80.79, -72.76)))
assert all(abs(u - v) < 0.01 for u, v in zip(DIP[0] + DIP[-1], (70.05, -95.97, 85.70, 138.78)))
assert round(apart(GEO[0], GEO[-1])) == 254 and round(apart(DIP[0], DIP[-1])) == 2524


def at(lat, lon):
    r, a = 90 - lat, math.radians(lon)
    return (r * math.sin(a), -r * math.cos(a))


ALT = ("A map of the Arctic seen from above the North Pole, which is marked by a cross, with circles at 70 and 80 "
       "degrees north. A short highlighted chain of dots, the geomagnetic pole, moves from 78.6 degrees north in "
       "1900 a little toward the pole by 2025, staying west of Greenland. A long chain of dark dots, the dip pole, "
       "starts near 70 degrees north in northern Canada in 1900, creeps north for most of the century, then "
       "speeds up after 1990, passes close to the North Pole and ends on the Siberian side in 2025.")


@figure("f4-09-exr-pole", size=(3.2, 3.2), alt=ALT)
def exr_pole(c):
    c.view(-RMAX - 2.5, RMAX + 2.5, -RMAX - 2.5, RMAX + 2.5)
    t = np.linspace(0, 2 * math.pi, 241)
    for r in (10, 20):
        c.path([(r * math.cos(s), r * math.sin(s)) for s in t], color="light", width=style.GRID, closed=True)
    for lon in range(0, 360, 30):
        c.path([at(90, 0), at(90 - RMAX, lon)], color="light", width=style.GRID)
    c.path([(RMAX * math.cos(s), RMAX * math.sin(s)) for s in t], color="ink", width=style.AXIS, closed=True)
    c.label(at(70, -45), "70^\\circ\\mathrm{N}", pos="center", size="small", halo=True)
    c.label(at(80, -45), "80^\\circ\\mathrm{N}", pos="center", size="small", halo=True)
    c.label(at(90 - RMAX, 0), "0^\\circ", pos="below", size="small", gap=2)
    c.label(at(90 - RMAX, 180), "180^\\circ", pos="above", size="small", gap=2)
    c.label(at(90 - RMAX, -90), "90^\\circ\\mathrm{W}", pos="left", size="small", gap=2)
    c.label(at(90 - RMAX, 90), "90^\\circ\\mathrm{E}", pos="right", size="small", gap=2)
    c.path([(-0.9, 0), (0.9, 0)], color="ink", width=style.VECTOR)
    c.path([(0, -0.9), (0, 0.9)], color="ink", width=style.VECTOR)
    c.path([at(*p) for p in DIP], color="ink", width=style.CONSTR)
    for p in DIP:
        c.point(at(*p), color="ink", r=1.2)
    c.path([at(*p) for p in GEO], color="accent", width=style.CONSTR)
    for p in GEO:
        c.point(at(*p), color="accent", r=1.2)
    c.label(at(*DIP[0]), "1900", pos="below", size="small", gap=3)
    c.label(at(*DIP[-1]), "2025", pos="right", size="small", gap=3)
    c.label(at(*GEO[0]), "1900", pos="below", size="small", gap=3)
    c.label(at(*GEO[-1]), "2025", pos="above right", size="small", gap=2)
    c.label(at(*DIP[10]), "\\text{dip pole}", pos="above", size="small", gap=4)
    c.label(at(*GEO[12]), "\\text{geomagnetic pole}", pos="below right", size="small", gap=6)
