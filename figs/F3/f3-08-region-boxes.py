"""F3, Chapter 8, fig:ith-region-boxes. A ball filled with cubes: the staircase of cubes tends to the sphere.

The cube [-1, 1]^3 is cut into cubes of the side h = 1/2, 1/4 and 1/8 with centres at -1 + h(i + 1/2); a cube is
kept if its centre is inside the unit ball. There are 32, 280 and 2176 of them (asserted), with the staircase volumes
4.000, 4.375 and 4.250. For F = (x + y^2, y, z), div F = 3, the flux out of each cube is 3 h^3 (checked face by face
by Gauss-Legendre on one cube), so the sum of the fluxes out of the cubes is 3 times the volume: 12.00, 13.13 and
12.75 (13.125 rounded half up), against 4 pi = 12.57 for the sphere (asserted). Each panel is the cut z = h/2 through
the centres of the layer of cubes just above z = 0: the kept squares of that layer are grey, the cut of the sphere,
a circle of radius sqrt(1 - h^2/4), is a thin ink line, and the outline of the kept squares, the staircase, is in the
accent. Under each panel the program prints the number of cubes, their sum, and the flux out of the sphere.
"""

import math
from decimal import ROUND_HALF_UP, Decimal

import numpy as np

from phb.figlib import FULL, figure, style, tint

SIDES = (2, 4, 8)                                           # 1/h
TEXT = {2: (32, "4.000", "12.00"), 4: (280, "4.375", "13.13"), 8: (2176, "4.250", "12.75")}


def F(x, y, z):
    return np.array([x + y * y, y, z])


XG, WG = np.polynomial.legendre.leggauss(4)


def cube_flux(c0, h):
    """The flux of F out of the cube of side h with the lower corner c0, face by face."""
    tot = 0.0
    for ax in range(3):
        o = [k for k in range(3) if k != ax]
        for side, sgn in ((h, 1), (0.0, -1)):
            for ui, wi in zip(XG, WG):
                for vj, wj in zip(XG, WG):
                    p = np.array(c0, float)
                    p[ax] += side
                    p[o[0]] += h * (ui + 1) / 2
                    p[o[1]] += h * (vj + 1) / 2
                    tot += sgn * F(*p)[ax] * wi * wj * h * h / 4
    return tot


def half_up(x, places):
    return str(Decimal(repr(x)).quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP))


DATA = {}
for n in SIDES:
    h = 1.0 / n
    cen = -1 + h * (np.arange(2 * n) + 0.5)
    X, Y, Z = np.meshgrid(cen, cen, cen, indexing="ij")
    count = int((X * X + Y * Y + Z * Z < 1).sum())
    flux = 3 * count * h ** 3
    assert abs(cube_flux((0.1, -0.3, 0.2), h) - 3 * h ** 3) < 1e-12
    want = TEXT[n]
    assert count == want[0] and f"{count * h ** 3:.3f}" == want[1] and half_up(flux, 2) == want[2]
    DATA[n] = (count, half_up(flux, 2))
assert round(4 * math.pi, 3) == 12.566 and f"{4 * math.pi:.2f}" == "12.57"


def staircase(keep):
    """The closed outline of the kept cells of a boolean grid, as lists of corners (i, j), counterclockwise."""
    n = keep.shape[0]
    nxt = {}
    for i in range(n):
        for j in range(n):
            if not keep[i, j]:
                continue
            for (di, dj), (a, b) in (((0, -1), ((i, j), (i + 1, j))), ((1, 0), ((i + 1, j), (i + 1, j + 1))),
                                     ((0, 1), ((i + 1, j + 1), (i, j + 1))), ((-1, 0), ((i, j + 1), (i, j)))):
                ii, jj = i + di, j + dj
                if not (0 <= ii < n and 0 <= jj < n and keep[ii, jj]):
                    nxt.setdefault(a, []).append(b)
    loops = []
    while nxt:
        start = next(iter(nxt))
        loop, p = [start], start
        while True:
            q = nxt[p].pop()
            if not nxt[p]:
                del nxt[p]
            if q == start:
                break
            loop.append(q)
            p = q
        loops.append(loop)
    return loops


ALT = ("Three square cuts through a ball of radius 1, filled with cubes of side one half, one quarter and one eighth. "
       "In each cut the squares of the cubes whose centres lie inside the ball are shaded grey, the circle where the "
       "cut meets the sphere is a thin line, and the outline of the grey squares, a staircase, is in the accent "
       "colour. The staircase hugs the circle more closely as the cubes shrink. Under the cuts: 32 cubes with the sum "
       "of fluxes 12.00, 280 cubes with 13.13, and 2176 cubes with 12.75, each against the flux out of the sphere, "
       "4 pi = 12.57.")


@figure("f3-08-region-boxes", size=(FULL, 2.55), panels=3, alt=ALT)
def region_boxes(*cs):
    for c, n in zip(cs, SIDES):
        h = 1.0 / n
        zc = h / 2
        cen = -1 + h * (np.arange(2 * n) + 0.5)
        X, Y = np.meshgrid(cen, cen, indexing="ij")
        keep = X * X + Y * Y + zc * zc < 1
        for i in range(2 * n):
            for j in range(2 * n):
                if keep[i, j]:
                    x0, y0 = -1 + i * h, -1 + j * h
                    c.polygon([(x0, y0), (x0 + h, y0), (x0 + h, y0 + h), (x0, y0 + h)], fill=tint("muted", 0.72),
                              color="white", width=style.CONSTR, layer=1)
        for loop in staircase(keep):
            c.path([(-1 + i * h, -1 + j * h) for i, j in loop], color="accent", width=style.CURVE, closed=True)
        c.circle((0, 0), math.sqrt(1 - zc * zc), color="ink", width=style.CONSTR)
        c.path([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="light", width=style.CONSTR, closed=True, layer=0)
        count, flux = DATA[n]
        c.text((0, -1.08), f"{count} cubes, sum $= {flux}$", pos="below", gap=1)
        c.text((0, -1.33), "sphere: $4\\pi = 12.57$", pos="below", gap=1)
        c.caption = f"cubes of side $1/{n}$"
