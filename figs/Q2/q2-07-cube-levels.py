"""Q2, Chapter 7, fig:agm-cube-levels. The levels of an electron in a cube of 1 nm and in a box of 1 x 1 x 1.2 nm.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07 import levels  # noqa: E402

CUBE, LONG = levels((1, 1, 1))[:5], levels((1, 1, 1.2))[:8]
assert [(f"{e:.2f}", len(s)) for e, s in CUBE] == [("1.13", 1), ("2.26", 3), ("3.38", 3), ("4.14", 3), ("4.51", 1)]
assert [(f"{e:.2f}", s[0]) for e, s in LONG] == [("1.01", "111"), ("1.80", "112"), ("2.14", "211"), ("2.93", "212"),
                                                 ("3.10", "113"), ("3.27", "221"), ("4.02", "311"), ("4.05", "222")]
ALT = ("Energy levels from 1 to 4.6 electronvolts in two columns. Left, the cube: 111 at 1.13 with one short line, 211, 121 "
       "and 112 at 2.26 with three lines, 221, 212 and 122 at 3.38, 311, 131 and 113 at 4.14, and 222 at 4.51. Right, the "
       "longer box: 111 at 1.01, 112 at 1.80, 211 and 121 at 2.14, 212 and 122 at 2.93, 113 at 3.10, 221 at 3.27, 311 and "
       "131 at 4.02, and 222 at 4.05. Thin dashed lines join the levels of the cube with their parts.")


@figure("q2-07-cube-levels", size=(FULL, 3.5), alt=ALT)
def cube(c):
    k, d, g = 1.75, 0.46, 0.1
    c.arrow((0, k * 0.8), (0, k * 4.8), color="ink", width=style.AXIS)
    c.label((0, k * 4.8), r"E\ (\mathrm{eV})", pos="above", size="footnotesize")
    for e in (1, 2, 3, 4):
        c.tick((0, k * e), (1, 0))
        c.label((0, k * e), str(e), pos="left", size="footnotesize", gap=3, tick=True)

    def bars(x, y, n):
        w = n * d + (n - 1) * g
        for i in range(n):
            u = x - w / 2 + i * (d + g)
            c.segment((u, y), (u + d, y), color="accent", width=style.CURVE)
        return x - w / 2, x + w / 2

    left, right, where = 3.6, 6.4, {}
    for e, s in CUBE:
        a, b = bars(left, k * e, len(s))
        c.label((left - 0.85, k * e), r",\ ".join(s), pos="left", size="footnotesize", gap=3)
        for n in s:
            where[n] = (left + 0.85, k * e)
    for e, s in LONG:
        a, b = bars(right, k * e, len(s))
        y = k * e + {"311": -0.07, "222": 0.13}.get(s[0], 0)
        c.label((right + 0.6, y), r",\ ".join(s), pos="right", size="footnotesize", gap=3)
        c.segment((where[s[0]][0], where[s[0]][1]), (right - 0.6, k * e), color="muted", width=style.CTRL, dash="dashed")
    c.text((left, k * 0.62), "cube", pos="below", size="footnotesize")
    c.text((right, k * 0.62), "longer box", pos="below", size="footnotesize")
