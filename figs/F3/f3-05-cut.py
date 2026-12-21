"""F3, Chapter 5, fig:grd-cut. The directional derivative as the slope of a cut through the round hill.

(a) The round hill of _f3_05 (h0 = 120 m, w = 400 m) as grey bands with contour lines every 20 m, the point
P = (200 m, 300 m), its gradient (-0.1331, -0.1997) at 900 m of the map per unit of slope, and the direction u at
theta = 50 degrees to the gradient, counterclockwise, with the line of the cut through P (dashed). (b) The height
h(s) along that line, s from P, with the tangent at P of slope |grad h| cos(theta) = 0.1543 (asserted).
"""

import math

import numpy as np
from _f3_05 import P_HILL, hill, hill_grad, sample, shade

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

BOX = (-450.0, 550.0, -400.0, 600.0)
GRID = sample(hill, BOX, 120)
THETA = 50.0
P = np.array(P_HILL)
G = hill_grad(*P)
g = G / np.hypot(*G)
t = math.radians(THETA)
U = np.array([g[0] * math.cos(t) - g[1] * math.sin(t), g[0] * math.sin(t) + g[1] * math.cos(t)])
D = float(U @ G)
assert abs(D - 0.2400 * math.cos(t)) < 1e-4 and abs(D - 0.1543) < 5e-5
SCALE = 900.0


def along(s):
    return hill(*(P + s * U))


ALT = ("(a) A contour map of a round hill, shaded grey, darker toward the top in the middle, with circles every 20 "
       "metres. At a point P up and to the right of the top, an arrow grad h points toward the top. A second "
       "arrow u leaves P at the angle theta to it, and a dashed line runs through P along u across the map. (b) A "
       "graph of the height h in metres against the distance s along the dashed line, from minus 400 to 400 "
       "metres, with P at s = 0. The curve is a bump that rises from left to right through P to a highest point and "
       "falls again. A straight coloured line touches it at P, labelled D u h: its slope is the directional derivative.")


@figure("f3-05-cut", size=(FULL, 2.55), panels=2, ratios=(1.0, 1.15), share=False, alt=ALT)
def cut(a, b):
    shade(a, GRID, [20, 40, 60, 80, 100], width=style.CONSTR)
    x0, x1, y0, y1 = BOX
    a.view(x0, x1, y0, y1)
    a.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.AXIS, closed=True)
    a.line(P - 400 * U, P + 400 * U, color="ink", width=style.CTRL, dash="dashed")
    a.path([P, P + SCALE * G], color="ink", width=style.VECTOR, arrow="->")
    a.label(P + SCALE * G, r"\nabla h", pos="below", halo=True)
    a.path([P, P + 200 * U], color="accent", width=style.CURVE, arrow="->")
    a.label(P + 200 * U, r"\hat{\mathbf{u}}", pos="right", color="accent", halo=True)
    a.angle(P, P + G, P + U, label=r"\theta", r=16)
    a.point(P)
    a.label(P, r"\mathrm{P}", pos="above right", halo=True)
    a.point((0, 0), r=1.2)
    a.caption = "the map"

    f = ph.Frame(b, (-400, 400), (0, 140), box=(0, 0, 3.0, 1.8))
    f.axes("s", "h", "m", "m", xticks=[-400, -200, 0, 200, 400], yticks=[0, 40, 80, 120])
    f.curve(along, -400, 400, color="ink", width=style.VECTOR)
    h0 = along(0)
    f.curve(lambda s: h0 + D * s, -260, 260, color="accent")
    f.point(0, h0)
    b.label(f(0, h0), r"\mathrm{P}", pos="below right")
    b.label(f(220, h0 + D * 220), r"D_{\hat{\mathbf{u}}} h", pos="left", color="accent",
            size="footnotesize")
    b.caption = "the height along the cut"
