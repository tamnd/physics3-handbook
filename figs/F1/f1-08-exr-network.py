"""F1, Chapter 8, fig:bio-exr-network. A network that branches in three at each level, with the levels k = 0, 1 and 2,
for exr:bio-network-count. The ends are dots in the accent.
"""

import math

from phb.figlib import HALF, figure

ALT = ("A tree of tubes drawn upward. One thick tube, marked k = 0, splits into three thinner tubes, marked k = 1. "
       "Each of these splits into three still thinner tubes, marked k = 2, and each of the nine ends in a small dot "
       "in the accent.")


def branch(c, x, y, ang, length, width, level, nmax, mids):
    x1, y1 = x + length * math.cos(ang), y + length * math.sin(ang)
    c.path([(x, y), (x1, y1)], color="ink", width=width)
    mids.setdefault(level, []).append(y1 - length * math.sin(ang) / 2)
    if level == nmax:
        c.circle((x1, y1), 0.035, color="accent", width=0.4, fill="accent")
        return
    spread = 0.75 if level == 0 else 0.42
    for s in (-1, 0, 1):
        branch(c, x1, y1, ang + s * spread, length * 3 ** (-1 / 3), width * 3 ** (-1 / 2), level + 1, nmax, mids)


@figure("f1-08-exr-network", size=(HALF, 2.3), alt=ALT)
def exr_network(c):
    mids = {}
    branch(c, 1.45, 0.0, math.pi / 2, 0.8, 3.0, 0, 2, mids)
    for k, ys in mids.items():
        c.label((0.0, sum(ys) / len(ys)), f"k = {k}", pos="right", gap=0)
