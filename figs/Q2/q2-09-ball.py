"""Q2, Chapter 9, fig:spn-ball. The ball of directions with one marked point, and its two amplitudes.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import clock, ket, near, spin  # noqa: E402

T, F, TURN, LIFT = 60, 45, math.radians(-25), math.radians(20)
S = spin(T, F)
assert near(S[0], 0.866, 3) and near(abs(S[1]), 0.5, 9)
ALT = ("Picture a: a ball seen a little from above, with its equator and three axes. The upper pole is marked plus z and the "
       "lower pole minus z. An arrow from the centre points to a place in the upper half, 60 degrees from the upper pole and 45 degrees "
       "around from the axis x towards y. Dashed lines lead from its tip to the plane of the equator. Picture b: two "
       "clocks. The hand of the first is 0.87 long and points to the right. The hand of the second is 0.50 long and points "
       "up to the right at 45 degrees.")


def flat(p):
    """A point of space on the page: x comes to the reader, y goes to the right, z up."""
    x = p[0] * math.cos(TURN) - p[1] * math.sin(TURN)
    y = p[0] * math.sin(TURN) + p[1] * math.cos(TURN)
    return y, p[2] * math.cos(LIFT) - x * math.sin(LIFT)


def depth(p):
    return p[0] * math.cos(TURN) - p[1] * math.sin(TURN)


def on(t, f):
    t, f = math.radians(t), math.radians(f)
    return math.sin(t) * math.cos(f), math.sin(t) * math.sin(f), math.cos(t)


@figure("q2-09-ball", size=(FULL, 2.9), panels=2, share=False, alt=ALT)
def ball(a, b):
    a.circle((0, 0), 1.0, color="ink", width=style.AXIS)
    ring = [on(90, k) for k in range(0, 361, 3)]
    for p, q in zip(ring, ring[1:]):
        if depth(p) + depth(q) > 0:
            a.segment(flat(p), flat(q), color="muted", width=style.AXIS)
    a.path([flat(p) for p in (on(90, k) for k in range(115, 296, 3))], color="muted", width=style.AXIS, dash="dashed")
    for p, name, pos in (((1.35, 0, 0), "x", "below"), ((0, 1.3, 0), "y", "right"), ((0, 0, 1.3), "z", "above")):
        a.arrow((0, 0), flat(p), color="muted", width=style.AXIS)
        a.label(flat(p), name, pos=pos, size="footnotesize", gap=3)
    n = on(T, F)
    foot = (n[0], n[1], 0)
    a.segment(flat(n), flat(foot), color="ink", width=style.CTRL, dash="dashed")
    a.segment((0, 0), flat(foot), color="ink", width=style.CTRL, dash="dashed")
    a.path([flat(tuple(0.42 * v for v in on(k, F))) for k in range(0, T + 1, 4)], color="ink", width=style.AXIS)
    a.path([flat(tuple(0.5 * v for v in on(90, k))) for k in range(0, F + 1, 3)], color="ink", width=style.AXIS)
    m = flat(tuple(0.56 * v for v in on(T / 2, F)))
    a.label(m, r"\theta", pos="center", size="footnotesize")
    m = flat(tuple(0.68 * v for v in on(90, F / 2)))
    a.label(m, r"\phi", pos="center", size="footnotesize")
    a.arrow((0, 0), flat(n), color="accent", width=style.CURVE)
    for z, name in ((1, "+z"), (-1, "-z")):
        p = flat((0, 0, z))
        a.point(p, color="ink")
        a.label(p, ket(name), pos="above left" if z > 0 else "below", size="footnotesize", gap=5)
    a.view(-1.6, 1.6, -1.35, 1.5)
    clock(b, (0, 0), S[0], 1.0)
    clock(b, (2.4, 0), S[1], 1.0)
    b.label((0, -1), r"\cos\tfrac{\theta}{2}", pos="below", gap=5)
    b.label((2.4, -1), r"e^{i\phi}\sin\tfrac{\theta}{2}", pos="below", gap=5)
    b.view(-1.2, 3.6, -1.9, 1.2)
    a.caption, b.caption = "a direction", "its state"
