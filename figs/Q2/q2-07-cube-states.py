"""Q2, Chapter 7, fig:agm-cube-states. The states 211 and 121 of a cube and their sum, in the middle plane.
"""

import math

from phb.figlib import FULL, figure, style


def s(n, x):
    return math.sin(n * math.pi * x)


STATES = [lambda x, y: s(2, x) * s(1, y), lambda x, y: s(1, x) * s(2, y),
          lambda x, y: (s(2, x) * s(1, y) + s(1, x) * s(2, y)) / math.sqrt(2)]
T = math.acos(math.sqrt(1 / 3)) / math.pi
TOPS = [((0.25, 0.5), (0.75, 0.5)), ((0.5, 0.25), (0.5, 0.75)), ((T, T), (1 - T, 1 - T))]
BEST = max(STATES[2](i / 200, j / 200) for i in range(201) for j in range(201))
assert abs(STATES[2](T, T) - BEST) < 1e-3 and all(abs(STATES[2](x / 50, 1 - x / 50)) < 1e-12 for x in range(51))
ALT = ("Three squares, seen from above, each with two red spots. a: one spot at the left with a plus sign, one at the right "
       "with a minus sign. b: the plus spot in front, below, and the minus spot at the back, above. c: the plus spot in the "
       "lower left corner and the minus spot in the upper right one. A dashed line between the two spots is the node.")


def ring(f, p, level):
    """The curve |f|^2 = level around the maximum p."""
    out = []
    for i in range(72):
        a = 2 * math.pi * i / 72
        lo, hi = 0.0, 1.0
        r = 0.0
        while f(p[0] + r * math.cos(a), p[1] + r * math.sin(a)) ** 2 > level and r < 1.5:
            r += 0.004
        lo, hi = r - 0.004, r
        for _ in range(12):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if f(p[0] + m * math.cos(a), p[1] + m * math.sin(a)) ** 2 > level else (lo, m)
        out.append((p[0] + lo * math.cos(a), p[1] + lo * math.sin(a)))
    return out


@figure("q2-07-cube-states", size=(FULL, 1.95), panels=3, share=True, alt=ALT)
def states(*canvases):
    k = 3.0
    nodes = (((0.5, 0), (0.5, 1)), ((0, 0.5), (1, 0.5)), ((0, 1), (1, 0)))
    for c, f, tops, node, name in zip(canvases, STATES, TOPS, nodes, ("the state 211", "the state 121", "their sum")):
        for p, sign in zip(tops, "+-"):
            for i in range(7):
                c.region([(k * x, k * y) for x, y in ring(f, p, 0.04 + 0.15 * i)], color="accent", k=0.93 - 0.095 * i)
            c.label((k * p[0], k * p[1]), sign, pos="center")
        c.segment((k * node[0][0], k * node[0][1]), (k * node[1][0], k * node[1][1]), color="muted", width=style.CTRL, dash="dashed")
        c.polygon([(0, 0), (k, 0), (k, k), (0, k)], color="ink", width=style.VECTOR)
        c.view(-0.45, k + 0.1, -0.45, k + 0.1)
        c.caption = name
    c = canvases[0]
    c.label((k / 2, 0), "x", pos="below", size="footnotesize", gap=3)
    c.label((0, k / 2), "y", pos="left", size="footnotesize", gap=3)
