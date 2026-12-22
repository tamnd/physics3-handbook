"""F1, Chapter 2, fig:oom-linear-log. The numbers 2, 30, 400, 3000 and 50 000 (a) on a linear axis from 0 to 50 000,
where four of them crowd near zero, and (b) on a log axis from 1 to 10^5, where each has its own place.
"""

import math

from phb.figlib import WIDE, figure, style

from _f1_01 import big, pow10

VALS = [2, 30, 400, 3000, 50000]
LEN = 3.6                          # the length of each axis, in inches
assert max(VALS[:4]) / VALS[4] == 0.06

ALT = ("Two horizontal axes, each with five dots. Panel a is a linear axis from 0 to 50 000 with numbers every 10 000. "
       "Four dots sit on top of each other next to 0, with the label 2, 30, 400 and 3000, and one dot at the right "
       "end is marked 50 000. Panel b is a log axis from 1 to 100 000 with a number at each power of ten. The five "
       "dots are spread along it, each with its value above: 2 near the left end, 30, 400, 3000 and 50 000 near the "
       "right end.")


def axis(c):
    c.path([(-0.05, 0), (LEN + 0.15, 0)], color="ink", width=style.AXIS, arrow="->")


@figure("f1-02-linear-log", size=(WIDE, 1.9), panels=2, cols=1, share=False, alt=ALT)
def linear_log(a, b):
    axis(a)
    for v in range(0, 50001, 10000):
        x = LEN * v / 50000
        a.tick((x, 0), (0, 1), length=6)
        a.label((x, 0), big(v), pos="below", gap=4)
    for v in VALS:
        a.point((LEN * v / 50000, 0), color="accent", r=2.0)
    a.text((LEN * 3000 / 50000, 0.12), "2, 30, 400 and 3000", pos="above right", gap=1)
    a.text((LEN, 0.12), big(50000), pos="above", gap=1)
    a.caption = "linear axis"
    axis(b)
    for k in range(6):
        x = LEN * k / 5
        b.tick((x, 0), (0, 1), length=6)
        b.label((x, 0), pow10(k), pos="below", gap=4)
        if k < 5:
            for m in range(2, 10):
                b.tick((LEN * (k + math.log10(m)) / 5, 0), (0, 1), length=3, color="muted")
    for v in VALS:
        x = LEN * math.log10(v) / 5
        b.point((x, 0), color="accent", r=2.0)
        b.text((x, 0.12), big(v), pos="above", gap=1)
    b.caption = "log axis"
