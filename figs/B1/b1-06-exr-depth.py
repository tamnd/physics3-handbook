"""B1, Chapter 6, fig:cok-exr-depth, Problems (the microwave oven). The power of the waves against the depth in water,
P / P0 = exp(-z / delta), with the power penetration depths of Gezahegn et al. (2021) at 2450 MHz: 19 mm at 23 °C and
118 mm at 120 °C. The shaded strip is the outer 20 mm."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

DEPTH = [(19.0, "series1", r"23\ ^\circ\mathrm{C}"), (118.0, "series2", r"120\ ^\circ\mathrm{C}")]
assert round(1 - math.exp(-20 / 19), 3) == 0.651 and round(1 - math.exp(-20 / 118), 3) == 0.156

ALT = ("A graph of P over P_0, from 0 to 1, against the depth z in millimetres, from 0 to 60. A shaded strip covers "
       "the first 20 millimetres, and a dotted vertical line marks 19 millimetres. Both curves start at 1. The "
       "curve for 23 °C falls fast, to 1 over e at 19 millimetres and near 0.04 at 60. The curve for 120 °C "
       "falls slowly, to about 0.6 at 60 millimetres.")


@figure("b1-06-exr-depth", size=(3.9, 2.3), aspect="auto", alt=ALT)
def exr_depth(c):
    ph.plot_frame(c, 0, 60, 0, 1, x="z", xunit="mm", y=r"P/P_0", xticks=[0, 10, 20, 30, 40, 50, 60],
                  yticks=[0, 0.5, 1])
    c.region([(0, 0), (20, 0), (20, 1), (0, 1)], color="light", k=0.5)
    for d, col, name in DEPTH:
        c.curve([(z / 2, math.exp(-z / 2 / d)) for z in range(121)], color=col)
        c.label((40, math.exp(-40 / d)), name, pos="above right", size="footnotesize", color=col)
    c.segment((19, 0), (19, math.exp(-1)), color="series1", width=0.5, dash="dotted")
