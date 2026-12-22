"""F2, Chapter 5, fig:bdg-one-at-a-time. One input at a time, for the simulated pendulum (the budget before the
pencil, CH_B of _f2_05; the periods are simulated with seed 20261301 there).

Each row is the signed change of g when one input is raised by its standard uncertainty and the others stay at
their estimates. The asserts check the numbers that the caption prints: +0.070 for d, -0.0013 for T, and the rest
below 0.008 in size.
"""

from _f2_05 import CH_B, LABELS, NAMES

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

assert f"{CH_B['d']:+.3f}" == "+0.070" and f"{CH_B['T']:+.4f}" == "-0.0013"
assert all(abs(CH_B[k]) < 0.008 for k in NAMES if k != "d") and CH_B["T"] < 0 < min(CH_B[k] for k in NAMES if k != "T")

ALT = ("Six horizontal bars from a vertical line at zero, one row for each input: the length of the thread, the "
       "distance d, the period T, the amplitude, the radius of gyration squared and the factor for the air. The "
       "change of g is on the horizontal axis in m/s^2 from -0.01 to 0.08. The bar of d is drawn in the accent "
       "colour and reaches +0.070. The bar of T points left, to -0.0013. The other bars point right and stay below "
       "0.008: 0.0061, 0.0017, 0.0079 and 0.0030.")

H = 0.32


def fmt(k):
    return f"{CH_B[k]:+.3f}" if k == "d" else f"{CH_B[k]:+.4f}"


@figure("f2-05-one-at-a-time", size=(FULL, 2.2), alt=ALT)
def oat(c):
    n = len(NAMES)
    f = ph.Frame(c, (-0.01, 0.08), (-0.6, n - 0.4), box=(0, 0, 4.2, 1.75))
    f.axes(r"\Delta g", "", "m/s^2", "", xticks=[-0.01, 0, 0.02, 0.04, 0.06, 0.08], yticks=[], grid=False,
           over=0.08)
    c.segment(f(0, -0.6), f(0, n - 0.4), color="ink", width=style.AXIS)
    for j, k in enumerate(NAMES):
        y = n - 1 - j
        v = CH_B[k]
        col = "accent" if k == "d" else "muted"
        c.polygon([f(0, y - H), f(v, y - H), f(v, y + H), f(0, y + H)], color=col, width=style.CTRL,
                  fill=tint(col, 0.5))
        c.label(f(-0.01, y), LABELS[k], pos="left", gap=4)
        c.label(f(max(v, 0), y), fmt(k), pos="right", gap=3, color="accent" if k == "d" else "ink")
