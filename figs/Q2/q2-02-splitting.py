"""Q2, Chapter 2, fig:sst-splitting. The splitting of the lowest pair (dots) and of the second pair (squares) of two
wells of 0.5 nm and 10 eV against the width of the barrier, on a logarithmic scale, with the lines exp(-kappa b) of
eq:sst-splitting through the points at 0.5 nm.
"""

import math
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import EPS  # noqa: E402
from _q2_02b import Double  # noqa: E402

B = (0.1, 0.2, 0.3, 0.4, 0.5)
ALT = ("The splitting in electronvolts, on a logarithmic scale from 0.0001 to 1, against the width of the "
       "barrier from 0 to 0.55 nanometres. Five dots fall on a straight line from 0.15 at 0.1 nanometres to "
       "0.0003 at 0.5. Five squares lie higher, on a less steep line from 0.6 to 0.004.")


@figure("q2-02-splitting", size=(WIDE, 2.7), alt=ALT)
def splitting(c):
    g = ph.Frame(c, (0, 0.55), (-4, 0), box=(0, 0, 7.4, 4.6))
    g.axes("b", r"\Delta", "nm", "eV", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], yticks=[-4, -3, -2, -1, 0],
           yticklabels=["0.0001", "0.001", "0.01", "0.1", "1"], over=(0.2, 0.15))
    for pair, col in ((1, "accent"), (2, "ink")):
        ps = [Double(b, pair) for b in B]
        ys = [math.log10(p.split) for p in ps]
        slope = -math.sqrt((10 - ps[0].one) / EPS) / math.log(10)
        assert abs((ys[-1] - ys[-2]) / 0.1 - slope) < 0.03 * abs(slope)
        c.segment(g(0.07, ys[-1] + slope * (0.07 - 0.5)), g(0.52, ys[-1] + slope * 0.02), color=col, width=style.CTRL)
        for b, y in zip(B, ys):
            px, py = g(b, y)
            if pair == 1:
                c.point((px, py), color=col, r=2.5)
            else:
                c.polygon([(px - .07, py - .07), (px + .07, py - .07), (px + .07, py + .07), (px - .07, py + .07)],
                          fill=col, color=col, width=style.AXIS)
