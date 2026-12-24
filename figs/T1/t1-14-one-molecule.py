"""T1, Chapter 14, fig:stt-one-molecule. The speed of one molecule through 60 hits.

The molecule starts with the speed 1, in units of v_p. Each hit brings a partner with three velocity components by lot,
normal with the standard deviation 1/sqrt(2), and throws the pair into a new direction by lot, with its energy and
momentum kept. The generator is that of _t1_14, seed 9. Asserted: the slowest and the fastest speed of the 60 and the
number of them above the root-mean-square speed 1.22.
"""

import math

from _t1_14 import lot

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def walk(n=60, seed=9):
    rnd = lot(seed)

    def normal():
        return math.sqrt(-math.log(rnd())) * math.cos(2 * math.pi * rnd())

    v, out = [1.0, 0.0, 0.0], [1.0]
    for _ in range(n):
        w = [normal() for _ in range(3)]
        g = math.dist(v, w) / 2
        z, a = 2 * rnd() - 1, 2 * math.pi * rnd()
        s = math.sqrt(1 - z * z)
        d = (s * math.cos(a), s * math.sin(a), z)
        v = [(p + q) / 2 + g * e for p, q, e in zip(v, w, d)]
        out.append(math.hypot(*v))
    return out


V = walk()
RMS = math.sqrt(1.5)
SLOW, FAST, ABOVE = min(V[1:]), max(V[1:]), sum(v > RMS for v in V[1:])
assert (round(SLOW, 2), round(FAST, 2), ABOVE) == (0.26, 2.1, 27)

ALT = ("A line of steps against the number of hits from 0 to 60. It starts at 1 and jumps up or down at every "
       "hit, between 0.26 and 2.10 times the most likely speed. A dashed line marks the root-mean-square "
       "speed at 1.22, and the steps lie now above it and now below.")


@figure("t1-14-one-molecule", size=(WIDE, 2.4), alt=ALT)
def one_molecule(c):
    f = ph.Frame(c, (0, 60), (0, 2.5), box=(0, 0, 3.8, 1.8))
    f.axes("", r"v/v_\mathrm{p}", "", "", xticks=[0, 10, 20, 30, 40, 50, 60], yticks=[0, 0.5, 1, 1.5, 2],
           over=(0.08, 0.13))
    c.text(f(60, 0), "hits", pos="right", gap=12)
    pts = []
    for k, v in enumerate(V[:60]):
        pts += [f(k, v), f(k + 1, v)]
    c.path([f(0, RMS), f(60, RMS)], color="series2", width=style.VECTOR, dash="dashed")
    c.path(pts, color="series1", width=style.VECTOR)
    c.label(f(60, RMS), r"v_\mathrm{rms}", pos="right", gap=4, color="series2")
