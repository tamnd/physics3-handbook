"""S15, Chapter 1, fig:fan-galileo (sec:fan-launch-angle). Galileo's table of 1638 (data/S15/galileo-1638-range-table,
GAL of _s15_01b.py). (a) Each number of the table, at both of its angles (90 dots, one at 45 degrees), against the
curve 10000 sin 2 theta. (b) The number of the table minus 10000 sin 2 theta rounded to a whole number, at each angle
from 45 to 89 degrees: 28 of the 45 are 0, and none is larger than 3 (the -3 at 68 degrees).
"""

import math

from _s15_01b import GAL, GAL_DIFF

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert GAL_DIFF.count(0) == 28 and min(GAL_DIFF) == -3 and max(GAL_DIFF) == 1

ALT = ("Two graphs. (a) Numbers from 0 to 10000 against the launch angle theta in degrees, from 0 to 90. A curve "
       "rises from 0 at 0 degrees to 10000 at 45 degrees and falls back to 0 at 90 degrees, the same on both sides. "
       "Dots for the numbers of the table lie on the curve. (b) The difference, from minus 3 to plus 3, against the "
       "launch angle from 45 to 90 degrees. The dots lie at 0, plus 1 or minus 1, with two lower ones near 67 and "
       "68 degrees, at minus 2 and minus 3.")


@figure("s15-01-galileo", size=(5.1, 1.9), panels=2, aspect="auto", alt=ALT)
def galileo(a, b):
    a.caption = r"the table and $10000\sin 2\theta$"
    fa = ph.Frame(a, (0, 90), (0, 10000), box=(0, 0, 2.0, 1.4))
    fa.axes(r"\theta", "", "^\\circ", xticks=[0, 45, 90], yticks=[0, 5000, 10000], over=(0.12, 0.1))
    fa.curve(lambda t: 10000 * math.sin(math.radians(2 * t)), 0, 90, color="series1")
    for t, u, n in GAL:
        fa.point(t, n, r=0.9, color="series2")
        if u != t:
            fa.point(u, n, r=0.9, color="series2")
    b.caption = r"the table minus $10000\sin 2\theta$"
    fb = ph.Frame(b, (45, 90), (-3, 3), box=(0, 0, 2.0, 1.4))
    fb.axes(r"\theta", "", "^\\circ", xticks=[45, 60, 75, 90], yticks=[-3, -2, -1, 0, 1, 2, 3], over=(0.12, 0.1))
    b.path([fb(45, 0), fb(90, 0)], color="ink", width=style.CONSTR)
    for t, _, _ in GAL:
        d = GAL_DIFF[[r[0] for r in GAL].index(t)]
        fb.point(t, d, r=1.5, color="series2")
