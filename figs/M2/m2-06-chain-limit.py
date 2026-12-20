"""M2, Chapter 6, fig:weq-chain-limit. A beaded string with more and more beads, at a fixed total mass and length.

Each row holds the same pulse shape y = gauss(x). The cord between two beads is straight, because it has no mass. The
rows have N = 8, 16 and 48 beads on the same length, so the mass of one bead is M/N and the spacing is L/(N + 1): the
mass per length m/a stays the same. The bead size shrinks with its mass (the area of the dot is proportional to m).
The last row is the string, the limit of many beads.
"""

import math

import numpy as np

from _m2_06 import gauss

from phb.figlib import FULL, figure

ALT = ("Four rows with the same bump. The first row is a cord with 8 large beads joined by straight pieces, the "
       "second has 16 smaller beads, the third has 48 small beads, and the fourth is a smooth string. The rows have "
       "the same length and the same total mass, so the beads become smaller and closer as their number grows.")

L, H, W, ROW = 4.0, 0.42, 0.45, 0.75


@figure("m2-06-chain-limit", size=(FULL, 2.6), alt=ALT)
def chain_limit(c):
    for i, n in enumerate((8, 16, 48, None)):
        y0 = -i * ROW
        if n is None:
            xs = np.linspace(0, L, 300)
            c.path([(x, y0 + H * float(gauss(x - 1.7, W))) for x in xs], color="ink", width=1.4)
            c.text((L + 0.15, y0), "string", pos="right")
        else:
            a = L / (n + 1)
            xs = np.arange(0, n + 2) * a
            ys = y0 + H * gauss(xs - 1.7, W)
            ys[0] = ys[-1] = y0
            c.path(list(zip(xs, ys)), color="ink", width=0.7)
            r = 3.2 * math.sqrt(8 / n)
            for x, y in zip(xs[1:-1], ys[1:-1]):
                c.point((x, y), r=max(r, 1.1), color="ink")
            c.label((L + 0.15, y0), f"N = {n}", pos="right")
        for x in (0, L):
            c.segment((x, y0 - 0.12), (x, y0 + 0.12), color="ink", width=1.2)
    c.view(-0.1, L + 1.1, -3 * ROW - 0.2, H + 0.15)
