"""Q1, Chapter 10, fig:stg-pole-pieces. (a) The field between the pole pieces of Gerlach and Stern in cross section,
computed for a model after Mostafaeipour and co-workers (2024): a knife edge with a wedge angle of 64 degrees, its tip
1 mm above the flat face of the lower pole, and a groove 1.5 mm wide in that face. The iron is taken as perfectly
permeable, so each pole is a surface of constant magnetic scalar potential (+1 and -1), and the potential between them
obeys Laplace's equation in two dimensions. It is solved by red-black over-relaxation on a grid of 0.04 mm, with no
flux through the edges of the window. The field lines follow B = -grad psi from points on the faces of the wedge. The
beam (a dot) runs 0.22 mm below the edge, the distance of the simulation of 2024. (b) The field gradient measured in
1922 at four distances below the edge (data/Q1/gerlach-stern1922, read from Fig. 4 of Mostafaeipour and co-workers,
with assumed reading errors of 0.003 mm and 0.02 T/mm as error bars, smaller than the dots). The program checks that
the model field along the centre line falls away from the edge.
"""

import math

import numpy as np
from _q1_01 import rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. Panel a: a cross section of two iron pole pieces, the upper one ending downwards in a sharp wedge "
       "labelled knife edge, the lower one with a rectangular groove facing it. Field lines run from the wedge to the "
       "lower pole, crowded near the wedge and spread out near the groove. A small dot below the edge marks the beam, "
       "and a bar marks 1 mm. Panel b: the field gradient in T per mm against the distance from the edge in mm, four "
       "points that fall from 2.35 at 0.15 mm to 1.12 at 0.40 mm.")

H = 0.04
XS = np.arange(-2.6, 2.6 + H / 2, H)
YS = np.arange(-2.2, 1.6 + H / 2, H)
X, Y = np.meshgrid(XS, YS)
HALF = math.radians(32)
UP = Y >= np.abs(X) / math.tan(HALF)
LOW = (Y <= -1.0) & (np.abs(X) >= 0.75)
PSI = np.where(UP, 1.0, np.where(LOW, -1.0, 0.0))
FREE = ~(UP | LOW)
RED = (np.indices(X.shape).sum(0) % 2) == 0
for _ in range(2500):
    for m in (RED, ~RED):
        P = np.pad(PSI, 1, mode="edge")
        avg = 0.25 * (P[:-2, 1:-1] + P[2:, 1:-1] + P[1:-1, :-2] + P[1:-1, 2:])
        u = FREE & m
        PSI[u] += 1.9 * (avg[u] - PSI[u])
GY, GX = np.gradient(PSI, H)
BX, BY = -GX, -GY
I0 = int(np.argmin(np.abs(XS)))
BMAG = np.hypot(BX[:, I0], BY[:, I0])
CENTRE = [float(BMAG[int(np.argmin(np.abs(YS + d)))]) for d in (0.1, 0.2, 0.4, 0.8)]
assert all(p > q for p, q in zip(CENTRE, CENTRE[1:]))

GRAD = [(float(r["distance_mm"]), float(r["gradient_T_per_mm"])) for r in rows("gerlach-stern1922", "gradient")]
assert [g for _, g in GRAD] == [2.35, 1.81, 1.36, 1.12]


def field(p):
    i = (p[1] - YS[0]) / H
    j = (p[0] - XS[0]) / H
    i0, j0 = int(i), int(j)
    if not (0 <= i0 < len(YS) - 1 and 0 <= j0 < len(XS) - 1):
        return None
    fi, fj = i - i0, j - j0
    out = []
    for F in (BX, BY):
        out.append((1 - fi) * ((1 - fj) * F[i0, j0] + fj * F[i0, j0 + 1]) + fi * ((1 - fj) * F[i0 + 1, j0]
                                                                                  + fj * F[i0 + 1, j0 + 1]))
    return np.array(out)


def trace(p):
    pts = [np.array(p, float)]
    for _ in range(600):
        b = field(pts[-1])
        if b is None or np.hypot(*b) < 1e-9:
            break
        mid = pts[-1] + 0.01 * b / np.hypot(*b)
        b2 = field(mid)
        if b2 is None:
            break
        q = pts[-1] + 0.02 * b2 / np.hypot(*b2)
        pts.append(q)
        if q[1] <= -1.0 and abs(q[0]) >= 0.75 or q[1] < YS[0] + 0.05:
            break
    return pts


@figure("q1-10-pole-pieces", size=(FULL, 2.9), panels=2, ratios=(1.25, 1), share=False, alt=ALT)
def pole_pieces(a, b):
    t = math.tan(HALF)
    a.polygon([(0, 0), (1.5 * t, 1.5), (-1.5 * t, 1.5)], fill="light", color="ink", width=style.CTRL)
    a.polygon([(-2.6, -1.0), (-0.75, -1.0), (-0.75, -2.2), (0.75, -2.2), (0.75, -1.0), (2.6, -1.0), (2.6, -2.2),
               (-2.6, -2.2)], color=None, fill="light")
    a.path([(-2.6, -1.0), (-0.75, -1.0), (-0.75, -2.2)], color="ink", width=style.CTRL)
    a.path([(0.75, -2.2), (0.75, -1.0), (2.6, -1.0)], color="ink", width=style.CTRL)
    for side in (-1, 1):
        for s in (0.06, 0.2, 0.4, 0.65, 0.95, 1.3):
            y = s * math.cos(HALF)
            start = (side * (y * t + 0.03), y - 0.03)
            pts = trace(start)
            if len(pts) > 3:
                a.path(pts, color="series1", width=style.CTRL)
    a.path(trace((0.0, -0.03)), color="series1", width=style.CTRL)
    a.segment((0, 0), (0, -1.0), color="muted", width=style.CTRL, dash="dashed")
    a.point((0, -0.22), color="ink", r=2.2)
    a.text((0.05, -0.22), "beam", pos="right", size="footnotesize", gap=4, halo=True)
    a.text((0, 1.15), "knife edge", pos="center", size="footnotesize")
    a.text((0.39, -1.9), "groove", pos="center", size="footnotesize")
    a.segment((1.3, -1.6), (2.3, -1.6), color="ink", width=style.VECTOR)
    a.label((1.8, -1.6), r"1\ \mathrm{mm}", pos="above", size="footnotesize", gap=2)
    a.caption = "field lines (model)"
    g = ph.Frame(b, (0, 0.5), (0, 3), box=(0, 0, 3.0, 3.0))
    g.axes("d", "G", "mm", "T/mm", xticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5), yticks=(0, 1, 2, 3), grid=False)
    g.errorbars([d for d, _ in GRAD], [v for _, v in GRAD], yerr=0.02, xerr=0.003, color="ink")
    b.caption = "measured gradient, 1922"
