"""F4, Chapter 9, fig:lgd-degrees. The field of the Earth in 2025 from the coefficients up to degree 2.

strength() of _f4_09 with nmax = 2 and nmax = 13 on the centres of cells of 1 x 1 degree (data set igrf14), on the
equirectangular map of fig:lgd-opening. (a) The strength to degree 2, in the grey steps of 5 microtesla of
fig:lgd-opening, with the lines 30, 40, 50 and 60 microtesla (accent); its least value is 21.9 microtesla near 11 S,
53 W (asserted on the 1 degree grid, where the least cell is centred at 10.5 S, 53.5 W). (b) The miss, the whole
model minus the field to degree 2, with the lines -10, -5, 5 and 10 microtesla, accent where the whole model is
stronger (positive) and ink dashed where it is weaker; it
runs from -14.9 to 7.7 microtesla, and its root mean square over the sphere (weighted by the area of the cells) is
5.11 microtesla (asserted). The dot is Hanoi, 21.03 N, 105.85 E, where degree 2 gives 40.6 microtesla and the whole
model 45.8 (asserted). The still of the moving figure lgd-igrf at its start.
"""

import math

import numpy as np
from _f4_09 import coefficients, field, strength

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

G, H = coefficients("2025.0")
LAT = np.arange(-89.5, 90.0, 1.0)
LON = np.arange(-179.5, 180.0, 1.0)
TH, PH = np.meshgrid(np.radians(90 - LAT), np.radians(LON), indexing="ij")
FULLF = strength(G, H, TH, PH) / 1000
DEG2 = strength(G, H, TH, PH, nmax=2) / 1000
MISS = FULLF - DEG2
W = np.sin(TH)
k = np.unravel_index(np.argmin(DEG2), DEG2.shape)
assert round(float(DEG2[k]), 1) == 21.9 and LAT[k[0]] == -10.5 and LON[k[1]] == -53.5
assert round(float(MISS.min()), 1) == -14.9 and round(float(MISS.max()), 1) == 7.7
assert round(float(np.sqrt((W * MISS ** 2).sum() / W.sum())), 2) == 5.11
HANOI = (105.85, 21.03)


def at_hanoi(n):
    b = field(G, H, math.radians(90 - HANOI[1]), math.radians(HANOI[0]), n)
    return math.sqrt(sum(float(v) ** 2 for v in b)) / 1000


assert round(at_hanoi(2), 1) == 40.6 and round(at_hanoi(13), 1) == 45.8

STEP, BLO = 5.0, 20.0
assert BLO < DEG2.min() and DEG2.max() < 70


def shade(b):
    j = min(max(int((b - BLO) // STEP), 0), 9)
    return tint("ink", 0.94 - 0.075 * j)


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


def lines(grid, levels):
    at = interp(grid)
    return {lev: ph.contour(at, (-180.0, 180.0, -89.5, 89.5), lev, 120) for lev in levels}


LINES_DEG2 = lines(DEG2, (30, 40, 50, 60))
LINES_MISS = lines(MISS, (-10, -5, 5, 10))

ALT = ("Two world maps, longitude across and latitude up, as in the opening figure. (a) The strength of the field "
       "from the coefficients up to degree 2, shaded darker where stronger, with lines at 30, 40, 50 and 60 "
       "microtesla: smooth patches, a weak one of about 22 microtesla over Brazil and strong ones near the poles. "
       "(b) The whole model minus this field, with lines at minus 10, minus 5, 5 and 10 microtesla: highlighted "
       "loops where the whole model is stronger and dashed loops where it is weaker, the largest misses near "
       "the poles and over South America. A dot marks Hanoi in both.")


def frame(c, shaded):
    for x in range(-120, 180, 60):
        c.path([(x, -90), (x, 90)], color="white" if shaded else "light", width=style.CONSTR)
    for y in (-60, -30, 0, 30, 60):
        c.path([(-180, y), (180, y)], color="white" if shaded else "light", width=style.CONSTR)
    c.polygon([(-180, -90), (180, -90), (180, 90), (-180, 90)], color="ink", width=style.AXIS)
    for x in (-180, 0, 180):
        c.tick((x, -90), (0, 1))
        c.label((x, -90), f"{x}^\\circ", pos="below", gap=2.6, tick=True, size="small")
    for y in (-90, 0, 90):
        c.tick((-180, y), (1, 0))
        c.label((-180, y), f"{y}^\\circ", pos="left", gap=2.6, tick=True, size="small")
    c.point(HANOI, color="white", r=2.4)
    c.point(HANOI, color="ink", r=1.5)


def fill(c, grid):
    for i in range(0, 180, 2):
        lat0 = -90 + i
        j = 0
        while j < 360:
            f = shade(grid[i:i + 2, j:j + 2].mean())
            q = j + 2
            while q < 360 and shade(grid[i:i + 2, q:q + 2].mean()) == f:
                q += 2
            x0, x1 = -180 + j, min(-180 + q + 0.6, 180)
            c.path([(x0, lat0), (x1, lat0), (x1, min(lat0 + 2.6, 90)), (x0, min(lat0 + 2.6, 90))], color=None,
                   closed=True, fill=f, layer=1)
            j = q


@figure("f4-09-degrees", size=(FULL, 1.9), panels=2, share=True, alt=ALT)
def degrees(a, b):
    fill(a, DEG2)
    frame(a, True)
    for lev, ps in LINES_DEG2.items():
        for p in ps:
            a.path(p, color="accent", width=style.CTRL)
    a.caption = "to degree 2"
    frame(b, False)
    for lev, ps in LINES_MISS.items():
        for p in ps:
            b.path(p, color="accent" if lev > 0 else "ink", width=style.CTRL, dash="solid" if lev > 0 else "dashed")
    b.caption = "the whole model minus degree 2"
