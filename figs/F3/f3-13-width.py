"""F3, Chapter 13, fig:sod-width. The power curve of an oscillator with Q = 10 and its width at half power.

The mean power of eq:sod-power over its peak, with r = omega/omega0: P/P_max = 1/(1 + Q^2 (r - 1/r)^2), for Q = 10
and r from 0.8 to 1.2 (accent). The level 1/2 is dashed (muted); the dots are at r_-+ = (-+1/Q + sqrt(1/Q^2 + 4))/2
= 0.9512 and 1.0512, whose difference is 1/Q = 0.1 (asserted).
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

Q = 10.0


def power(r: float) -> float:
    return 1 / (1 + Q * Q * (r - 1 / r) ** 2)


RM = (-1 / Q + math.sqrt(1 / Q ** 2 + 4)) / 2
RP = (1 / Q + math.sqrt(1 / Q ** 2 + 4)) / 2
assert (round(RM, 4), round(RP, 4)) == (0.9512, 1.0512) and abs(RP - RM - 1 / Q) < 1e-12
assert abs(power(RM) - 0.5) < 1e-12 and abs(power(RP) - 0.5) < 1e-12

ALT = ("A single peaked curve of the power, in units of its peak, against the drive frequency over the natural "
       "frequency from 0.8 to 1.2. It rises from near zero to 1 at exactly 1 and falls again. A dashed horizontal "
       "line at one half meets the curve at two dots, at about 0.95 and 1.05.")


@figure("f3-13-width", size=(WIDE, 1.9), alt=ALT)
def width(c):
    f = ph.Frame(c, (0.8, 1.2), (0, 1.1), box=(0, 0, 3.2, 1.45))
    f.axes("\\omega/\\omega_0", "P/P_\\mathrm{max}", "", "", xticks=[0.8, 0.9, 1.0, 1.1, 1.2],
           yticks=[0, 0.5, 1], grid=False)
    c.segment(f(0.8, 0.5), f(1.2, 0.5), color="muted", width=style.CTRL, dash="dashed")
    f.curve(power, 0.8, 1.2, color="accent", n=600)
    f.point(RM, 0.5, r=2.0)
    f.point(RP, 0.5, r=2.0)
