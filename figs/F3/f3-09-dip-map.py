"""F3, Chapter 9, fig:crv-dip-map. The inclination of the World Magnetic Model over the globe.

From data/F3/wmm2025 at 2027.0, by the sums of _f3_09.wmm_field at the ground, on a grid of 2.5 by 2.5 degrees of
geodetic latitude (-87.5 to 87.5) and longitude (-180 to 180), joined by bilinear interpolation (periodic in
longitude). The map is equirectangular. The lines are I = -60, -30, 30 and 60 degrees (ink), and the dip equator
I = 0 (thick, accent), by marching squares; the dashed line is the equator of the dipole terms, lambda_m = 0 of
eq:crv-magnetic-latitude, which swings 9.13 degrees north and south of the equator. Each line is named at the right
edge. The dot is Hanoi. Asserted: the dip equator, found on each whole degree of longitude by bisection on the model
itself, reaches 12.23 N at 11 W and 11.36 S at 81 W; on the grid of the map it lies within 0.15 degree of these.
"""

import math

import numpy as np
from _f3_09 import inclination, wmm, wmm_field, wmm_pole

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

GC, HC = wmm(2027.0)
B0, PLAT, PLON = wmm_pole(GC, HC)
STEP = 2.5
LATS = np.arange(-87.5, 87.5 + 1e-9, STEP)
LONS = np.arange(-180.0, 180.0, STEP)
GRID = np.array([[inclination(*wmm_field(GC, HC, la, lo)) for lo in LONS] for la in LATS])
NLA, NLO = GRID.shape


def incl_at(lon, lat):
    """I by bilinear interpolation of the grid, periodic in longitude."""
    u = (lon + 180.0) / STEP
    v = min(max((lat - LATS[0]) / STEP, 0.0), NLA - 1.0)
    j0, i0 = math.floor(u), min(math.floor(v), NLA - 2)
    fu, fv = u - j0, v - i0
    j0, j1 = j0 % NLO, (j0 + 1) % NLO
    return ((1 - fu) * (1 - fv) * GRID[i0, j0] + fu * (1 - fv) * GRID[i0, j1] + (1 - fu) * fv * GRID[i0 + 1, j0]
            + fu * fv * GRID[i0 + 1, j1])


def zero_lat(f, lon, lo=-40.0, hi=40.0):
    for _ in range(50):
        m = 0.5 * (lo + hi)
        if f(lo) * f(m) <= 0:
            hi = m
        else:
            lo = m
    return 0.5 * (lo + hi)


EXACT = [(zero_lat(lambda x, q=q: wmm_field(GC, HC, x, q)[2], q), q) for q in range(-180, 180)]
NORTH, SOUTH = max(EXACT), min(EXACT)
assert round(NORTH[0], 2) == 12.23 and NORTH[1] == -11 and round(SOUTH[0], 2) == -11.36 and SOUTH[1] == -81
for la, lo in (NORTH, SOUTH):
    assert abs(zero_lat(lambda x, q=lo: incl_at(q, x), lo) - la) < 0.15
TILT = 90 - PLAT
assert round(TILT, 2) == 9.13


def dipole_equator(lon):
    pa, d = math.radians(PLAT), math.radians(lon - PLON)
    return math.degrees(math.atan(-math.cos(pa) * math.cos(d) / math.sin(pa)))


LEVELS = (-60, -30, 0, 30, 60)
LINES = {lv: ph.contour(incl_at, (-180.0, 180.0, -87.5, 87.5), float(lv), 180) for lv in LEVELS}
EDGE = {lv: zero_lat(lambda x, lv=lv: incl_at(180.0, x) - lv, 180.0, -87.5, 87.5) for lv in LEVELS}
assert all(EDGE[a] < EDGE[b] for a, b in zip(LEVELS[:-1], LEVELS[1:]))

ALT = ("A world map, longitude from -180 to 180 degrees across and latitude from -90 to 90 degrees up, with lines "
       "of equal inclination of the Earth's magnetic field from the World Magnetic Model at the start of 2027: -60, "
       "-30, 0, 30 and 60 degrees. The thick line of zero inclination, the dip equator, wanders about the "
       "equator, from 12 degrees north over West Africa to 11 degrees south over Peru. A dashed smooth wave, the "
       "equator of the tilted dipole, swings 9 degrees north and south and does not follow it. The lines of 30 and "
       "60 degrees bulge south over the Americas and north over Asia. A dot marks Hanoi.")

W, HGT = 4.4, 2.2


@figure("f3-09-dip-map", size=(FULL, 2.6), alt=ALT)
def dip_map(c):
    f = ph.Frame(c, (-180, 180), (-90, 90), box=(0, 0, W, HGT))
    for x in range(-120, 180, 60):
        c.path([f(x, -90), f(x, 90)], color="light", width=style.GRID)
    for y in (-60, -30, 30, 60):
        c.path([f(-180, y), f(180, y)], color="light", width=style.GRID)
    xs = np.linspace(-180, 180, 361)
    c.path(f.pts(xs, [dipole_equator(x) for x in xs]), color="muted", width=style.CTRL, dash="dashed")
    for lv in LEVELS:
        for p in LINES[lv]:
            c.path(f.pts(np.asarray(p)[:, 0], np.asarray(p)[:, 1]), color="accent" if lv == 0 else "ink",
                   width=2.0 if lv == 0 else style.CTRL)
        c.label(f(180, EDGE[lv]), f"{lv}^\\circ", pos="right", gap=3, color="accent" if lv == 0 else "ink")
    c.polygon([f(-180, -90), f(180, -90), f(180, 90), f(-180, 90)], color="ink", width=style.AXIS)
    for x in range(-180, 181, 60):
        c.tick(f(x, -90), (0, 1))
        c.label(f(x, -90), f"{x}^\\circ", pos="below", gap=2.6, tick=True, size="footnotesize")
    for y in range(-90, 91, 30):
        c.tick(f(-180, y), (1, 0))
        c.label(f(-180, y), f"{y}^\\circ", pos="left", gap=2.6, tick=True, size="footnotesize")
    c.text(f(0, -90) - (0, 0.3), "longitude", pos="below", gap=2)
    c.text(f(-180, 90), "latitude", pos="above", gap=3)
    c.point(f(105.8542, 21.0285), color="white", r=2.4)
    c.point(f(105.8542, 21.0285), color="ink", r=1.5)
    c.text(f(105.8542, 21.0285), "Hanoi", pos="above", gap=3)
