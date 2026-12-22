"""F1, Chapter 6, fig:smy-re-ladder. The Reynolds numbers of eight moving bodies on one log axis, from a bacterium
to a container ship, each from a length, a speed and the viscosity per density of its fluid (_f1_06.LADDER). The
shading on the left marks Re < 1, where viscosity wins over inertia.
"""

import math

from phb.figlib import FULL, figure

from _f1_01 import pow10
from _f1_06 import LADDER, RE_LADDER

X0, X1, LO, HI = 0.2, 4.8, -6, 10           # the page x of 10^LO and of 10^HI
Y = 0.75

NAMES = {"bacterium": "bacterium", "fly": "fly", "paper case": "paper case", "ball": "ball",
         "swimmer": "swimmer", "car": "car", "whale": "whale", "ship": "ship"}

ALT = ("A horizontal log axis of the Reynolds number Re from 10 to the minus 6 to 10 to the 10, with a shaded part "
       "on the left up to Re = 1, marked viscosity wins, and the part on the right marked inertia wins. Dots on the "
       "axis, with their names above and below in turn, mark from left to right a bacterium near 10 to the minus 4, "
       "a fly near 10 to the 3, a paper case and a ball between 10 to the 3 and 10 to the 5, a swimmer and a car "
       "near 10 to the 6 and 10 to the 7, a whale near 10 to the 8 and a ship near 10 to the 9.")


def px(re):
    return X0 + (math.log10(re) - LO) / (HI - LO) * (X1 - X0)


@figure("f1-06-re-ladder", size=(FULL, 1.6), alt=ALT)
def re_ladder(c):
    c.region([(px(10.0**LO), Y - 0.08), (px(1), Y - 0.08), (px(1), Y + 0.08), (px(10.0**LO), Y + 0.08)],
             color="accent", k=0.8)
    c.path([(X0, Y), (X1 + 0.15, Y)], color="ink", width=0.8, arrow="->")
    for k in range(LO, HI + 1, 2):
        c.tick((px(10.0**k), Y), (0, 1))
        c.label((px(10.0**k), Y - 0.04), pow10(k), pos="below", gap=2, tick=True)
    c.text((X1 + 0.15, Y), r"$\mathrm{Re}$", pos="right", gap=3)
    c.text((px(1e-3), Y + 0.68), "viscosity wins", pos="center")
    c.text((px(1e5), Y + 0.68), "inertia wins", pos="center")
    for i, (name, *_rest) in enumerate(LADDER):
        x = px(RE_LADDER[name])
        c.point((x, Y), color="ink", r=2.0)
        up = i % 2 == 0
        y1 = Y + (0.36 if up else -0.36)
        c.path([(x, Y + (0.05 if up else -0.05)), (x, y1)], color="muted", width=0.4)
        c.text((x, y1), NAMES[name], pos="above" if up else "below", gap=2)
