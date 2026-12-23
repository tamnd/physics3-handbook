"""T1, Chapter 8, fig:ent-exr-otto. An Otto cycle on the T-S diagram, inside the Carnot rectangle of its extreme temperatures.

0.040 mol of air, gamma = 1.40, compression ratio 8, 300 K before the squeeze and 1800 K after the burning. T_2 =
689.2 K and T_4 = 783.5 K. The width is C_V ln(1800/689.2) = 0.798 J/K, with C_V = 0.8314 J/K. At a fixed volume
T = T_start exp(S/C_V). The dashed rectangle is the Carnot cycle between 1800 K and 300 K. Asserted: these numbers
and the efficiency 0.565.
"""

import math

from _t1_08 import GAMMA, PALE, R

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

CV = 2.5 * 0.040 * R
T1, T3 = 300.0, 1800.0
T2, T4 = T1 * 8 ** (GAMMA - 1), T3 / 8 ** (GAMMA - 1)
DS = CV * math.log(T3 / T2)
assert round(T2, 1) == 689.2 and round(T4, 1) == 783.5 and round(DS, 3) == 0.798
assert math.isclose(DS, CV * math.log(T4 / T1)) and round(1 - (T4 - T1) / (T3 - T2), 3) == 0.565

ALT = ("A diagram of the temperature, from 0 to 2000 kelvins, against the entropy, from 0 to 1 joule per kelvin. The "
       "Otto cycle runs from 1 at 300 kelvins straight up to 2 at 689 kelvins, along a rising curve to 3 at 1800 "
       "kelvins and 0.798 joules per kelvin, straight down to 4 at 784 kelvins, and back along a lower curve to 1. A "
       "dashed rectangle of the same width runs from 300 to 1800 kelvins. The cycle leaves its upper left and its "
       "lower right corner empty.")


@figure("t1-08-exr-otto", size=(WIDE, 2.6), alt=ALT)
def exr_otto(c):
    f = ph.Frame(c, (0, 1), (0, 2000), box=(0, 0, 2.7, 2.1))
    up = [(DS * i / 80, T2 * math.exp(DS * i / 80 / CV)) for i in range(81)]
    down = [(DS * i / 80, T1 * math.exp(DS * i / 80 / CV)) for i in range(80, -1, -1)]
    c.polygon([f(*p) for p in up + down], fill=PALE, color=None)
    f.axes("S", "T", "J/K", "K", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1], yticks=[0, 500, 1000, 1500, 2000], grid=False,
           over=0.12)
    c.path([f(0, T1), f(DS, T1), f(DS, T3), f(0, T3)], color="muted", width=style.CTRL, dash="dashed", closed=True)
    c.path([f(*p) for p in up + down], color="accent", width=style.CURVE, closed=True)
    for s, t, k, pos in ((0, T1, "1", "below right"), (0, T2, "2", "above right"), (DS, T3, "3", "right"),
                         (DS, T4, "4", "right")):
        f.point(s, t, r=1.9, color="ink")
        c.label(f(s, t), k, pos=pos)
