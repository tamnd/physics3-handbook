"""F3, Chapter 4, fig:mul-triangle. The centre of mass of a right triangle, where its three medians cross.

The uniform triangle of @ex:mul-triangle, with the legs b = 0.20 m along x and h = 0.10 m along y, drawn to scale. The
double integrals of the example, done here with the midpoint rule on 2000 strips in each order, give the area 0.0100
m^2 and the centre of mass x = b/3 = 0.0667 m and y = h/3 = 0.0333 m (asserted). The three medians (dashed) all pass
through this point, the mean of the corners (asserted). The centre of mass is the accent dot, with its coordinates.
"""

import numpy as np

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

B, H = 0.20, 0.10
N = 2000
XM = (np.arange(N) + 0.5) * B / N           # strips at fixed x, of length h(1 - x/b)
YM = (np.arange(N) + 0.5) * H / N           # strips at fixed y, of length b(1 - y/h)
AREA = np.sum(H * (1 - XM / B)) * B / N
XCM = np.sum(XM * H * (1 - XM / B)) * B / N / AREA
YCM = np.sum(YM * B * (1 - YM / H)) * H / N / AREA
assert round(AREA, 4) == 0.0100 and round(XCM, 4) == 0.0667 and round(YCM, 4) == 0.0333
CORNERS = np.array([(0, 0), (B, 0), (0, H)])
G = CORNERS.mean(axis=0)
assert abs(G[0] - XCM) < 1e-8 and abs(G[1] - YCM) < 1e-8
for i in range(3):                          # each median, from a corner to the middle of the far side, passes G
    p, m = CORNERS[i], (CORNERS[(i + 1) % 3] + CORNERS[(i + 2) % 3]) / 2
    u, v = m - p, G - p
    assert abs(u[0] * v[1] - u[1] * v[0]) < 1e-12

ALT = ("A graph with x and y in metres, x from 0 to 0.20 and y from 0 to 0.10, drawn to the same scale. A right "
       "triangle, shaded light grey, has its right angle at the origin and its other corners at x = 0.20 m and y = "
       "0.10 m. Three dashed lines run from the corners to the middles of the opposite sides and cross at one "
       "point, a dot labelled 0.0667, 0.0333 metres.")


@figure("f3-04-triangle", size=(4.2, 2.4), alt=ALT)
def triangle(c):
    f = ph.Frame(c, (0, 0.22), (0, 0.12), box=(0, 0, 6.6, 3.6))
    f.axes("x", "y", "m", "m", xticks=[0, 0.05, 0.10, 0.15, 0.20], yticks=[0, 0.05, 0.10],
           xticklabels=["0", "0.05", "0.10", "0.15", "0.20"], yticklabels=["0", "0.05", "0.10"], grid=False)
    c.polygon(f.pts(CORNERS[:, 0], CORNERS[:, 1]), fill=tint("ink", 0.88), width=style.VECTOR)
    for i in range(3):
        p, m = CORNERS[i], (CORNERS[(i + 1) % 3] + CORNERS[(i + 2) % 3]) / 2
        c.segment(f(*p), f(*m), color="ink", width=style.CTRL, dash="dashed")
    f.point(*G, color="accent", r=2.4)
    lab = np.array([0.115, 0.083])
    c.segment(f(*G), f(*(lab - (0.006, 0.004))), color="accent", width=style.CTRL)
    c.label(f(*lab), f"({XCM:.4f},\\ {YCM:.4f})\\ \\mathrm{{m}}", pos="above right", color="accent", gap=1)
