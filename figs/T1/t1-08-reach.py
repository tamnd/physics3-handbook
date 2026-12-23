"""T1, Chapter 8, fig:ent-reach. The states that 0.10 mol of air can reach from A when no heat goes through the walls.

A is 300 K in 2.5 L. The adiabat is T = 300 (2.5/V)^0.4. On its upper side the entropy is larger than at A. The three
states of ex:ent-reach: (a) 250 K in 5.0 L, +0.197 J/K; (b) 220 K in 5.0 L, -0.068 J/K; (c) 290 K in 2.5 L, -0.070 J/K.
Asserted: these numbers, and the adiabat at 5.0 L, 227.4 K.
"""

import math

from _t1_08 import CV, GAMMA, N, PALE, R, TA, VA

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def adiabat(v):
    return TA * (VA / v) ** (GAMMA - 1)


def gain(t, v):
    return CV * math.log(t / TA) + N * R * math.log(v / VA)


assert [round(gain(t, v), 3) for t, v in ((250, 5.0), (220, 5.0), (290, 2.5))] == [0.197, -0.068, -0.070]
assert round(adiabat(5.0), 1) == 227.4

ALT = ("A graph of the temperature, from 150 to 450 kelvins, against the volume, from 1 to 6 litres. The adiabat falls "
       "through the point A at 2.5 litres and 300 kelvins, from 433 kelvins at 1 litre to 211 at 6 litres. The region "
       "above it is shaded and marked: can be reached. The region below is marked: closed. Three open circles are "
       "the states a at 5 litres and 250 kelvins, inside the shaded region, b at 5 litres and 220 kelvins, just "
       "below the curve, and c at 2.5 litres and 290 kelvins, just under A.")


@figure("t1-08-reach", size=(WIDE, 2.9), alt=ALT)
def reach(c):
    f = ph.Frame(c, (1, 6), (150, 450), box=(0, 0, 3.3, 2.3))
    vs = [1 + 5 * i / 60 for i in range(61)]
    c.polygon([f(v, adiabat(v)) for v in vs] + [f(6, 450), f(1, 450)], fill=PALE, color=None)
    f.axes("V", "T", "L", "K", xticks=[1, 2, 3, 4, 5, 6], yticks=[150, 200, 250, 300, 350, 400, 450], grid=False, over=0.12)
    f.curve(adiabat, 1, 6, color="accent", width=style.CURVE)
    f.point(VA, TA, r=2.0, color="ink")
    c.label(f(VA, TA), "A", pos="above right")
    for v, t, k, pos in ((5.0, 250, "a", "above"), (5.0, 220, "b", "below"), (2.5, 290, "c", "below left")):
        c.circle(f(v, t), 0.032, color="ink", width=style.VECTOR, fill="white")
        c.text(f(v, t), k, pos=pos, gap=4)
    c.text(f(4.1, 370), "can be reached", pos="center")
    c.text(f(2.35, 200), "closed", pos="center")
