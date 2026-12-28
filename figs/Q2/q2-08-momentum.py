"""Q2, Chapter 8, fig:hyd-momentum. The momentum in the ground state of hydrogen: measured density, and the chance for each q.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08 import near  # noqa: E402
from _q2_08b import density, table  # noqa: E402

DATA = [tuple(float(x) for x in r) for r in table("Q2", "lohmann1981", "extract", "momentum.csv")]
KIND = {400: "series1", 800: "series2", 1200: "series3"}


def chance(q):
    return 4 * math.pi * q * q * density(q)


def below(top, m=4000):
    return sum(chance(top * (i + 0.5) / m) for i in range(m)) * top / m


assert len(DATA) == 35 and near(density(0), 0.811, 3) and max(r[0] for r in DATA) < 1.5
assert near(below(40), 1, 4) and near(below(0.738), 0.5, 3) and near(1 - below(2), 0.034, 3)
assert max(chance(i / 1000) for i in range(3000)) - chance(1 / math.sqrt(3)) < 1e-5
ALT = ("a: the density of the momentum against q from 0 to 1.5. A smooth curve starts at 0.81 and falls to 0.05 at 1 and to almost nothing at 1.5. Points in three colours with "
       "error bars lie on it. A dashed upright line stands at 1. b: the chance for each piece of q from 0 to 3. The curve starts at zero, has its top "
       "at 0.58 and falls slowly on the right. Three points on it mark 0.58, 0.74 and 1.")


@figure("q2-08-momentum", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def momentum(a, b):
    a.view(-0.75, 4.6, -0.65, 4.0)
    g = ph.Frame(a, (0, 1.5), (0, 0.9), box=(0, 0, 4.0, 3.5))
    g.axes("q", r"\lvert\Phi\rvert^2", "", "", xticks=[0, 0.5, 1, 1.5], yticks=[0.2, 0.4, 0.6, 0.8], over=(0.2, 0.25), grid=False)
    a.segment(g(1, 0), g(1, 0.72), color="muted", width=style.CTRL, dash="dashed")
    a.text(g(1, 0.72), "Bohr's circle", pos="above", size="footnotesize", gap=2)
    a.path([g(i / 60, density(i / 60)) for i in range(91)], color="ink", width=style.CURVE)
    for e, color in KIND.items():
        part = [r for r in DATA if r[3] == e]
        g.errorbars([r[0] for r in part], [r[1] for r in part], [r[2] for r in part], color=color, r=1.5, cap=2.0)
    for i, (e, color) in enumerate(KIND.items()):
        at = g(1.12, 0.56 - 0.085 * i)
        a.point(at, color=color, r=1.8)
        a.label(at, rf"{e}\,\mathrm{{eV}}", pos="right", size="footnotesize", gap=4)
    a.caption = "the density"
    b.view(-0.6, 4.75, -0.65, 4.0)
    h = ph.Frame(b, (0, 3), (0, 1.2), box=(0, 0, 4.1, 3.5))
    h.axes("q", "P_q", "", "", xticks=[0, 1, 2, 3], yticks=[0.5, 1], over=(0.2, 0.25), grid=False)
    b.path([h(i / 40, chance(i / 40)) for i in range(121)], color="ink", width=style.CURVE)
    for q, words in ((1 / math.sqrt(3), "most frequent, 0.58"), (0.738, "median, 0.74"), (1.0, "root of the mean square, 1")):
        b.segment(h(q, 0), h(q, chance(q)), color="muted", width=style.CTRL, dash="dotted")
        b.point(h(q, chance(q)), color="ink", r=1.8)
        b.text(h(q, chance(q)), words, pos="above right" if q < 0.6 else "right", size="footnotesize", gap=5)
    b.caption = "the chance"
