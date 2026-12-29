"""Q2, Chapter 12, fig:vwk-counts-read. The power 2/3 of the rate against the height of the slit, with a line.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12b import BG, COUNTS, near  # noqa: E402

PTS = [(h, math.copysign(abs(n - BG) ** (2 / 3), n - BG), e * 2 / 3 / max(n - BG, 0.4) ** (1 / 3)) for h, n, e in COUNTS]
USE = [p for p in PTS if p[0] > 14]
W = [1 / e ** 2 for _, _, e in USE]
SW, SX, SY = sum(W), sum(w * h for w, (h, _, _) in zip(W, USE, strict=True)), sum(w * y for w, (_, y, _) in zip(W, USE, strict=True))
B = sum(w * h * y for w, (h, y, _) in zip(W, USE, strict=True)) / SW - SX * SY / SW ** 2
B /= sum(w * h * h for w, (h, _, _) in zip(W, USE, strict=True)) / SW - (SX / SW) ** 2
X = (SX - SY / B) / SW
GREY = 0.361 ** (2 / 3)
assert near(X, 13.0, 0.1) and near(B, 0.952, 0.01), (X, B)
ALT = ("The power two thirds of the rate against the height of the slit from 0 to 31 micrometres. Full dots from 14 on lie along a red line that meets the "
       "axis at 13 and reaches 16 at 30. Hollow dots below 14 lie near zero. A grey line starts at zero, lies above the dots, and meets them near 28.")


@figure("q2-12-counts-read", size=(FULL, 3.0), alt=ALT)
def read(c):
    f = ph.Frame(c, (0, 31), (-2, 18), box=(0, 0, 9.4, 4.8))
    f.axes(r"h\;(\mu\mathrm{m})", "N^{2/3}", "", "", xticks=range(0, 31, 5), yticks=(0, 5, 10, 15), over=(0.25, 0.2), xat=0)
    c.segment(f(0, 0), f(31, GREY * 31), color="muted", width=style.CURVE)
    c.segment(f(X, 0), f(31, B * (31 - X)), color="accent", width=style.CURVE)
    for h, y, e in PTS:
        c.segment(f(h, y - e), f(h, y + e), color="ink", width=style.VECTOR)
        c.point(f(h, y), color="ink", hollow=h < 14)
    c.label(f(X, 0), "X", pos="below right", color="accent", gap=4)
    c.text(f(11, GREY * 11), "balls", pos="above left", color="muted", gap=4)
