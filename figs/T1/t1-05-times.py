"""T1, Chapter 5, fig:htr-times. The time d^2/D that heat needs to go through a thickness d.

Log-log lines of slope 2 for copper, stainless steel, brick and oak, with D = k/(rho c) from _t1_05. For 10 cm the times
are 86 s, 42 min, 6.2 h and 21 h (asserted).
"""

import math

from _t1_05 import diffusivity

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

T10 = {m: 0.01 / diffusivity(m) for m in ("copper", "steel", "brick", "oak")}
assert round(T10["copper"]) == 86 and round(T10["steel"] / 60) == 42
assert round(T10["brick"] / 3600, 1) == 6.2 and round(T10["oak"] / 3600) == 21
MARKS = [(1.0, "1 second"), (60.0, "1 minute"), (3600.0, "1 hour"), (86400.0, "1 day"), (3.156e7, "1 year")]
ALT = ("A graph of the time against the thickness, both axes logarithmic. The thickness goes from 1 millimetre "
       "to 1 metre and the time from a hundredth of a second to three years. Four parallel straight lines rise "
       "to the right: copper is the lowest, then stainless steel, brick and oak. At 10 centimetres, marked by a "
       "dashed line, they pass one and a half minutes, 42 minutes, 6 hours and 21 hours.")


@figure("t1-05-times", size=(WIDE, 2.9), alt=ALT)
def times(c):
    f = ph.Frame(c, (-3, 0), (-2.2, 8), box=(0, 0, 2.7, 2.3))
    for s, words in MARKS:
        y = math.log10(s)
        c.path([f(-3, y), f(0, y)], color="light", width=style.GRID)
        c.text(f(-3, y), words, pos="left", gap=5, size="footnotesize")
    f.axes("d", "", "", "", xticks=[-3, -2, -1, 0], yticks=[], over=0.15,
           xticklabels=[r"1\ \mathrm{mm}", r"1\ \mathrm{cm}", r"10\ \mathrm{cm}", r"1\ \mathrm{m}"])
    c.path([f(-1, -2.2), f(-1, 8)], color="muted", width=style.CONSTR, dash="dashed")
    for m, name, col, dash, dy in (("copper", "copper", "series2", "solid", 0.0), ("steel", "steel", "series1", "dashed", 0.0),
                                   ("brick", "brick", "ink", "solid", -0.22), ("oak", "oak", "series3", "dotted", 0.22)):
        d = diffusivity(m)

        def lgt(x, d=d):
            return 2 * x - math.log10(d)

        f.curve(lgt, -3, 0, color=col, dash=dash)
        c.point(f(-1, lgt(-1)), color=col, r=1.8)
        c.text(f(0, lgt(0) + dy), name, pos="right", gap=4, color=col, size="small")
