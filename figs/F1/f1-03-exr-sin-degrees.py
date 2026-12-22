"""F1, Chapter 3, fig:dim-exr-sin-degrees. The sine of an angle in degrees from 0 to 60 degrees, and the line through
the origin with the slope pi/180 per degree, the angle in radians, for exr:dim-sin-degrees. A fine grid helps the
reader read the gap at 30 and 60 degrees.
"""

import math

from phb.figlib import WIDE, figure

from _f1_01 import Frame

ALT = ("A graph from 0 to 60 degrees across and from 0 to 1.1 up, with a fine grid. A curve in the accent marked sine "
       "of theta rises from zero and bends down to 0.87 at 60 degrees. A straight dashed line from zero marked theta "
       "in radians lies on the curve near zero and rises above it, to 1.05 at 60 degrees.")


@figure("f1-03-exr-sin-degrees", size=(WIDE, 2.6), alt=ALT)
def exr_sin_degrees(c):
    f = Frame(c, (0, 62), (0, 1.12), (0, 0, 3.3, 2.1))
    for x in range(0, 61, 5):
        f.vline(x, color="light", width=0.25)
    for k in range(0, 23):
        f.hline(k * 0.05, color="light", width=0.25)
    f.axes(xlabel=r"$\theta$ (°)", ylabel="value", xticks=[0, 10, 20, 30, 40, 50, 60],
           yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], nd=1)
    xs = [i * 0.5 for i in range(0, 121)]
    c.curve(f.pts(xs, [math.sin(math.radians(x)) for x in xs]), width=1.0)
    c.path([f(0, 0), f(60, math.radians(60))], color="ink", width=0.7, dash="dashed")
    c.label(f(52, math.sin(math.radians(52))), r"\sin\theta", pos="below right", gap=4, color="accent")
    c.label(f(45, math.radians(45)), r"\theta\ \text{in radians}", pos="above left", gap=4)
