"""Q2, Chapter 12, fig:vwk-helium-atom. The distances in a helium atom, and the charge that one electron sees.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_12 import near  # noqa: E402

Z = 27 / 16


def seen(r):
    x = 2 * Z * r
    return 1 + math.exp(-x) * (1 + x + x * x / 2)


assert near(seen(0), 2, 1e-12) and near(seen(1), 1.34, 0.01) and near(seen(3), 1.002, 0.002)
ALT = ("Picture a: a nucleus with the charge 2e and two electrons. Lines from the nucleus to the electrons are marked r one and r two, a dashed "
       "line between the electrons is marked r one two. Picture b: the charge that one electron feels, against the distance from 0 "
       "to 3 Bohr radii. The red curve starts at 2, is 1.34 at 1 and reaches 1 near 3.")


@figure("q2-12-helium-atom", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def atom(a, b):
    n, p, q = (0, 0), (-1.7, 1.2), (1.9, 0.9)
    a.segment(n, p, color="ink", width=style.VECTOR)
    a.segment(n, q, color="ink", width=style.VECTOR)
    a.segment(p, q, color="accent", width=style.VECTOR, dash="dashed")
    a.label((-0.85, 0.6), "r_1", pos="below left", gap=3)
    a.label((0.95, 0.45), "r_2", pos="below right", gap=3)
    a.label((0.1, 1.05), "r_{12}", pos="above", color="accent", gap=3)
    a.circle(n, 0.2, color="ink", fill="muted")
    a.label((0, -0.2), "+2e", pos="below", gap=3)
    for x, s in ((p, "left"), (q, "right")):
        a.point(x, color="ink", r=3)
        a.label(x, "-e", pos=s, gap=5)
    a.view(-2.6, 2.8, -1.1, 1.9)
    f = ph.Frame(b, (0, 3), (0, 2.2), box=(0, 0, 4.0, 3.0))
    f.axes("r/a_0", "Z(r)", "", "", xticks=range(4), yticks=(0, 1, 2), over=(0.2, 0.2))
    b.segment(f(0, 1), f(3, 1), color="muted", width=style.CTRL, dash="dashed")
    b.curve(f.fn(seen))
    a.caption, b.caption = "the distances", "the charge that is felt"
