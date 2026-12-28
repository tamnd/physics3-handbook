"""F6, Chapter 3, fig:nlf-mgh09. The NIST problem MGH09, a ratio of two quadratics fitted to 11 readings.

(a) The readings against x on a logarithmic axis, with the certified curve (solid) and the curve of the false
minimum that Gauss-Newton reaches from the second start of NIST (dashed): b = (0.2254, -0.4148, -0.0245, -0.1780),
sum of squares 4.2367e-4 against the certified 3.0751e-4. Its numerator vanishes at x = 0.4148 and its denominator
at x = 0.4343, between the readings at 0.25 and 0.5; there the curve dives and leaps, out of sight of every reading.
(b) The sum of squares of LM from the first start of NIST, step by step, on a logarithmic axis. It falls from 897.55
to 0.0104 in 3 steps, then creeps along a valley for more than 150 steps before it drops to the certified value.
This copy of LM takes 190 steps; the Go package takes 192, since rounding differs on so flat a floor.
"""
import math

import numpy as np

from _f6_03b import GC, GX, GY, MGH_RSS, PF, POLE, mgh09

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LX = np.log10(GX)
XT = [0.0625, 0.125, 0.25, 0.5, 1, 2, 4]
assert len(GX) == 11 and min(MGH_RSS) > 0.9999 * GC["rss"]

ALT = ("Two graphs. (a) Eleven dots against x from 0.06 to 4 on a logarithmic axis rise from 0.02 to 0.2 and level "
       "off. A solid curve passes through them. A dashed curve follows the same dots, but between the dots at "
       "0.25 and 0.5 it falls sharply to the bottom of the graph and comes back from the top, close to a dotted "
       "vertical line at 0.43. (b) The sum of squares, on a logarithmic axis from 10^-4 to 10^3, against the step "
       "of the fit from 0 to 200: it falls steeply over the first few steps to about 10^-2, then sinks slowly "
       "along a nearly flat stretch, and drops to the dashed level 3.1 times 10^-4 near the end.")


def pieces(lo, hi, ymin, ymax, n=3000):
    """The curve of the false minimum, cut where it leaves the frame."""
    xs = np.linspace(lo, hi, n)
    ys = mgh09(10 ** xs, PF)
    out, cur = [], []
    for x, y in zip(xs, ys):
        if ymin <= y <= ymax:
            cur.append((x, y))
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


@figure("f6-03-mgh09", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def mgh(a, b):
    lo, hi = math.log10(0.05), math.log10(5)
    f = ph.Frame(a, (lo, hi), (0, 0.25), box=(0, 0, 2.3, 1.7))
    f.axes("x", "y", "", "", xticks=[math.log10(x) for x in XT], xticklabels=["0.0625", "", "0.25", "0.5", "1",
           "2", "4"], yticks=[0, 0.1, 0.2], grid=False, over=0.1)
    a.segment(f(math.log10(POLE), 0), f(math.log10(POLE), 0.25), color="muted", width=style.GRID, dash="dotted")
    for seg in pieces(lo, hi, 0, 0.25):
        if len(seg) > 1:
            a.path(f.pts([p[0] for p in seg], [p[1] for p in seg]), color="ink", width=style.VECTOR, dash="dashed")
    xs = np.linspace(lo, hi, 400)
    f.curve((xs, mgh09(10 ** xs, GC["b"])), color="accent")
    for x, y in zip(LX, GY):
        f.point(x, y, r=1.4, color="ink")
    a.caption = "two minima"
    n = len(MGH_RSS)
    g = ph.Frame(b, (0, 200), (-4, 3), box=(0, 0, 2.3, 1.7))
    g.axes("\\text{step}", "\\mathrm{RSS}", "", "", xticks=[0, 50, 100, 150, 200], yticks=[-4, -3, -2, -1, 0, 1, 2,
           3], yticklabels=["10^{-4}", "", "10^{-2}", "", "1", "", "10^{2}", ""], grid=False, over=0.1)
    b.segment(g(0, math.log10(GC["rss"])), g(200, math.log10(GC["rss"])), color="ink", width=style.VECTOR,
              dash="dashed")
    g.curve((np.arange(n), np.log10(MGH_RSS)), color="accent")
    b.caption = "the crawl of LM"
