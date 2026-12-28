"""Q2, Chapter 6, exr:cmt-unknown-films. Two films with unknown axes in both orders. SIMULATED counts, fixed seed.
"""

import math
import os
import random
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_05 import near  # noqa: E402

F, G = 35, 65


def cos2(t):
    return math.cos(math.radians(t)) ** 2


def simulate():
    r, out = random.Random(62), []
    for t in (F, G):
        one = sum(r.random() < cos2(t) for _ in range(10000))
        out.append((one, sum(r.random() < cos2(G - F) for _ in range(one))))
    return out


N = simulate()
assert near(math.degrees(math.acos(math.sqrt(N[0][0] / 1e4))), F, 0) and near(math.degrees(math.acos(math.sqrt(N[1][0] / 1e4))), G, 0)
ALT = (f"Two beams of 10000 photons with a level direction. In picture a the film F comes first. {N[0][0]} photons are left "
       f"behind it and {N[0][1]} behind the film G. In picture b G comes first. {N[1][0]} photons are left behind it and "
       f"{N[1][1]} behind F.")


def row(c, names, counts):
    c.arrow((0, 0), (5.6, 0), color="muted", width=style.VECTOR)
    for x, n in zip((1.7, 3.7), names):
        c.region([(x + 0.26 * math.cos(k * math.pi / 20), 0.62 * math.sin(k * math.pi / 20)) for k in range(40)], color="muted",
                 k=0.82, edge="ink")
        c.label((x, 0.62), n, pos="above", gap=3)
    c.arrow((0.4, 0.45), (1.0, 0.45), color="accent", width=style.VECTOR)
    for x, n in zip((0.7, 2.7, 4.75), (10000, *counts)):
        c.label((x, 0), str(n), pos="below", size="footnotesize", gap=5)
    c.view(-0.1, 5.8, -0.8, 1.1)


@figure("q2-06-ex-counts", size=(FULL, 1.5), panels=2, share=True, alt=ALT)
def counts(a, b):
    row(a, "FG", N[0])
    row(b, "GF", N[1])
    a.caption, b.caption = "F first", "G first"
