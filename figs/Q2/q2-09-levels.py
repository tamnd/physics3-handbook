"""Q2, Chapter 9, fig:spn-levels. The two levels of an electron in a field, and the directions of spin and moment.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import ket, near  # noqa: E402

SLOPE = 1e6 * 4.135668e-15 * 28.025e9 / 2  # micro-electronvolts for each tesla
assert near(2 * SLOPE, 116, 0)
ALT = ("Picture a: energy against the field from 0 to 1.2 tesla. Two straight lines start together at zero. The line of plus z "
       "rises and the line of minus z falls. At one tesla an arrow between them is marked 116 micro-electronvolts. Picture b: "
       "two level lines one above the other, and the field as an arrow that points up. On the upper level the arrow of the spin "
       "points up and that of the moment down. On the lower level it is the other way round.")


@figure("q2-09-levels", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def levels(a, b):
    g = ph.Frame(a, (0, 1.2), (-80, 80), box=(0, 0, 4.2, 3.2))
    g.axes("B", r"E\ (\mu\mathrm{eV})", "T", "", xticks=[0, 0.5, 1], yticks=[-50, 0, 50], over=(0.12, 0.1))
    for s, name in ((1, "+z"), (-1, "-z")):
        g.curve(lambda x, s=s: s * SLOPE * x, n=2, color="ink")
        a.label(g(0.45, s * SLOPE * 0.45), ket(name), pos="above" if s > 0 else "below", size="footnotesize", gap=8)
    a.arrow(g(1, -SLOPE + 1), g(1, SLOPE - 1), color="accent", width=style.VECTOR, both=True)
    a.label(g(1, -14), r"116\ \mu\mathrm{eV}", pos="left", size="footnotesize", gap=4, color="accent")
    for s, name in ((1, "+z"), (-1, "-z")):
        y = 1.15 * s
        b.segment((0, y), (3.4, y), color="ink", width=style.CURVE)
        b.label((0, y), ket(name), pos="left", size="footnotesize", gap=4)
        for x, way, color in ((1.0, s, "ink"), (2.4, -s, "accent")):
            b.arrow((x, y - 0.6 * way), (x, y + 0.6 * way), color=color, width=style.CURVE)
    b.text((1.0, 1.8), "spin", pos="above", size="footnotesize", gap=4)
    b.text((2.4, 1.8), "moment", pos="above", size="footnotesize", gap=4, color="accent")
    b.arrow((4.5, -1.6), (4.5, 1.6), color="muted", width=style.CURVE)
    b.label((4.5, 1.6), r"\mathbf{B}", pos="above", size="footnotesize", gap=4)
    b.view(-1.0, 5.1, -2.0, 2.3)
    a.caption, b.caption = "two levels", "spin and moment"
