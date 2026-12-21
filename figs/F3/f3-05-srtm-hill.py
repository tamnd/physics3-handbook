"""F3, Chapter 5, fig:grd-srtm-hill. Nui Ba Den from the SRTM height grid of data/F3/elevation-hill.

(a) The heights as grey bands every 100 m (darker is higher) with the contour lines, drawn in km from the top; the
gradient by central differences (one grid point each way) at every 16th point, as arrows uphill; and fall lines
(accent) of -grad h from three points 150 m from the top, traced by RK4 on the central differences of the grid. The
dashed line is the profile of (b). The map shows the part of the grid round the hill. (b) The height along the
column of the top, from the top 60 points to the south:
969 m to 98 m over 1.85 km (asserted), with each grid point.
"""

import math

import numpy as np
from _f3_05 import DX, DY, central, line_with_arrow, shade, srtm

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

XS, YS, H = srtm()
J0, I0 = np.unravel_index(int(np.argmax(H)), H.shape)       # the top; row J0 counts from the south
assert H[J0, I0] == 969 and H.shape[0] - 1 - J0 == 130 and I0 == 120

# the part of the grid round the hill, in km, every second point, for the grey map
IX = np.flatnonzero(np.abs(XS) <= 2700)[::2]
JY = np.flatnonzero((YS >= -2600) & (YS <= 3600))[::2]
GRID = (XS[IX] / 1000, YS[JY] / 1000, H[np.ix_(JY, IX)])
BOX = (XS[IX[0]] / 1000, XS[IX[-1]] / 1000, YS[JY[0]] / 1000, YS[JY[-1]] / 1000)
STEP = 14                                                   # the arrows, every 14th grid point (about 0.43 km)
LEVELS = list(range(100, 901, 100))

# the gradient of the whole grid by central differences, for the fall lines (bilinear between the points)
GX = np.zeros_like(H)
GY = np.zeros_like(H)
GX[:, 1:-1] = (H[:, 2:] - H[:, :-2]) / (2 * DX)
GY[1:-1, :] = (H[2:, :] - H[:-2, :]) / (2 * DY)


def bilinear(A, x, y):
    u = np.clip((x - XS[0]) / DX, 0, len(XS) - 1.000001)
    w = np.clip((y - YS[0]) / DY, 0, len(YS) - 1.000001)
    i, j = int(u), int(w)
    a, b = u - i, w - j
    return ((1 - a) * (1 - b) * A[j, i] + a * (1 - b) * A[j, i + 1] + (1 - a) * b * A[j + 1, i]
            + a * b * A[j + 1, i + 1])


def fall(start, step=10.0, nmax=1500):
    """A fall line from start (m from the top): steps of `step` metres along -grad h, to the plain (below 60 m) or
    to a pit of the grid (|grad h| < 0.01)."""
    p = np.array(start, float)
    pts = [p]
    for _ in range(nmax):
        g = np.array([bilinear(GX, *p), bilinear(GY, *p)])
        n = math.hypot(*g)
        if n < 0.01 or bilinear(H, *p) < 60:
            break
        mid = p - step / 2 * g / n
        g = np.array([bilinear(GX, *mid), bilinear(GY, *mid)])
        n = math.hypot(*g)
        if n < 0.01:
            break
        p = p - step * g / n
        if not (XS[0] < p[0] < XS[-1] and YS[0] < p[1] < YS[-1]):
            break
        pts.append(p)
    return np.array(pts) / 1000


FALLS = [fall((150 * math.cos(a), 150 * math.sin(a))) for a in np.radians((-100, 20, 160))]
for f in FALLS:
    assert len(f) > 40                                      # each line runs well down the hill

PROFILE = H[J0 - 60:J0 + 1, I0][::-1]                       # from the top to the south
DIST = np.arange(61) * DY / 1000
assert PROFILE[0] == 969 and PROFILE[-1] == 98 and abs(DIST[-1] - 1.85) < 0.01

ALT = ("(a) A map of a hill seen from above, about 5 kilometres across, shaded in grey from light on the flat plain to "
       "dark at the top, with contour lines every 100 metres. The lines make rough rings round the top, close together "
       "on its steep sides, with bumps and spurs. Arrows on a coarse grid point uphill toward the top, long on the "
       "steep sides, and are left out on the plain. Three coloured lines run down from near the top to the plain, each "
       "across the contour lines, one to the south-east, one to the north-east and one to the north-west. "
       "A dashed line runs "
       "south from the top. (b) A graph of the height along that dashed line, with a dot at each grid point: 969 "
       "metres at the top, falling steeply and unevenly to about 100 metres at 1.85 kilometres.")


@figure("f3-05-srtm-hill", size=(FULL, 2.7), panels=2, ratios=(1.0, 1.05), share=False, alt=ALT)
def srtm_hill(a, b):
    x0, x1, y0, y1 = BOX
    shade(a, GRID, LEVELS, light=0.97, dark=0.5, width=style.CONSTR)
    a.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.VECTOR, closed=True)
    for j in range(J0 % STEP, H.shape[0], STEP):
        for i in range(I0 % STEP, H.shape[1], STEP):
            p = np.array([XS[i], YS[j]]) / 1000
            if not (x0 < p[0] < x1 and y0 < p[1] < y1) or H[j, i] < 60:
                continue
            g = central(H, j, i)
            n = math.hypot(*g)
            L = min(0.6 * n, 0.36)
            if L < 0.1:
                continue
            d = g / n * L
            a.path([p - d / 2, p + d / 2], color="ink", width=style.VECTOR, arrow="->")
    for f in FALLS:
        line_with_arrow(a, f, color="accent", width=style.CURVE, at=0.6, head=0.12)
    a.path([(0, 0), (0, -DIST[-1])], color="ink", width=style.VECTOR, dash="dashed")
    a.point((0, 0), color="ink")
    a.text((-0.1, 0.1), "top", pos="above left", size="footnotesize", halo=True)
    for k in (-2, 0, 2):
        a.tick((k, y0), (0, 1))
        a.label((k, y0), f"{k}", pos="below", size="footnotesize", gap=2.6, tick=True)
        if y0 <= k <= y1:
            a.tick((x0, k), (1, 0))
            a.label((x0, k), f"{k}", pos="left", size="footnotesize", gap=2.6, tick=True)
    a.label(((x0 + x1) / 2, y0 - 0.7), r"x\ (\mathrm{km})", pos="center", size="footnotesize")
    a.label((x0 - 0.85, (y0 + y1) / 2), r"y\ (\mathrm{km})", pos="center", size="footnotesize")
    a.caption = "the hill, with north up"

    f = ph.Frame(b, (0, 2.0), (0, 1000), box=(0, 0, 3.2, 2.4))
    f.axes("s", "h", "km", "m", xticks=[0, 0.5, 1.0, 1.5, 2.0], yticks=[0, 250, 500, 750, 1000])
    f.curve((DIST, PROFILE), color="ink", width=style.VECTOR)
    for s, h in zip(DIST, PROFILE):
        b.point(f(s, h), color="accent", r=1.1)
    b.caption = "the height south from the top"
