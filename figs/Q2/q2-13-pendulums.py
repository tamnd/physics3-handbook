"""Q2, Chapter 13, fig:tdp-lab-setup. Two pendulums of nuts on one slack string between two chairs.
"""

import os
import sys

from phb.figlib import figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_13b import APART, SAG, SPAN, THREAD, near  # noqa: E402

MORE = 0.05  # m, the extra length of the second thread in the picture
KNOT = APART / 2
assert near(SPAN, 0.60, 9) and near(THREAD, 0.50, 9)
ALT = ("A string hangs between the backs of two chairs, 60 centimetres apart. From two knots, 20 centimetres apart and 4 centimetres below the line between the chairs, "
       "hang two threads with nuts at their ends. Thread 1 on the left is 50 centimetres long. Thread 2 on the right is longer, and the extra length is marked with Delta L.")


@figure("q2-13-pendulums", size=(4.6, 3.3), alt=ALT)
def pendulums(c):
    m = SPAN / 2
    for s in (-1, 1):
        c.region([(s * m, -0.62), (s * m, 0.02), (s * (m + 0.03), 0.02), (s * (m + 0.03), -0.62)], color="muted", k=0.5, edge="ink")
        c.region([(s * m, -0.33), (s * (m + 0.2), -0.33), (s * (m + 0.2), -0.30), (s * m, -0.30)], color="muted", k=0.5, edge="ink")
        c.region([(s * (m + 0.17), -0.62), (s * (m + 0.17), -0.33), (s * (m + 0.2), -0.33), (s * (m + 0.2), -0.62)], color="muted", k=0.5, edge="ink")
        for k in range(3):
            c.region([(s * (m + 0.04), -0.30 + 0.035 * k), (s * (m + 0.17), -0.30 + 0.035 * k), (s * (m + 0.17), -0.27 + 0.035 * k), (s * (m + 0.04), -0.27 + 0.035 * k)],
                     color="ink", k=0.8, edge="ink", width=style.AXIS)
    c.path([(-m, 0), (-KNOT, -SAG), (KNOT, -SAG), (m, 0)], color="ink", width=style.CURVE)
    c.segment((-m, 0), (m, 0), color="muted", width=style.CONSTR, dash="dashed")
    for x, more, name in ((-KNOT, 0, "1"), (KNOT, MORE, "2")):
        y = -SAG - THREAD - more
        c.segment((x, -SAG), (x, y + 0.02), color="ink", width=style.VECTOR)
        for k in range(3):
            c.circle((x + 0.016 * (k - 1), y - 0.008 * (k % 2)), 0.014, color="ink", width=style.VECTOR)
        c.text((x, y - 0.02), name, pos="below", gap=5)
    ph.dimension(c, (-m, 0.05), (m, 0.05), r"60\,\mathrm{cm}")
    ph.dimension(c, (KNOT, -SAG - 0.09), (-KNOT, -SAG - 0.09), r"20\,\mathrm{cm}")
    ph.dimension(c, (-KNOT - 0.06, -SAG - THREAD), (-KNOT - 0.06, -SAG), r"50\,\mathrm{cm}")
    ph.dimension(c, (KNOT + 0.06, -SAG - THREAD), (KNOT + 0.06, -SAG - THREAD - MORE), r"\Delta L")
    c.segment((KNOT, -SAG - THREAD), (KNOT + 0.075, -SAG - THREAD), color="muted", width=style.CONSTR, dash="dashed")
    c.view(-0.54, 0.54, -0.68, 0.12)
