"""F1, Chapter 10, fig:ssm-exr-exponent. Made-up profiles of a quantity that spreads from a point, exp(-(x/s)^2)/s
with s = t^(1/3), at t = 1, 8 and 64 s (_f1_10.spread_profile), for exr:ssm-find-exponent. The dotted lines mark half
of each peak, from one side of the profile to the other.
"""

import math

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_10 import SPREAD_T, spread_profile

COLS = ["series1", "series2", "series3"]
DASH = ["solid", "dashed", "dash dot"]
XR, YR = (-6, 6), (0, 1.1)

ALT = ("A graph of a quantity, from 0 to 1 up, against x, from minus 6 to 6 across, marked made-up profiles, with "
       "grid lines at each whole number of x and at each quarter of the height. Three bell curves are centred on x "
       "= 0, marked 1 s, 8 s and 64 s. The curve of 1 s has its peak at 1, the curve of 8 s at 0.5 and the curve of "
       "64 s at 0.25, and each is wider than the one before. A dotted line across each curve at half its peak joins "
       "its two sides.")


@figure("f1-10-exr-exponent", size=(WIDE, 2.6), alt=ALT)
def exr_exponent(c):
    f = Frame(c, XR, YR, (0, 0, 3.6, 2.1))
    f.axes(xlabel=r"$x$", xticks=list(range(-6, 7)), yticks=[0, 0.25, 0.5, 0.75, 1.0],
           xticklabels=[str(i) if i % 2 == 0 else "" for i in range(-6, 7)],
           yticklabels=["0", "0.25", "0.5", "0.75", "1"])
    for t, col, dash in zip(SPREAD_T, COLS, DASH):
        xs = [XR[0] + 12 * i / 400 for i in range(401)]
        c.path(f.pts(xs, [spread_profile(x, t) for x in xs]), color=col, width=1.0, dash=dash)
        peak = spread_profile(0, t)
        hw = t ** (1 / 3) * math.sqrt(math.log(2))
        c.path([f(-hw, peak / 2), f(hw, peak / 2)], color=col, width=0.8, dash="dotted")
        c.text(f(0, peak), f"{t} s", pos="above right", gap=3, color=col)
    c.text(f(-6, 1.1), "made-up profiles", pos="below right", gap=4, color="mutedtext")
