"""F4, Chapter 9, fig:lgd-opening. The strength of the field of the Earth on the sphere r = a in 2025, from IGRF-14.

strength() of _f4_09 on the centres of cells of 1 x 1 degree (180 x 360), from data/F4/igrf14 (data set igrf14).
The map is equirectangular: east longitude -180 to 180 across, latitude up. Each cell of 2 x 2 degrees is filled by
the value at its centre in grey steps of 5 microtesla, from light (20 to 25) to dark (65 to 70). The lines are the
strengths 30, 40, 50 and 60 microtesla, by marching squares on the bilinear interpolation of the 1 degree values.
(a) The whole model to degree 13: the weakest field 22.094 microtesla near 26 S, 60 W (South America) and the
strongest 66.644 near 59 S, 134 E (south of Australia), found on a grid of 0.05 degree round the extremes of the 1
degree grid (asserted, with the places to 1 degree). (b) The degree-1 part alone, g10, g11 and h11: a centred dipole
with B0 = 29.733 microtesla, so the field runs from B0 on its equator to 2 B0 = 59.467 at its poles (asserted); the
poles 80.79 N, 72.76 W and 80.79 S, 107.24 E are crosses.
"""

import math

import numpy as np
from _f4_09 import coefficients, strength

from phb.figlib import FULL, figure, style, tint

G, H = coefficients("2025.0")
LAT = np.arange(-89.5, 90.0, 1.0)
LON = np.arange(-179.5, 180.0, 1.0)
TH, PH = np.meshgrid(np.radians(90 - LAT), np.radians(LON), indexing="ij")
FULLF = strength(G, H, TH, PH) / 1000                       # microtesla, [i lat, j lon]
DIPF = strength(G, H, TH, PH, nmax=1) / 1000


def refine(sign):
    """The extreme (sign -1: least, +1: largest) of the whole model, on a 0.05 degree grid round the 1 degree one."""
    k = np.unravel_index(np.argmax(sign * FULLF), FULLF.shape)
    la = LAT[k[0]] + np.arange(-1.5, 1.5001, 0.05)
    lo = LON[k[1]] + np.arange(-1.5, 1.5001, 0.05)
    t, p = np.meshgrid(np.radians(90 - la), np.radians(lo), indexing="ij")
    v = strength(G, H, t, p) / 1000
    q = np.unravel_index(np.argmax(sign * v), v.shape)
    return float(v[q]), float(la[q[0]]), float(lo[q[1]])


FMIN, LAMIN, LOMIN = refine(-1)
FMAX, LAMAX, LOMAX = refine(+1)
assert round(FMIN, 3) == 22.094 and round(LAMIN) == -26 and round(LOMIN) == -60
assert abs(FMAX - 66.6435) < 2e-4 and round(LAMAX) == -59 and round(LOMAX) == 134

B0 = math.sqrt(G[(1, 0)] ** 2 + G[(1, 1)] ** 2 + H[(1, 1)] ** 2) / 1000
assert round(B0, 3) == 29.733
assert abs(DIPF.min() - B0) < 0.01 and abs(DIPF.max() - 2 * B0) < 0.01 and round(2 * B0, 3) == 59.467
PLAT = 90 - math.degrees(math.acos(-G[(1, 0)] / 1000 / B0))
PLON = math.degrees(math.atan2(-H[(1, 1)], -G[(1, 1)]))
assert round(PLAT, 2) == 80.79 and round(PLON, 2) == -72.76
POLES = [(PLON, PLAT), (PLON + 180, -PLAT)]

STEP, BLO = 5.0, 20.0
assert BLO < FULLF.min() and FULLF.max() < 70


