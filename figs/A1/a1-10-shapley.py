"""A1, Chapter 10, fig:mwy-shapley. Shapley's argument redrawn with today's distances: the globular clusters of the
catalogue of Harris (harris1996, edition of 2010) seen edge-on, from the side of the Galaxy, with the Sun at the origin.

The coordinates are data/A1/globular-clusters (columns x_kpc and z_kpc): X from the Sun toward the centre of the
Galaxy, Z toward the north galactic pole, in kpc. The window from X = -10 to 26 kpc and Z = -10 to 10 kpc holds 128
of the 157 clusters; the other 29 lie farther out. The median X of all 157 clusters is 7.0 kpc (the dashed line of
accent colour): the clusters are spread around a point far from the Sun, which Shapley took for the centre of the
Galaxy. The centre of today, at R0 = 8.2 kpc (gravity2019 gives 8.178 kpc), is the large ring; the Sun is the small
ring. The grey band is the disk, 30 kpc across and 0.6 kpc thick.
"""

import os

import numpy as np

from _a1_10 import DATA, R0, rows
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

GC = rows(os.path.join(DATA, "globular-clusters", "extract", "globular-clusters.csv"))
X = np.array([float(r["x_kpc"]) for r in GC])
Z = np.array([float(r["z_kpc"]) for r in GC])
XR, ZR = (-10.0, 26.0), (-10.0, 10.0)
SHOWN = (X > XR[0]) & (X < XR[1]) & (np.abs(Z) < ZR[1])
MEDIAN = float(np.median(X))
assert len(GC) == 157 and int(SHOWN.sum()) == 128 and abs(MEDIAN - 7.0) < 0.05

ALT = ("A side view of the Galaxy with the Sun at the left, at the origin. The horizontal axis is the distance "
       "toward the centre of the Galaxy, from minus 10 to 26 kiloparsecs; the vertical axis is the height above "
       "the plane, from minus 10 to 10 kiloparsecs. A thin grey band along the middle is the disk. The globular "
       "clusters are dots, spread above and below the disk around a point far to the right of the Sun. A dashed "
       "vertical line marks the median of the clusters at 7.0 kiloparsecs, close to the centre of the Galaxy at "
       "8.2 kiloparsecs.")


@figure("a1-10-shapley", size=(FULL, 3.3), alt=ALT)
def shapley(c):
    f = ph.Frame(c, XR, ZR)
    f.axes("X", "Z", r"\mathrm{kpc}", r"\mathrm{kpc}", xticks=[-10, -5, 0, 5, 10, 15, 20, 25],
           yticks=[-10, -5, 0, 5, 10], grid=False, over=0.8)
    c.polygon([f(R0 - 15, -0.3), f(R0 + 15, -0.3), f(R0 + 15, 0.3), f(R0 - 15, 0.3)], fill="light", color=None)
    c.path([f(MEDIAN, ZR[0]), f(MEDIAN, ZR[1])], color="accent", width=style.CURVE, dash="dashed")
    for x, z in zip(X[SHOWN], Z[SHOWN]):
        c.point(f(x, z), color="ink", r=1.3)
    c.point(f(0, 0), color="ink", hollow=True, r=2.4)
    c.text(f(0, 0) - (0, 0.35), "Sun", pos="below", gap=1)
    c.point(f(R0, 0), color="ink", hollow=True, r=3.2)
    c.segment(f(R0, 0), f(R0 + 3.2, -6.5), color="ink", width=style.CTRL)
    c.text(f(R0 + 3.2, -6.5), "centre of the Galaxy", pos="below right", gap=1)
    c.text(f(MEDIAN, ZR[1]), "median of the clusters", pos="above", gap=3, color="accent")
    c.text(f(21, 0.3), "disk", pos="above", gap=1)
