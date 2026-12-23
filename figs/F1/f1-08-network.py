"""F1, Chapter 8, fig:bio-network. A network that branches in two at each level, as in the model of West, Brown and
Enquist (1997), with levels k = 0 to 3. From one level to the next the radius falls by the factor 2^(-1/2), so that
the total area of the tubes stays the same, and the length by the factor 2^(-1/3), so that the tubes of each level
fill the same volume. The ends, the dots in the accent, have the same size in every animal.
"""

import math

from phb.figlib import WIDE, figure

N = 3
L0, W0 = 0.75, 3.2


def branch(c, x, y, ang, length, width, level, ends, mids):
    x1, y1 = x + length * math.cos(ang), y + length * math.sin(ang)
    c.path([(x, y), (x1, y1)], color="ink", width=width)
    mids.setdefault(level, []).append(((x + x1) / 2, (y + y1) / 2))
    if level == N:
        c.circle((x1, y1), 0.035, color="accent", width=0.4, fill="accent")
        ends.append((x1, y1))
        return
    spread = 0.62 - 0.1 * level
    for s in (-1, 1):
        branch(c, x1, y1, ang + s * spread, length * 2 ** (-1 / 3), width * 2 ** (-1 / 2), level + 1, ends, mids)


ALT = ("A tree of tubes drawn upward from one thick tube at the bottom, marked k = 0. It splits into two thinner, "
       "shorter tubes, k = 1, then four, k = 2, then eight, k = 3. Each of the eight tubes ends in a small dot in the "
       "accent, marked ends. At the right, the rules read: radius times 2 to the minus 1/2, length times 2 to the "
       "minus 1/3, at each level.")


@figure("f1-08-network", size=(WIDE, 2.7), alt=ALT)
def network(c):
    ends, mids = [], {}
    branch(c, 1.6, 0.0, math.pi / 2, L0, W0, 0, ends, mids)
    for k in range(N + 1):
        ym = sum(p[1] for p in mids[k]) / len(mids[k])
        c.label((0.0, ym), f"k = {k}", pos="right", gap=0)
    top = max(e[1] for e in ends)
    c.text((max(e[0] for e in ends) + 0.1, top), "ends", pos="right", gap=2, color="accent")
    c.label((3.15, 1.25), r"r_{k+1} = 2^{-1/2}\, r_k", pos="right", gap=0)
    c.label((3.15, 0.9), r"l_{k+1} = 2^{-1/3}\, l_k", pos="right", gap=0)
