"""F1, Chapter 11, fig:phe-sun. The life of the Sun at its present power for three fuels (_f1_11.T_CHEM, T_GRAV,
T_NUC), as bars on a log axis of time in years. The dashed line is the age of the Earth, 4.5 billion years.
"""

import math

from phb.figlib import WIDE, figure, style, tint

from _f1_01 import pow10
from _f1_11 import T_CHEM, T_GRAV, T_NUC

X0, X1, LO, HI = 0.3, 3.95, 0, 11                  # the axis in inches and in powers of ten of years
Y_AXIS, Y0, DY, H = 0.3, 0.62, 0.52, 0.2           # the axis, the rows and the height of a bar
AGE = 4.5e9                                        # years, the age of the Earth

ALT = ("Three bars on a log axis of time in years, from 1 to 10 to the 11, each from the left edge. The lowest, "
       "chemical fuel, ends near 5000 years. The middle one, gravity as Kelvin took it, ends near 31 million years. "
       "The top bar, in the accent, hydrogen to helium, ends near 10 billion years. A dashed upright line at 4.5 "
       "billion years is marked age of the Earth; only the top bar passes it.")


def x_of(t: float) -> float:
    return X0 + (math.log10(t) - LO) * (X1 - X0) / (HI - LO)


@figure("f1-11-sun", size=(WIDE, 2.25), alt=ALT)
def sun(c):
    top = Y0 + 2 * DY + H / 2 + 0.12
    c.path([(X0, Y_AXIS), (X1 + 0.15, Y_AXIS)], color="ink", width=style.AXIS, arrow="->", layer=0)
    for k in range(LO, HI + 1):
        c.tick((x_of(10.0**k), Y_AXIS), (0, 1))
        if k % 2 == 0 or k == HI:
            c.label((x_of(10.0**k), Y_AXIS), pow10(k), pos="below", gap=2.6)
    c.text((X1 + 0.15, Y_AXIS - 0.25), "years", pos="left")
    rows = (("chemical fuel", T_CHEM, "ink"), ("gravity, as Kelvin took it", T_GRAV, "ink"),
            ("hydrogen to helium", T_NUC, "accent"))
    for i, (words, t, col) in enumerate(rows):
        y = Y0 + DY * i
        c.polygon([(X0, y - H / 2), (x_of(t), y - H / 2), (x_of(t), y + H / 2), (X0, y + H / 2)],
                  fill=tint(col, 0.75), color=col, width=0.6)
        c.text((X0 + 0.05, y + H / 2), words, pos="above right", gap=2)
    c.path([(x_of(AGE), Y_AXIS), (x_of(AGE), top)], color="muted", width=0.8, dash="dashed", layer=0)
    c.text((x_of(AGE), top), "age of the Earth", pos="above left", gap=3)
