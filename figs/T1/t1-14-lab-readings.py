"""T1, Chapter 14, fig:stt-lab-readings. The simulated readings of lab:stt-beads and two laws.

The bars count the 240 speeds of beads() of _t1_14b in steps of 4 cm/s. The solid curve is the law of the plane,
eq:stt-lab-plane, with v_p = 11.7 cm/s, the root-mean-square speed of the readings. The dashed curve is the law of a
gas, eq:stt-maxwell-boltzmann, with the same root-mean-square speed. Asserted: the numbers of tbl:stt-lab.
"""

import math

from _t1_14 import bars, faster, mb
from _t1_14b import COUNT, RMS

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

A3 = math.sqrt(1.5) / RMS
PLANE = [240 * (math.exp(-(4 * k / RMS) ** 2) - math.exp(-((4 * k + 4) / RMS) ** 2)) for k in range(9)]
GAS = [240 * (faster(4 * k * A3) - faster((4 * k + 4) * A3)) for k in range(9)]
assert [round(x) for x in PLANE] == [26, 63, 67, 47, 24, 9, 3, 1, 0]
assert [round(x) for x in GAS] == [12, 59, 81, 57, 24, 6, 1, 0, 0]

ALT = ("A bar chart of the number of beads against the speed from 0 to 36 centimetres per second, in steps of 4. The "
       "bars are 21, 71, 63, 45, 30, 6, 3 and 1 high. A solid curve, the law for a plane, follows them with its top "
       "near 8. A dashed curve, the law for a gas, starts lower and has a higher top near 10.")


@figure("t1-14-lab-readings", size=(WIDE, 2.6), alt=ALT)
def readings(c):
    f = ph.Frame(c, (0, 36), (0, 90), box=(0, 0, 3.6, 2.0))
    f.axes("v", "", "cm/s", "", xticks=[4 * k for k in range(10)], yticks=[0, 20, 40, 60, 80], over=0.13)
    c.text(f(0, 90), "beads", pos="above right", gap=5)
    bars(c, f, [4 * k + 2 for k in range(9)], COUNT, 4, k=0.6)
    f.curve(lambda v: 960 * 2 * v / RMS ** 2 * math.exp(-(v / RMS) ** 2), 0, 36, color="ink")
    f.curve(lambda v: 960 * A3 * mb(A3 * v), 0, 36, color="series2", width=style.VECTOR, dash="dashed")
    c.text(f(12.3, 960 * A3 * mb(A3 * 12.3)), "law of a gas", pos="above right", gap=2, color="series2")
    c.path([f(19.3, 960 * 2 * 19.3 / RMS ** 2 * math.exp(-(19.3 / RMS) ** 2)), f(22.5, 42)], color="ink",
           width=style.CTRL)
    c.text(f(22.5, 42), "law of the plane", pos="right", gap=2)
