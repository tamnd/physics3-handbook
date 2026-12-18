"""M1, Chapter 1, fig:timing-error. The relative uncertainty 2 dt / t of g from one timed fall against the height.

t = sqrt(2h/g). A hand stopwatch, dt = 0.05 s: 31 percent at 0.5 m and 13 percent at 3 m. A phone that records the
sound, dt = 0.005 s: ten times smaller.
"""

import math

from _m1_01 import G_MODEL, Frame

from phb.figlib import WIDE, figure


def rel(dt, h):
    return 100 * 2 * dt / math.sqrt(2 * h / G_MODEL)


assert round(rel(0.05, 0.5)) == 31 and round(rel(0.05, 3.0)) == 13

ALT = ("A graph of the relative uncertainty of g in percent against the height of the fall, from 0.5 to 3 metres. "
       "The curve for a hand stopwatch falls from 31 percent to 13 percent. The curve for a phone lies ten times "
       "lower, from 3 percent to 1.3 percent.")


@figure("m1-01-timing-error", size=(WIDE, 2.5), alt=ALT)
def timing(c):
    f = Frame(c, (0, 3.2), (0, 35), (0, 0, 8.0, 4.4))
    f.axes(xlabel="h\\,(\\mathrm{m})", ylabel="2\\,\\delta t / t\\ (\\%)", xticks=[0.5, 1, 1.5, 2, 2.5, 3],
           yticks=[10, 20, 30], xticklabels=["0.5", "1", "1.5", "2", "2.5", "3"])
    for dt, name, col in ((0.05, "\\text{stopwatch}", "series2"), (0.005, "\\text{phone}", "series1")):
        c.curve(f.fn(lambda h: rel(dt, h), 0.5, 3.0), color=col)
        c.label(f(2.5, rel(dt, 2.5)), name, pos="above", size="footnotesize", color=col, math=True, gap=2.5)
