"""Q2, Chapter 9, fig:spn-two-filters. A pair of spins with one filter on each side, and the chances against the angle.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_09 import R2, chance, inner, magnet, near, spin  # noqa: E402

PAIR = ((0, R2), (-R2, 0))  # the amplitudes of the singlet for ++, +-, -+ and --


def pair(u, v):
    """The probability that the first spin is found in the state u and the second one in v."""
    return abs(sum(complex(u[i]).conjugate() * complex(v[j]).conjugate() * PAIR[i][j] for i in (0, 1) for j in (0, 1))) ** 2


for k in range(0, 181, 15):
    s = math.radians(k) / 2
    assert near(pair(spin(20), spin(20 + k)), math.sin(s) ** 2 / 2, 9) and near(pair(spin(20), spin(200 + k)), math.cos(s) ** 2 / 2, 9)
assert near(1000 * pair(spin(0), spin(60)), 125, 9) and near(chance(spin(0), spin(60)), 0.75, 9)
assert near(abs(inner(spin(0), spin(180))), 0, 9)
ALT = ("Picture a: a source in the middle sends one arrow to the left and one to the right. On each side stands a box with an arrow "
       "in it. The arrow n in the left box points up, and the arrow m in the right box is tilted by an angle. Picture b: two "
       "curves against the angle from 0 to 180 degrees. The red one rises from 0 to 0.5, the black one falls from 0.5 to 0. They "
       "meet at 0.25 at 90 degrees.")


@figure("q2-09-two-filters", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def two_filters(a, b):
    a.circle((0, 0), 0.32, color="ink", width=style.CURVE)
    a.text((0, -0.36), "source", pos="below", size="footnotesize", gap=4)
    for s, name, tilt in ((-1, r"\mathbf{n}", 0), (1, r"\mathbf{m}", 50)):
        a.arrow((0.4 * s, 0), (1.55 * s, 0), color="accent", width=style.VECTOR)
        magnet(a, (2.3 * s, 0), None, 1.2, 1.2)
        d = (0.45 * math.sin(math.radians(tilt)), 0.45 * math.cos(math.radians(tilt)))
        a.arrow((2.3 * s - d[0], -d[1]), (2.3 * s + d[0], d[1]), color="ink", width=style.CURVE)
        a.label((2.3 * s, -0.62), name, pos="below", size="footnotesize", gap=4)
    a.view(-3.1, 3.1, -1.3, 1.3)
    g = ph.Frame(b, (0, 180), (0, 0.57), box=(0, 0, 4.2, 2.8))
    g.axes(r"\vartheta", "P", "deg", "", xticks=[0, 45, 90, 135, 180], yticks=[0, 0.25, 0.5], over=(0.12, 0.1))
    g.curve(lambda k: pair(spin(0), spin(k)), n=90, color="accent")
    g.curve(lambda k: pair(spin(0), spin(180 + k)), n=90, color="ink")
    b.label(g(132, 0.46), "P_{++}", pos="above left", size="footnotesize", gap=3, color="accent")
    b.label(g(42, 0.465), "P_{+-}", pos="above right", size="footnotesize", gap=3)
    a.caption, b.caption = "one filter on each side", "two probabilities"
