"""T1, Chapter 5, fig:htr-h. The usual ranges of the heat transfer coefficient, on a logarithmic axis.

From Table 1.1 of Bergman and co-authors (2011), in W/(m^2 K): natural convection in gases 2 to 25 and in liquids 50 to
1000, forced convection in gases 25 to 250 and in liquids 100 to 20000, boiling and condensing 2500 to 100000.
"""

import math

from _t1_05 import rect

from phb.figlib import WIDE, figure, style, tint

ROWS = [("gas, natural", 2, 25, "series1"), ("gas, forced", 25, 250, "series2"),
        ("liquid, natural", 50, 1000, "series1"), ("liquid, forced", 100, 20000, "series2"),
        ("boiling, condensing", 2500, 100000, "series3")]
SX, DY = 0.52, 0.27
TOP = DY * (len(ROWS) + 0.3)
ALT = ("A chart of five bars on a logarithmic scale from 1 to 100000 watts per square metre and kelvin. Natural "
       "convection in a gas runs from 2 to 25, forced convection in a gas from 25 to 250, natural convection in a "
       "liquid from 50 to 1000, forced convection in a liquid from 100 to 20000, and boiling and condensing from 2500 "
       "to 100000.")


@figure("t1-05-h", size=(WIDE, 2.1), alt=ALT)
def h_ranges(c):
    for d in range(6):
        c.path([(SX * d, 0), (SX * d, TOP)], color="light", width=style.GRID)
        c.tick((SX * d, 0), (0, 1))
        c.label((SX * d, 0), f"10^{{{d}}}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.path([(0, 0), (SX * 5 + 0.15, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, 0), (0, TOP)], color="ink", width=style.AXIS)
    c.label((SX * 2.5, -0.22), r"h\ (\mathrm{W}/(\mathrm{m}^2\,\mathrm{K}))", pos="below", gap=3)
    for i, (name, lo, hi, col) in enumerate(reversed(ROWS)):
        y = DY * (i + 0.65)
        rect(c, SX * math.log10(lo), y - 0.07, SX * math.log10(hi), y + 0.07, fill=tint(col, 0.5), color=col,
             width=style.VECTOR)
        c.text((0, y), name, pos="left", gap=4, size="small")
