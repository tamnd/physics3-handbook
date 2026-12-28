"""Q2, Chapter 3, fig:tnl-lab-spot. The dark spot of the lab, computed for a lens of 1 m and a prism of 25 mm that
stands on it with its own weight, seen at 45 degrees in green light of 530 nm, and the reflected part against the
distance from the middle for 460 and 625 nm.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03b import gap, passed, width  # noqa: E402

SHADES = 24
Y = [i / 1000 for i in range(1200)]
RIM = [next(y for y in Y if passed(gap(y), 530) <= 1 - (i + 0.5) / SHADES) for i in range(SHADES)]    # white to black
ALT = ("Panel a: a dark spot on a light ground, an ellipse that is wider than high. It is black in the middle and "
       "gets lighter little by little. A bar gives the scale of half a millimetre. Panel b: the reflected part from "
       "0 to 1 against the distance from 0 to 1.2 millimetres. Both curves start at 0 and rise to 1. The solid "
       "curve, blue, crosses the dashed line of one half at 0.40, and the dashed curve, red, at 0.47.")


@figure("q2-03-lab-spot", size=(FULL, 2.6), panels=2, alt=ALT)
def lab_spot(a, b):
    s = 2.1
    a.polygon([(-2.3, -1.8), (2.3, -1.8), (2.3, 1.8), (-2.3, 1.8)], fill="accent!20", color="accent!20",
              width=style.AXIS)
    for i in range(SHADES - 1, -1, -1):
        r = RIM[i] * s
        k = round(100 * passed(gap(RIM[i]), 530))
        a.polygon([(r * math.cos(math.radians(4 * j)), r / math.sqrt(2) * math.sin(math.radians(4 * j)))
                   for j in range(90)], fill=f"ink!{k}!accent!20", color=f"ink!{k}!accent!20", width=0.05)
    a.segment((1.1, -1.5), (1.1 + 0.5 * s, -1.5), color="ink", width=style.CURVE)
    a.label((1.1 + 0.25 * s, -1.5), r"0.5\,\mathrm{mm}", pos="above", gap=4)
    g = ph.Frame(b, (0, 1.2), (0, 1), box=(0, 0, 4.4, 3.6))
    g.axes("y", "R", "mm", "", xticks=[0, 0.4, 0.8, 1.2], yticks=[0, 0.5, 1], over=(0.12, 0.1))
    b.segment(g(0, 0.5), g(1.2, 0.5), color="muted", width=style.CTRL)
    for lam, col, dash in ((460, "accent", {}), (625, "ink", {"dash": "dashed"})):
        g.curve(lambda y, lam=lam: 1 - passed(gap(y), lam), n=300, color=col, **dash)
        b.point(g(width(lam) / 2, 0.5), color=col, r=2.2)
    a.caption, b.caption = "the spot", "the light that comes back"
