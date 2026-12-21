"""F3, Chapter 6, fig:dvc-ocean. The OSCAR currents over the Gulf Stream on 2 July 2012, and their vorticity.

data/F3/ocean-currents: 43 by 61 points from 30 to 44 N and 76 to 56 W, a third of a degree apart, 207 on land
(asserted). The map is drawn with the longitude shrunk by cos 37 degrees, so that a degree east and a degree north
have about the same length on the page. (a) The current as arrows at every third point (one degree apart), with the
length in proportion to the speed (speeds under 0.35 m/s left out), on the speed in grey bands (0.25, 0.5, 0.75 and
1.0 m/s; darker is faster); the land is the darkest grey. (b) The relative vorticity zeta of eq:dvc-central at each
inner point, counterclockwise (zeta > 0) in the accent and clockwise in grey, each in two strengths (above and below
1.5e-5 1/s); the range is -3.60e-5 to 3.60e-5 1/s (asserted). The box marks the eddy of ex:dvc-eddy at 36.3333 N,
62.3333 W in both panels: the square through its eight nearest points.
"""

import math

import numpy as np
from _f3_06 import EDDY, STEP, oscar

from phb.figlib import FULL, figure, style, tint

LAT, LON, U, V, DXS, DY, ZETA, DIV = oscar()
assert U.shape == (43, 61) and int(np.isnan(U).sum()) == 207
assert abs(np.nanmax(ZETA) - 3.60e-5) < 0.01e-5 and abs(np.nanmin(ZETA) + 3.60e-5) < 0.01e-5
SPEED = np.hypot(U, V)
KX = math.cos(math.radians(37.0))


def X(lon):
    return (lon + 66.0) * KX


def cells(c, cls, tints):
    """Fill the grid cells, a run of equal classes along each row at a time; cls[j, i] is an index into tints, or -1
    for no fill."""
    h = STEP / 2
    for j, la in enumerate(LAT):
        i = 0
        while i < len(LON):
            k = cls[j, i]
            i1 = i
            while i1 + 1 < len(LON) and cls[j, i1 + 1] == k:
                i1 += 1
            if k >= 0:
                x0, x1 = X(LON[i] - h), X(LON[i1] + h)
                c.path([(x0, la - h), (x1, la - h), (x1, la + h), (x0, la + h)], color=None, closed=True,
                       fill=tints[k], layer=0)
            i = i1 + 1


def frame(c):
    x0, x1 = X(LON[0] - STEP / 2), X(LON[-1] + STEP / 2)
    y0, y1 = LAT[0] - STEP / 2, LAT[-1] + STEP / 2
    c.view(x0 - 0.1, x1 + 0.1, y0 - 0.1, y1 + 0.1)
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.AXIS, closed=True)
    for lon in (-75, -70, -65, -60):
        c.tick((X(lon), y0), (0, 1))
        c.label((X(lon), y0), f"{-lon}^\\circ\\mathrm{{W}}", pos="below", size="footnotesize", tick=True)
    for lat in (30, 35, 40):
        c.tick((x0, lat), (1, 0))
        c.label((x0, lat), f"{lat}^\\circ\\mathrm{{N}}", pos="left", size="footnotesize", tick=True)
    la, lo = EDDY
    s = STEP * 1.0
    c.path([(X(lo - s), la - s), (X(lo + s), la - s), (X(lo + s), la + s), (X(lo - s), la + s)], color="ink",
           width=style.VECTOR, closed=True)


LAND = np.isnan(U)

ALT = ("Two maps of the sea off the east coast of North America, from 30 to 44 degrees north and from 76 to 56 "
       "degrees west, with the land in dark grey at the upper left. (a) Arrows of the current at every third point "
       "of the grid where it is faster than 0.35 metres per second, on grey shading that is darker where the current"
       " is faster. A dark band, the Gulf Stream, runs from the lower left to the upper right and meanders; "
       "elsewhere the current is weaker, with rings of faster water round eddies. (b) The vorticity: coloured "
       "patches where the water turns counterclockwise and grey patches where it turns clockwise. Along the Gulf "
       "Stream a coloured strip lies on its left side and a grey strip on its right side, and round patches of one "
       "sign mark the eddies. In both maps a small square marks an eddy south of the stream.")


@figure("f3-06-ocean", size=(FULL, 2.55), panels=2, alt=ALT)
def ocean(a, b):
    sp = np.where(LAND, 0.0, SPEED)
    cls = np.digitize(sp, (0.25, 0.5, 0.75, 1.0))
    cls = np.where(LAND, 5, cls)
    tints = [tint("ink", t) for t in (0.97, 0.9, 0.82, 0.72, 0.62)] + [tint("ink", 0.45)]
    cells(a, cls, tints)
    frame(a)
    k = 0.8                                   # degrees of arrow per m/s
    for j in range(0, len(LAT), 3):
        for i in range(0, len(LON), 3):
            if LAND[j, i]:
                continue
            u, v = U[j, i], V[j, i]
            s = math.hypot(u, v)
            if s < 0.35:
                continue
            p = np.array([X(LON[i]), LAT[j]])
            d = np.array([u, v]) * k
            a.path([p - d / 2, p + d / 2], color="ink", width=0.5, arrow="->")
    a.caption = "the current"

    z = np.where(np.isnan(ZETA), 0.0, ZETA)
    cz = np.full(z.shape, -1)
    cz[z > 0] = 0
    cz[z > 1.5e-5] = 1
    cz[z < 0] = 2
    cz[z < -1.5e-5] = 3
    cz[np.isnan(ZETA)] = -1
    cz[LAND] = 4
    tz = [tint("accent", 0.8), tint("accent", 0.45), tint("ink", 0.88), tint("ink", 0.65), tint("ink", 0.45)]
    cells(b, cz, tz)
    frame(b)
    b.caption = "the vorticity"
