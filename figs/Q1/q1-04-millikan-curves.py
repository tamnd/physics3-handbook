"""Q1, Chapter 4, fig:pho-millikan-curves. Millikan's Table I for sodium (1916), the square root of the deflection
of the electrometer against the potential P of the sodium for six lines of mercury, with the least-squares line of
each and the point where it meets the axis, the stopping reading P_s. The misprint of the line 4339 is corrected."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_04b import ENDS, LINES, PS  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A plot of the square root of the deflection, from 0 to 10, against the potential P of the sodium from "
       "minus 2.4 to 0.8 volts. Six groups of four or five dots, labelled 5461, 4339, 4047, 3650, 3126 and 2535 "
       "from left to right, each lie close to a straight line that falls to the right and meets the horizontal "
       "axis. The lines meet the axis at about minus 2.03, minus 1.46, minus 1.29, minus 0.89, minus 0.33 and "
       "plus 0.60 volts, marked by open circles.")

POS = ("above right", "above left", "above right", "above right", "above right", "above right")


@figure("q1-04-millikan-curves", size=(FULL, 2.7), alt=ALT)
def millikan_curves(c):
    g = ph.Frame(c, (-2.4, 0.8), (0, 10), box=(0, 0, 5.4, 2.6))
    g.axes("P", r"\sqrt{D}", "V", r"mm^{1/2}", xticks=[-2.4, -2, -1.6, -1.2, -0.8, -0.4, 0, 0.4, 0.8],
           yticks=[0, 2, 4, 6, 8, 10])
    for (name, _, pts), (a, b, ps), pos in zip(LINES, ENDS, POS, strict=True):
        top = max(math.sqrt(d) for _, d in pts) + 0.25
        g.curve(lambda p, a=a, b=b: a + b * p, ps, (top - a) / b, color="accent", width=style.VECTOR, n=2)
        for p, d in pts:
            g.point(p, math.sqrt(d), color="ink", r=1.6)
        p_top, d_top = min(pts, key=lambda t: -t[1])
        c.label(g(p_top, math.sqrt(d_top)), str(name), pos=pos, size="footnotesize")
    for ps in PS:
        g.point(ps, 0, color="accent", hollow=True, r=2.2)
