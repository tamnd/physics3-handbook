"""Q2, Chapter 11, fig:ptb-bump. The densities of the first three states of a box of 1 nm, with the part over a bump in the middle.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_11 import near  # noqa: E402

def rho(n, x):
    return 2 * math.sin(n * math.pi * x) ** 2


AREA = [sum(rho(n, 0.45 + 0.1 * (i + 0.5) / 400) for i in range(400)) * 0.1 / 400 for n in (1, 2, 3)]
assert near(AREA[0], 0.1984, 1e-4) and near(AREA[1], 0.0065, 1e-4) and near(AREA[2], 0.1858, 1e-4), AREA
ALT = ("Three densities in a box from 0 to 1 nanometre, with one, two and three hills of the height 2. A narrow strip in the middle marks the "
       "bump. The red area over the strip is large for the first and the third state, 0.198 and 0.186. For the second "
       "state it is a tiny notch at the bottom, 0.007.")


@figure("q2-11-bump", size=(FULL, 2.1), panels=3, share=True, alt=ALT)
def bump(*panels):
    for n, (p, area) in enumerate(zip(panels, ("0.198", "0.007", "0.186")), 1):
        g = ph.Frame(p, (0, 1), (0, 2.4), box=(0, 0, 3.0, 2.4))
        p.region([g(0.45, 0), g(0.55, 0), g(0.55, 2.4), g(0.45, 2.4)], color="ink", k=0.9)
        g.axes("x", r"|\psi|^2" if n == 1 else "", "nm", "", xticks=(0, 0.5, 1), yticks=(0, 1, 2), over=(0.12, 0.15), grid=False)
        p.region([g(0.45, 0)] + [g(0.45 + i / 400, rho(n, 0.45 + i / 400)) for i in range(41)] + [g(0.55, 0)], color="accent", k=0.25)
        p.path(g.fn(lambda x: rho(n, x)), color="ink", width=style.CURVE)
        p.text(g(0.5, 2.4), area, pos="above", color="accent", gap=3)
        p.caption = f"$n = {n}$"
