"""E3, Chapter 1, fig:lit-exr-routes (exr:lit-routes). Two routes from Chicago to New York, drawn schematically.

The fibre path (1331 km) wanders along roads and railways; the microwave link (1186 km) runs from tower to tower, almost
straight. Times: 6.52 ms in the fibre (n = 1.468) and 3.96 ms in the air (n = 1.0003); the least time over 1145 km is
3.82 ms (asserted). The shape of the paths is not a map.
"""

import math

import numpy as np

from _e3_01 import C
from phb.figlib import FULL, figure, style

assert round(1331e3 * 1.468 / C * 1e3, 2) == 6.52 and round(1186e3 * 1.0003 / C * 1e3, 2) == 3.96
assert round(1145e3 / C * 1e3, 2) == 3.82

A, B = (0.0, 0.0), (10.0, 0.8)
XS = np.linspace(0.0, 10.0, 400)
FIBRE = np.stack([XS, 0.08 * XS - 0.9 * np.sin(math.pi * XS / 10) - 0.25 * np.sin(3.1 * XS) * np.sin(math.pi * XS / 10)],
                 1)

ALT = ("Chicago at the left and New York at the right. A wavy lower line between them is the fibre route, 1331 "
       "kilometres. A nearly straight upper line through a chain of small tower marks is the microwave route, 1186 "
       "kilometres.")


@figure("e3-01-exr-routes", size=(FULL * 0.9, 1.5), alt=ALT)
def routes(c):
    c.view(-1.2, 11.2, -1.6, 1.6)
    c.path(FIBRE, color="ink", width=style.CURVE)
    ts = np.linspace(0.0, 1.0, 12)
    pts = [(A[0] + t * (B[0] - A[0]), A[1] + t * (B[1] - A[1]) + 0.05 * math.sin(7 * t)) for t in ts]
    c.path(pts, color="accent", width=style.CURVE)
    for x, y in pts[1:-1]:
        c.polygon([(x - 0.12, y), (x + 0.12, y), (x, y + 0.3)], fill="white", color="accent", width=style.CTRL)
    for p, name, pos in ((A, "Chicago", "left"), (B, "New York", "right")):
        c.point(p, None, r=2.4, color="ink")
        c.text(p, name, pos=pos)
    c.text((5.0, 0.75), "microwave towers, 1186 km", pos="above")
    c.text((5.0, -0.95), "fibre, 1331 km", pos="below")
