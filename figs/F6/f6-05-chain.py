"""F6, Chapter 5, fig:mcm-chain. A Metropolis chain on a normal target in two dimensions.

The target has the means 0, the standard deviations 1 and the correlation 0.9; the chain takes 1000 steps of width 1
from the origin, with the random numbers of the moving figure mcm-chain (seed 20260501, mulberry32 and Box-Muller). It
accepts 309 of them. (a) The points of the chain on the ellipses of one and two standard deviations, the first 100
steps joined by a line. (b) The trace of x. The moving figure redraws both for any correlation and step.
"""
import math

import numpy as np

from _f6_05 import chain2

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PTS, ACC = chain2(0.9, 1.0)
SD = float(np.std(PTS[:, 0], ddof=1))
assert ACC == 309 and abs(SD - 0.8513) < 1e-4

ALT = ("Two graphs. (a) A map of y against x, both from -3.5 to 3.5, with two dashed ellipses tilted at 45 degrees "
       "and a cloud of 1000 dots along them; a coloured path joins the first 100 points near the centre. (b) The "
       "trace of x, from -3.5 to 3.5, against the step from 0 to 1000: a jagged line with flat stretches that "
       "wanders between about -2 and 2.")


def clip(v):
    return np.clip(v, -3.5, 3.5)


@figure("f6-05-chain", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def chain(a, b):
    f = ph.Frame(a, (-3.5, 3.5), (-3.5, 3.5), box=(0, 0, 1.8, 1.8))
    f.axes("x", "y", "", "", xticks=[-3, 0, 3], yticks=[-3, 0, 3], grid=False, over=0.1)
    c = math.sqrt(1 - 0.81)
    th = np.linspace(0, 2 * math.pi, 121)
    for k in (1, 2):
        a.path(f.pts(clip(k * np.cos(th)), clip(k * (0.9 * np.cos(th) + c * np.sin(th)))), color="muted",
               width=style.CTRL, dash="dashed")
    for x, y in PTS:
        if abs(x) > 3.5 or abs(y) > 3.5:
            continue
        f.point(float(x), float(y), r=0.5, color="ink")
    a.path(f.pts(np.r_[0, PTS[:100, 0]], np.r_[0, PTS[:100, 1]]), color="accent", width=style.CTRL)
    f.point(0, 0, r=1.8, color="accent")
    a.caption = "the chain on the target"
    g = ph.Frame(b, (0, 1000), (-3.5, 3.5), box=(0, 0, 2.6, 1.8))
    g.axes("\\text{step}", "x", "", "", xticks=[0, 500, 1000], yticks=[-3, 0, 3], grid=False, over=0.1, xat=-3.5)
    b.segment(g(0, 0), g(1000, 0), color="light", width=style.GRID)
    b.path(g.pts(np.arange(1, 1001), clip(PTS[:, 0])), color="ink", width=0.3)
    b.caption = "the trace of $x$"
