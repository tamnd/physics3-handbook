"""Q1, Chapter 10, fig:stg-classical-band. 4000 random directions, drawn with a fixed seed as points spread evenly on
the unit sphere (normal deviates in three dimensions, scaled to length 1). (a) The sphere seen from 20 degrees above
its equator, in orthographic projection, with the tips of the first 400 moments that lie on the near half. (b) The
histogram of mu_z/mu = cos(theta) for all 4000, in 20 bars of width 0.1; for an even spread each bar expects 200
(eq:stg-uniform-cos). The program checks that the chi-square of the bars against 200 is reasonable for 19 degrees of
freedom.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. Panel a: a circle drawn as a sphere, seen a little from above, with a vertical axis labelled z "
       "and an equator ellipse, covered with 400 small dots spread over its near half. Panel b: a histogram of mu z "
       "over mu from minus 1 to plus 1 in 20 bars of nearly equal height, around a horizontal dashed line at the "
       "expected height of 200.")

N, BARS, SHOWN = 4000, 20, 400
RNG = np.random.default_rng(1922)
V = RNG.normal(size=(N, 3))
V /= np.linalg.norm(V, axis=1)[:, None]
COUNTS, EDGES = np.histogram(V[:, 2], bins=BARS, range=(-1.0, 1.0))
EXPECT = N / BARS
CHI2 = float(((COUNTS - EXPECT) ** 2 / EXPECT).sum())
assert 6.0 < CHI2 < 36.0, CHI2
assert EXPECT == 200

ELEV = math.radians(20)
DIR = np.array([0.0, -math.cos(ELEV), math.sin(ELEV)])      # towards the viewer
UP = np.array([0.0, math.sin(ELEV), math.cos(ELEV)])
NEAR = V[V @ DIR > 0][:SHOWN]
assert len(NEAR) == SHOWN


@figure("q1-10-classical-band", size=(FULL, 2.3), panels=2, ratios=(1, 1.5), share=False, alt=ALT)
def classical_band(a, b):
    a.circle((0, 0), 1.0, color="ink", width=style.CTRL)
    t = np.linspace(0, math.pi, 91)
    sb = math.sin(ELEV)
    a.path(list(zip(np.cos(t), sb * np.sin(t))), color="muted", width=style.CTRL, dash="dashed")
    a.path(list(zip(np.cos(t), -sb * np.sin(t))), color="muted", width=style.CTRL)
    for p in NEAR:
        a.point((float(p[0]), float(p @ UP)), color="series1", r=0.7)
    a.arrow((0, 0), (0, 1.4), color="ink", width=style.VECTOR, label="z", pos="right")
    a.point((0, 0), color="ink", r=1.2)
    a.caption = "directions"
    g = ph.Frame(b, (-1, 1), (0, 300), box=(0, 0, 3.6, 2.2))
    g.axes(r"\mu_z/\mu", "N", xticks=(-1, -0.5, 0, 0.5, 1), yticks=(0, 100, 200, 300), grid=False)
    for n, x0, x1 in zip(COUNTS, EDGES[:-1], EDGES[1:]):
        b.polygon([g(x0, 0), g(x1, 0), g(x1, n), g(x0, n)], fill="light", color="ink", width=style.CTRL)
    g.curve(([-1.0, 1.0], [EXPECT, EXPECT]), color="ink", width=style.VECTOR, dash="dashed")
    b.caption = "the component along the field"
