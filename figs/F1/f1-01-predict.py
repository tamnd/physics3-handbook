"""F1, Chapter 1, fig:fer-predict. A log number line from 1 to 100 000 for the guess of the number of piano tuners.

Each power of ten has the same length, with the ticks of 2 to 9 between them, so that the reader can mark a guess and
two bounds and see where the middle of the bounds lies on the line.
"""

import math

from phb.figlib import WIDE, figure, style

from _f1_01 import big

X0, DEC = 0.25, 0.75          # the place of 1 and the length of each power of ten, in inches

ALT = ("A horizontal number line on a log scale, with long ticks at 1, 10, 100, 1000, 10 000 and 100 000, equally "
       "spaced, and short ticks for 2 to 9 times each power of ten between them. The words above the line read: "
       "number of piano tuners in the Chicago area.")


def x(v):
    return X0 + DEC * math.log10(v)


@figure("f1-01-predict", size=(WIDE, 0.9), alt=ALT)
def predict(c):
    c.path([(x(1) - 0.1, 0), (x(1e5) + 0.15, 0)], color="ink", width=style.AXIS, arrow="->")
    for k in range(6):
        v = 10**k
        c.tick((x(v), 0), (0, 1), length=6)
        c.label((x(v), 0), big(v), pos="below", gap=4)
        if k < 5:
            for m in range(2, 10):
                c.tick((x(m * v), 0), (0, 1), length=3, color="muted")
    c.text(((x(1) + x(1e5)) / 2, 0.3), "number of piano tuners in the Chicago area", pos="center")