def shade(b):
    k = min(max(int((b - BLO) // STEP), 0), 9)
    return tint("ink", 0.94 - 0.075 * k)


def interp(grid):
    def at(lon, lat):
        u = lon + 179.5
        v = min(max(lat + 89.5, 0.0), 178.999)
        j0, i0 = math.floor(u), math.floor(v)
        fu, fv = u - j0, v - i0
        j0, j1 = j0 % 360, (j0 + 1) % 360
        return ((1 - fu) * (1 - fv) * grid[i0, j0] + fu * (1 - fv) * grid[i0, j1] + (1 - fu) * fv * grid[i0 + 1, j0]
                + fu * fv * grid[i0 + 1, j1])
    return at


LEVELS = (30, 40, 50, 60)


def lines(grid):
    from phb.figlib import physics as ph
    at = interp(grid)
    return {lev: ph.contour(at, (-180.0, 180.0, -89.5, 89.5), lev, 120) for lev in LEVELS}


LINES_FULL, LINES_DIP = lines(FULLF), lines(DIPF)

ALT = ("Two world maps side by side, longitude from -180 to 180 degrees across and latitude from -90 to 90 degrees "
       "up, shaded grey by the strength of the Earth's magnetic field at the ground in 2025, darker for a stronger "
       "field, with lines at 30, 40, 50 and 60 microtesla. (a) The whole model: a weak patch of 22.1 microtesla "
       "over South America and strong patches near both poles, the strongest, 66.6 microtesla, south of Australia; "
       "both are marked with dots. (b) The first three coefficients alone: smooth bands round a tilted axis, from "
       "29.7 microtesla on a tilted equator to 59.5 at the two poles of the magnet, marked with crosses near the "
       "geographic poles.")


def world(c, grid, contours):
    for i in range(0, 180, 2):
        lat0 = -90 + i
        j = 0
        while j < 360:
            f = shade(grid[i:i + 2, j:j + 2].mean())
            k = j + 2
            while k < 360 and shade(grid[i:i + 2, k:k + 2].mean()) == f:
                k += 2
            x0, x1 = -180 + j, min(-180 + k + 0.6, 180)
            c.path([(x0, lat0), (x1, lat0), (x1, min(lat0 + 2.6, 90)), (x0, min(lat0 + 2.6, 90))], color=None,
                   closed=True, fill=f, layer=1)
            j = k
    for x in range(-120, 180, 60):
        c.path([(x, -90), (x, 90)], color="white", width=style.CONSTR)
    for y in (-60, -30, 0, 30, 60):
        c.path([(-180, y), (180, y)], color="white", width=style.CONSTR)
    for lev in LEVELS:
        for p in contours[lev]:
            c.path(p, color="accent", width=style.CTRL)
    c.polygon([(-180, -90), (180, -90), (180, 90), (-180, 90)], color="ink", width=style.AXIS)
    for x in (-180, 0, 180):
        c.tick((x, -90), (0, 1))
        c.label((x, -90), f"{x}^\\circ", pos="below", gap=2.6, tick=True, size="small")
    for y in (-90, 0, 90):
        c.tick((-180, y), (1, 0))
        c.label((-180, y), f"{y}^\\circ", pos="left", gap=2.6, tick=True, size="small")


@figure("f4-09-opening", size=(FULL, 1.9), panels=2, share=True, alt=ALT)
def opening(a, b):
    world(a, FULLF, LINES_FULL)
    for lon, lat, txt, pos in ((LOMIN, LAMIN, "22.1", "right"), (LOMAX, LAMAX, "66.6", "above")):
        a.point((lon, lat), color="white", r=2.4)
        a.point((lon, lat), color="ink", r=1.5)
        a.label((lon, lat), txt, pos=pos, gap=3, halo=True, size="small")
    a.caption = "the whole model"
    world(b, DIPF, LINES_DIP)
    for lon, lat in POLES:
        lon = (lon + 180) % 360 - 180
        for d in ((-4, -4, 4, 4), (-4, 4, 4, -4)):
            b.path([(lon + d[0], lat + d[1]), (lon + d[2], lat + d[3])], color="ink", width=style.CURVE)
    b.label((0, 0), "29.7", pos="center", halo=True, size="small")
    b.label((POLES[0][0], POLES[0][1]), "59.5", pos="below right", gap=5, halo=True, size="small")
    b.caption = "the dipole"
