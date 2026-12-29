"""Q2, Chapter 10, fig:idp-screened. The charge that an electron of sodium feels, and the clouds of 3s and 3p.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_10 import near  # noqa: E402
from _q2_10m import SIZES, R, atom, level, shells, top, wave  # noqa: E402

Z = 11
FIELD, E = atom(Z, shells()[Z])
S, P = wave(0, E["3s"], FIELD), wave(1, level(Z, 3, 1, FIELD), FIELD)


def at(v, r):
    return v[min(range(len(R)), key=lambda i: abs(R[i] - r))]


assert near(E["3s"], -5.14, 0.01) and near(level(Z, 3, 1, FIELD), -3.05, 0.01) and near(level(Z, 3, 2, FIELD), -1.52, 0.01)
assert near(at(FIELD, 1), 2.2, 0.06) and at(FIELD, 3.5) < 1.02
assert SIZES[Z - 1] == f"{round(top(S), 2)}:3s"
IN = [i for i in range(len(R)) if 0.02 <= R[i] <= 8.2]
ALT = ("Picture a: the charge against the distance from 0 to 8 Bohr radii. It starts at 11, falls to 2.2 at 1 and is 1 from about "
       "3 on. Picture b: the density of the distance. The red curve for 3s has its largest bump at 3.3 and two small ones "
       "inside, both within the strip from 0 to 1. The black curve for 3p has its largest bump at about 4.5 and one small one inside.")


@figure("q2-10-screened", size=(FULL, 2.3), panels=2, share=True, alt=ALT)
def screened(a, b):
    f = ph.Frame(a, (0, 8), (0, 12), box=(0, 0, 4.4, 3.0))
    g = ph.Frame(b, (0, 8), (0, 0.3), box=(0, 0, 4.4, 3.0))
    for c, h, y in ((a, f, 12), (b, g, 0.3)):
        c.region([h(0, 0), h(1, 0), h(1, y), h(0, y)], color="ink", k=0.88)
    f.axes("r/a_0", "Z(r)", "", "", xticks=range(0, 9, 2), yticks=(0, 1, 4, 8, 11), over=(0.12, 0.3))
    a.path([f(R[i], FIELD[i]) for i in IN], color="accent", width=style.CURVE)
    g.axes("r/a_0", "u^2", "", "", xticks=range(0, 9, 2), yticks=(0, 0.1, 0.2, 0.3), over=(0.12, 0.3))
    for u, color, name in ((P, "ink", "3p"), (S, "accent", "3s")):
        b.path([g(R[i], u[i] ** 2) for i in IN], color=color, width=style.CURVE)
        k = max(range(len(R)), key=lambda i: u[i] ** 2) if name == "3s" else min(range(len(R)), key=lambda i: abs(R[i] - 6.4))
        b.text(g(R[k], u[k] ** 2), name, pos="above" if name == "3s" else "above right", color=color, gap=3)
    a.caption, b.caption = "the charge", "two states"
