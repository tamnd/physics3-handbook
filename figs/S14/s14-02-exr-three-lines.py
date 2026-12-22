"""S14, Chapter 2, fig:vel-exr-three-lines. Three straight position-time graphs (exr:vel-read-slope), made up.

A: from 0 m to 20 m in 10 s (2.0 m/s). B: at 30 m the whole time (at rest). C: from 40 m to 10 m in 10 s (-3.0 m/s).
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

LINES = {"A": (0, 20), "B": (30, 30), "C": (40, 10)}

ALT = ("A graph of position x from 0 to 40 metres against time t from 0 to 10 seconds, with a light grid. Line A "
       "rises from 0 m to 20 m. Line B stays at 30 m. Line C falls from 40 m to 10 m.")


@figure("s14-02-exr-three-lines", size=(4.6, 2.4), aspect="auto", alt=ALT)
def three(c):
    f = ph.Frame(c, (0, 10), (0, 45))
    f.axes("t", "x", "s", "m", xticks=range(0, 11, 2), yticks=range(0, 41, 10))
    for (name, (x0, x1)), col in zip(LINES.items(), ("accent", "ink", "accent")):
        c.path([f(0, x0), f(10, x1)], color=col, width=style.CURVE)
        c.label(f(10, x1), rf"\text{{{name}}}", pos="right", gap=3, color=col)
