"""Q2, Chapter 2, fig:sst-box-levels. The first four states of an electron in a box of 1 nm, each drawn at the height of
its energy, and the angle by which its clock turns in 0.5 fs, 360 degrees E t/h (asserted: 16, 65, 147, 262).
"""

import math
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_02 import E1, HPL, box  # noqa: E402

TURN = [360 * n * n * E1 * 0.5 / HPL for n in range(1, 5)]
assert [f"{t:.0f}" for t in TURN] == ["16", "65", "147", "262"]
ALT = ("A box with walls at 0 and a, one nanometre apart. Four waves stand above each other, at the heights 0.376, "
       "1.504, 3.384 and 6.016 electronvolts, with one, two, three and four half waves. To the right of each wave is "
       "a round dial. Its hand has turned clockwise from the top, by 16, 65, 147 and 262 degrees.")


@figure("q2-02-box-levels", size=(WIDE, 3.0), alt=ALT)
def box_levels(c):
    g = ph.Frame(c, (0, 1), (0, 7), box=(0, 0, 4.6, 5.6))
    g.axes("x", "E", "", "eV", xticks=[], yticks=[0, 2, 4, 6], over=(0.1, 0.0))
    c.segment(g(1, 0), g(1, 7), color="ink", width=style.VECTOR)
    c.segment(g(0, 0), g(0, 7), color="ink", width=style.VECTOR)
    c.label(g(0, 0), "0", pos="below", size="footnotesize")
    c.label(g(1, 0), "a", pos="below", size="footnotesize")
    for n in range(1, 5):
        e = n * n * E1
        c.segment(g(0, e), g(1, e), color="muted", width=style.CTRL, dash="dashed")
        g.curve(lambda x, n=n, e=e: e + 0.4 * box(n, x), n=241, color="accent")
        x, y = g(1, e)
        c.label((x, y), rf"\psi_{n}", pos="right", gap=5)
        m, r, turn = x + 1.6, 0.27, math.radians(TURN[n - 1])
        c.circle((m, y), r, color="ink", width=style.AXIS)
        c.arrow((m, y), (m + r * math.sin(turn), y + r * math.cos(turn)), color="accent", width=style.VECTOR)
