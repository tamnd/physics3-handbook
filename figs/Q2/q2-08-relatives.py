"""Q2, Chapter 8, fig:hyd-relatives. Size against binding energy for atoms with two particles, both axes in factors of ten.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_08 import near  # noqa: E402

EE = 1.439964548 / 2  # e^2/(8 pi eps_0) in eV nm
assert near(EE, 0.720, 3)
# a in nm, energy unit in eV
H, PS, MU, HE = (0.052947, 13.598), (0.10584, 6.803), (0.2847e-3, 2528.0), (0.026462, 54.415)
CU = (1.04, 0.092)
assert all(abs(a * e / EE - 1) < 0.002 for a, e in (H, PS, MU)) and abs(HE[0] * HE[1] / EE - 2) < 0.004
assert near(H[0] * 110 ** 2 / 1000, 0.64, 2) and CU[0] * CU[1] < EE / 7 and CU[0] * 25 ** 2 == 650
ALT = ("Both axes go up in factors of ten: size from a ten-thousandth of a nanometre to a thousand nanometres, energy from a ten-thousandth to ten thousand electronvolts. "
       "One straight line falls from the upper left to the lower right. On it lie, from the top, hydrogen with a muon, hydrogen, positronium close below it, and at the "
       "other end hydrogen with n = 110. The point of the helium ion lies a little above the line. A row of points for copper oxide runs along below the line down to n = 25.")


def power(k):
    return "1" if k == 0 else "10" if k == 1 else f"10^{{{k}}}"


@figure("q2-08-relatives", size=(FULL, 3.1), alt=ALT)
def relatives(c):
    c.view(-1.0, 9.9, -0.7, 5.0)
    g = ph.Frame(c, (-4, 3.4), (-4.2, 4.2), box=(0, 0, 8.6, 4.5))
    xs, ys = range(-4, 4), range(-4, 5, 2)
    g.axes(r"n^2a/\mathrm{nm}", r"(E_\mathrm{R}/n^2)/\mathrm{eV}", "", "", xticks=list(xs), yticks=list(ys), xticklabels=[power(k) for k in xs],
           yticklabels=[power(k) for k in ys], over=(0.25, 0.3), grid=True)

    def at(x, e):
        return g(math.log10(x), math.log10(e))

    def line(size, energy, z, **kw):
        c.path([at(size, z * EE / size), at(z * EE / energy, energy)], **kw)

    line(1.6e-4, 5.5e-4, 1, color="ink", width=style.CURVE)
    for (a, e), words, pos in ((MU, "hydrogen with a muon", "above right"), (H, "hydrogen", "below left"), (PS, "positronium", "above right")):
        c.point(at(a, e), color="ink", r=2.0)
        c.text(at(a, e), words, pos=pos, size="footnotesize", gap=3)
    c.point(at(*HE), color="series2", r=2.0)
    c.label(at(*HE), r"\mathrm{He^+}", pos="above right", size="footnotesize", color="series2", gap=3)
    c.point(at(H[0] * 110 ** 2, H[1] / 110 ** 2), color="ink", r=2.0)
    c.text(at(H[0] * 110 ** 2, H[1] / 110 ** 2), "hydrogen, $n = 110$", pos="above right", size="footnotesize", gap=3)
    for n in range(2, 26):
        c.point(at(CU[0] * n * n, CU[1] / n ** 2), color="series1", r=1.2)
    c.text(at(CU[0] * 4, CU[1] / 4), "in copper oxide, $n = 2$ to 25", pos="left", size="footnotesize", color="series1", gap=6)
