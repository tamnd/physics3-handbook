"""Q2, Chapter 11, fig:ptb-drum. The patterns (2, 1) and (1, 2) of a square drum and the two mixtures that belong to a grain.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import near, tones  # noqa: E402

GRAIN = (0.2, 0.4)


def pattern(p, q):
    """The mixture p u21 + q u12, as a function of the place, and the factor that decides its sign."""
    n = math.hypot(p, q)
    sign = lambda x, y: (p * math.cos(math.pi * x) + q * math.cos(math.pi * y)) / n  # noqa: E731
    return lambda x, y: 4 * math.sin(math.pi * x) * math.sin(math.pi * y) * sign(x, y), sign


U, V = pattern(1, 0)[0](*GRAIN), pattern(0, 1)[0](*GRAIN)
assert near(U, 1.81, 5e-3) and near(V, 0.69, 5e-3) and near(pattern(U, V)[0](*GRAIN), 1.94, 5e-3) and near(pattern(-V, U)[0](*GRAIN), 0, 1e-9)
assert near(math.degrees(math.atan2(V, U)), 21, 0.5)
ALT = ("Four squares, each with two hills, a grey one with a plus sign and a white one with a minus sign, and a red node line between them. "
       "Picture a: the line is upright in the middle. Picture b: it lies level in the middle. Picture c: it is a steep curve, "
       "and the black dot sits near the top of the left hill. Picture d: it is a flat curve that runs through the black dot.")


@figure("q2-11-drum", size=(FULL, 1.65), panels=4, share=True, alt=ALT)
def drum(*panels):
    for p, (a, b), name in zip(panels, ((1, 0), (0, 1), (U, V), (-V, U)), ("(2, 1)", "(1, 2)", "moves most", "stands still")):
        u, sign = pattern(a, b)
        tones(p, u, (0, 1, 0, 1), [(0.02, "ink", 0.9), (0.5, "ink", 0.78), (1.0, "ink", 0.62), (1.5, "ink", 0.45)])
        for at in (0.5, 1.0, 1.5):
            for q in ph.contour(lambda x, y: -u(x, y), (0, 1, 0, 1), at, 100):  # noqa: B023
                p.path(q, color="muted", width=style.GRID)
        for q in ph.contour(sign, (0, 1, 0, 1), 0, 60):
            p.path(q, color="accent", width=style.CURVE)
        p.path([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=style.AXIS, closed=True)
        top = max(((x / 40, y / 40) for x in range(41) for y in range(41)), key=lambda q: u(*q))
        low = max(((x / 40, y / 40) for x in range(41) for y in range(41)), key=lambda q: -u(*q))
        p.label(top, "+", pos="center")
        p.label(low, "-", pos="center")
        p.point(GRAIN, color="ink", r=2.4)
        p.view(-0.03, 1.03, -0.03, 1.03)
        p.caption = name
