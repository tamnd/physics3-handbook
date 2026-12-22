"""S14, Chapter 1, fig:msr-dot-plot. A dot plot of 20 simulated hand times of one 100 m run (RUN_TIMES).

The mean is 14.375 s and the range is from 14.27 s to 14.52 s, 0.25 s. The readings are simulated, as the caption
says. The interactive figure msr-spread adds one more simulated time at each click.
"""

from _s14_01 import RUN_TIMES, stack_dots

from phb.figlib import FULL, figure, style

LO, HI, U = 14.25, 14.55, 15.0        # the axis in s, and drawing units for one second
MEAN = sum(RUN_TIMES) / len(RUN_TIMES)
STEP = 0.16

ALT = ("A number line of time from 14.25 to 14.55 seconds. Twenty dots stand above it, one for each time, with two "
       "dots stacked at 14.36. A dashed line marks the mean at about 14.38. A bracket above the dots spans the range "
       "from 14.27 to 14.52.")


def X(t):
    return (t - LO) * U


@figure("s14-01-dot-plot", size=(4.8, 1.6), alt=ALT)
def dots(c):
    c.path([(X(LO) - 0.15, 0), (X(HI) + 0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    for k in range(31):
        t = LO + k * 0.01
        major = k % 5 == 0
        c.tick((X(t), 0), (0, 1), length=4.0 if major else 2.0)
        if major:
            c.label((X(t), 0), f"{t:.2f}", pos="below", size="footnotesize", gap=3, tick=True)
    c.label((X(HI) + 0.3, 0), r"t\;(\mathrm{s})", pos="right", gap=3)
    stack_dots(c, RUN_TIMES, X, 0.0, STEP, r=2.2)
    c.path([(X(MEAN), 0), (X(MEAN), 0.42)], color="accent", width=style.VECTOR, dash="dashed")
    c.text((X(MEAN), 0.38), "mean", pos="right", color="accent")
    lo, hi = min(RUN_TIMES), max(RUN_TIMES)
    c.brace((X(lo), 0.55), (X(hi), 0.55), "", amplitude=4.0)
    c.text((X((lo + hi) / 2), 0.68), "range", pos="above")
