"""F1, Chapter 1, fig:fer-exr-log-axis. A log axis from 1 to 100 000 with the points A = 3, B = 300, C = 200 and
D = 50 000, for the reader to read off and to find midpoints on.
"""

import math

from phb.figlib import FULL, figure, style

from _f1_01 import big

X0, DEC = 0.2, 0.95
POINTS = [("A", 3), ("B", 300), ("C", 200), ("D", 50000)]

ALT = ("A horizontal number line on a log scale, with long ticks at 1, 10, 100, 1000, 10 000 and 100 000, equally "
       "spaced, and short ticks for 2 to 9 times each power of ten. Four dots are marked on the line with the "
       "letters A, B, C and D above them: A between 1 and 10, about half the way; B and C close together between "
       "100 and 1000, C to the left of B; and D between 10 000 and 100 000, past the middle.")


def x(v):
    return X0 + DEC * math.log10(v)


@figure("f1-01-exr-log-axis", size=(FULL, 0.9), alt=ALT)
def log_axis(c):
    c.path([(x(1) - 0.1, 0), (x(1e5) + 0.15, 0)], color="ink", width=style.AXIS, arrow="->")
    for k in range(6):
        v = 10**k
        c.tick((x(v), 0), (0, 1), length=6)
        c.label((x(v), 0), big(v), pos="below", gap=4)
        if k < 5:
            for m in range(2, 10):
                c.tick((x(m * v), 0), (0, 1), length=3, color="muted")
    for name, v in POINTS:
        c.point((x(v), 0), color="accent", r=2.2)
        c.label((x(v), 0.04), f"\\mathrm{{{name}}}", pos="above", gap=4, color="accent")
