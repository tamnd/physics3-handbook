"""Q2, Chapter 13, fig:tdp-ex-nuclei. The resonances of three nuclei against the field, from the paper of 1939.
"""

import os
import sys

from phb.figlib import figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13 import RESONANCES, near  # noqa: E402

SETS = {"Li6": ("LiCl", "LiF", "Li2"), "Li7": ("LiCl", "LiF"), "F19": ("NaF", "LiF")}
KEPT = {"Li6": (0.2742, 0.3405, 0.3506), "Li7": (0.1278, 0.2133, 0.3399, 0.3992), "F19": (0.1053, 0.1407, 0.1949)}
DATA = {n: [(b, f) for m, _, f, b in RESONANCES if m == n and b in KEPT[n]] for n in SETS}
SLOPE = {n: sum(f / b for b, f in d) / len(d) for n, d in DATA.items()}
assert [len(d) for d in DATA.values()] == [3, 4, 3]
assert near(SLOPE["Li7"], 16.5, 1) and near(SLOPE["Li6"], 6.25, 1) and near(SLOPE["F19"], 40.0, 1)
ALT = ("The frequency of the resonance in megahertz against the steady field from 0 to 0.42 tesla. Three points of fluorine 19 lie on a steep line, 4.2 at 0.105 and 7.8 at 0.195. "
       "Four points of lithium 7 lie on a line that reaches 6.6 at 0.40. Three points of lithium 6 lie on a flat line, 2.2 at 0.35. All lines go through zero. "
       "A dashed line for a proton is a little steeper than the one of fluorine.")


@figure("q2-13-ex-nuclei", size=(4.6, 2.9), alt=ALT)
def nuclei(c):
    f = ph.Frame(c, (0, 0.42), (0, 9), box=(0, 0, 8, 4.6))
    f.axes("B_0", "f", "T", "MHz", xticks=(0, 0.1, 0.2, 0.3, 0.4), yticks=(0, 2, 4, 6, 8), over=(0.3, 0.25))
    c.segment(f(0, 0), f(9 / 42.58, 9), color="ink", width=style.VECTOR, dash="dashed")
    for (n, d), name, col, end in zip(DATA.items(), (r"{}^{6}\mathrm{Li}", r"{}^{7}\mathrm{Li}", r"{}^{19}\mathrm{F}"), ("ink", "accent", "ink"), (0.41, 0.41, 0.222)):
        c.segment(f(0, 0), f(end, SLOPE[n] * end), color=col, width=style.AXIS)
        for b, y in d:
            f.point(b, y, color=col, r=2.4)
        c.label(f(0.3 if end > 0.3 else 0.17, SLOPE[n] * (0.3 if end > 0.3 else 0.17)), name, pos="below right", color=col, gap=5)
    c.text(f(0.155, 42.58 * 0.155), "proton", pos="above left", gap=5)
