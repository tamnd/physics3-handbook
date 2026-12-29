"""Q2, Chapter 12, fig:vwk-ramp. An electron of 10 eV that runs up an even ramp of 6 eV.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12b import HB, KE, near, running  # noqa: E402

X0, X1 = -1.0, 6.2


def kin(x):
    return 10 - 1.2 * min(max(x, 0), 5)


assert near(KE * 2 / 3 * (10 ** 1.5 - 8) / 1.2, 67.2, 0.05) and near(67.2 / 2 / math.pi, 10.7, 0.01)
assert all(near(2 * math.pi * math.sqrt(HB / e), la, 1e-3) for e, la in ((10, 0.388), (4, 0.613)))
WAVE = running(kin, X0, X1)
assert all(abs(abs(y) - (10 / kin(x)) ** 0.25) < 0.02 for x, y in WAVE)
ALT = ("Picture a: the potential in electronvolts against the place from minus 1 to 6.2 nanometres. It is zero up to 0, rises evenly to 6 at 5 nanometres "
       "and stays there. A red line at 10 is the energy. Picture b: the real part of the wave over the same places. On the left one "
       "wave is 0.39 nanometres long. Over the ramp the waves get longer, up to 0.61, and higher, by a quarter. Dashed curves touch the crests.")


@figure("q2-12-ramp", size=(FULL, 3.2), panels=2, cols=1, alt=ALT)
def ramp(a, b):
    f = ph.Frame(a, (X0, X1), (0, 12), box=(0, 0, 10, 1.9))
    f.axes("x", "", "nm", "eV", xticks=range(-1, 7), yticks=(0, 5, 10), over=(0.25, 0.2))
    a.segment(f(X0, 10), f(X1, 10), color="accent", width=style.CURVE)
    a.path([f(X0, 0), f(0, 0), f(5, 6), f(X1, 6)], color="ink", width=style.CURVE)
    a.label(f(-0.6, 10), "E", pos="below", color="accent", gap=3)
    a.label(f(2.5, 3), "U", pos="above left", gap=3)
    g = ph.Frame(b, (X0, X1), (-1.5, 1.5), box=(0, 0, 10, 2.4))
    g.axes("x", r"\mathrm{Re}\,\psi", "nm", "", xticks=range(-1, 7), yticks=(-1, 0, 1), over=(0.25, 0.2))
    xs = [X0 + (X1 - X0) * i / 100 for i in range(101)]
    for s in (1, -1):
        b.path([g(x, s * (10 / kin(x)) ** 0.25) for x in xs], color="ink", width=style.CONSTR, dash="dashed")
    b.curve([g(x, y.real) for x, y in WAVE[::5]])
    a.caption, b.caption = "the potential", "the wave"
