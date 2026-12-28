"""Q2, Chapter 5, fig:brk-tree. One photon at 30 degrees and crystals at 0, 45 and 0 degrees.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import ket, near, passes  # noqa: E402

ALT = ("A tree of beams from left to right. A photon with a short arrow at 30 degrees meets the first crystal, marked 0 "
       "degrees. The branch up has the number 0.75, the one down 0.25. The arrows are now level or upright. In each "
       "branch stands a crystal marked 45 degrees, and both of its exits have one half. The arrows lean to the right or "
       "to the left. Each of the four beams meets a crystal marked 0 degrees, and all eight exits at the end have one half.")
X, Y = (0.0, 1.9, 4.3, 6.7, 8.5), {(): 0.0, (1,): 1.28, (-1,): -1.28}
for s in (1, -1):
    for t in (1, -1):
        Y[s, t] = 1.28 * s + 0.64 * t
        Y[s, t, 1], Y[s, t, -1] = Y[s, t] + 0.3, Y[s, t] - 0.3
ANG = (0, 45, 0)


def state(c, x, y, t):
    u, v = ket(t)
    c.arrow((x - 0.2 * u, y - 0.2 * v), (x + 0.2 * u, y + 0.2 * v), color="ink", width=style.VECTOR)


def crystal(c, x, y, t, name):
    r = 0.24
    c.region([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], color="muted", k=0.82, edge="ink")
    if name:
        c.label((x, y - r), rf"{t}^\circ", pos="below", size="footnotesize", gap=3)
    u, v = ket(t)
    c.segment((x - 0.15 * u, y - 0.15 * v), (x + 0.15 * u, y + 0.15 * v), color="ink", width=style.CURVE)


@figure("q2-05-tree", size=(FULL, 3.0), alt=ALT)
def tree(c):
    assert near(passes(ket(0), ket(30)), 0.75, 9) and near(passes(ket(45), ket(90)), 0.5, 9)
    c.arrow((X[0], 0), (X[1] - 0.28, 0), color="accent", width=style.VECTOR)
    state(c, 0.75, 0.32, 30)
    for key in [k for k in Y if k]:
        n = len(key)
        x0, x1, y0, y1 = X[n] + 0.24, X[n + 1] - (0.28 if n < 3 else 0), Y[key[:-1]], Y[key]
        c.arrow((x0, y0), (x1, y1), color="accent", width=style.VECTOR)
        old = (30, 0, 45)[n - 1] if n == 1 or key[-2] == 1 else (30, 90, 135)[n - 1]
        p = passes(ket(ANG[n - 1] + (0 if key[-1] == 1 else 90)), ket(old))
        if n < 3:
            f = 0.3
            c.label((x0 + f * (x1 - x0), y0 + f * (y1 - y0)), f"{p:.2f}", pos="above left" if key[-1] == 1 else "below left",
                    size="footnotesize", gap=2)
            state(c, x0 + 0.78 * (x1 - x0), y0 + 0.78 * (y1 - y0) + 0.3 * key[-1], ANG[n - 1] + (0 if key[-1] == 1 else 90))
        else:
            c.label((x1, y1), f"{p:.2f}", pos="right", size="footnotesize", gap=3)
    for key in [k for k in Y if len(k) < 3]:
        crystal(c, X[len(key) + 1], Y[key], ANG[len(key)], True)
    c.view(-0.1, 9.2, -2.45, 2.4)
