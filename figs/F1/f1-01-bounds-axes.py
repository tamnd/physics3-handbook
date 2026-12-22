"""F1, Chapter 1, fig:fer-bounds-axes. The bounds 10 and 1000 with their arithmetic and geometric means, on a linear
axis and on a log axis.

On the linear axis the arithmetic mean 505 is halfway between the bounds; on the log axis the geometric mean 100 is.
"""

import math

from phb.figlib import WIDE, figure, style, tint

A, B = 10, 1000
AM, GM = (A + B) / 2, math.sqrt(A * B)
assert AM == 505 and abs(GM - 100) < 1e-9

ALT = ("Two number lines, one above the other. Each has a shaded bar from a = 10 to b = 1000, a dot for the geometric "
       "mean 100 in the accent and a hollow dot for the arithmetic mean 505. Line a is linear, with ticks at 0, 200, "
       "400, 600, 800 and 1000: the arithmetic mean is halfway along the bar and the geometric mean is close to its "
       "left end. Line b is a log scale, with ticks at 1, 10, 100, 1000 and 10 000 equally spaced: the geometric "
       "mean is halfway along the bar and the arithmetic mean is close to its right end.")

Y_GM, Y_AM = 0.34, 0.58          # the heights of the two names over the line, in inches


def line(c, x, x_end, ticks):
    c.path([(x(ticks[0][0]) - 0.08, 0), (x_end, 0)], color="ink", width=style.AXIS, arrow="->")
    for v, lab in ticks:
        c.tick((x(v), 0), (0, 1), length=4)
        c.label((x(v), 0), lab, pos="below", gap=3)
    c.path([(x(A), 0), (x(B), 0)], color=tint("accent", 0.6), width=5, layer=0)
    for v, name in ((A, "a = 10"), (B, "b = 1000")):
        c.label((x(v), 0.05), name, pos="above", gap=1.5)
    for v, y, words, hollow in ((GM, Y_GM, "geometric mean 100", False), (AM, Y_AM, "arithmetic mean 505", True)):
        c.path([(x(v), 0.04), (x(v), y - 0.07)], color="muted", width=style.CONSTR)
        c.text((x(v), y), words, pos="center", color="ink" if hollow else "accent")
        c.point((x(v), 0), color="accent", hollow=hollow, r=2.2)


@figure("f1-01-bounds-axes", size=(WIDE, 2.6), panels=2, cols=1, alt=ALT)
def bounds_axes(a, b):
    k = 4.4 / 1000
    line(a, lambda v: k * v, k * 1000 + 0.3, [(v, str(v)) for v in range(0, 1001, 200)])
    a.caption = "linear axis"
    dec = 1.1
    line(b, lambda v: dec * math.log10(v), dec * 4 + 0.3, [(1, "1"), (10, "10"), (100, "100"), (1000, "1000"),
                                                         (10000, "10\\,000")])
    b.caption = "log axis"
