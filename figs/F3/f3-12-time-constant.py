"""F3, Chapter 12, fig:fod-time-constant. What the time constant of the cooling law means on its curve.

The coffee of ex:fod-coffee, T = 20 + 60 exp(-t/TAU) C with TAU = 24.663 min (_f3_12), from 0 to 100 min (accent),
and the room at 20 C (muted, dashed). The tangent at t = 0 (ink, dashed) has the slope -60/TAU and meets the room
level at t = TAU. Dots on the curve at TAU, 2 TAU and 3 TAU, where the excess over the room is 36.8, 13.5 and 5.0
percent of the 60 C at the start: T = 42.07, 28.12 and 22.99 C (asserted).
"""

import math

from _f3_12 import TA, TAU, cooling

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

PTS = [float(cooling(k * TAU)) for k in (1, 2, 3)]
assert [round(x, 2) for x in PTS] == [42.07, 28.12, 22.99]
assert [round(100 * math.exp(-k), 1) for k in (1, 2, 3)] == [36.8, 13.5, 5.0]

ALT = ("A graph of the temperature of the coffee against the time from 0 to 100 minutes. The curve starts at 80 "
       "degrees and falls toward a dashed level at 20 degrees. A dashed straight line, the tangent at the start, "
       "reaches the level of the room at the time marked tau, about 25 minutes. Dots on the curve at tau, 2 tau and "
       "3 tau sit at about 42, 28 and 23 degrees: each step of tau leaves 0.37 of the excess over the room.")


@figure("f3-12-time-constant", size=(WIDE, 2.1), alt=ALT)
def time_constant(c):
    f = ph.Frame(c, (0, 100), (0, 90), box=(0, 0, 3.0, 1.7))
    f.axes("t", "T", "min", "^\\circ C", xticks=[0, TAU, 2 * TAU, 3 * TAU, 4 * TAU],
           xticklabels=["0", "\\tau", "2\\tau", "3\\tau", "4\\tau"], yticks=[0, 20, 40, 60, 80], grid=False)
    c.segment(f(0, TA), f(100, TA), color="muted", width=style.CTRL, dash="dashed")
    c.segment(f(0, 80), f(TAU, TA), color="ink", width=style.VECTOR, dash="dashed")
    for k, T in zip((1, 2, 3), PTS):
        c.segment(f(k * TAU, 0), f(k * TAU, T), color="muted", width=style.CONSTR, dash="dotted")
    f.curve(lambda t: float(cooling(t)), 0, 100, color="accent")
    for k, T in zip((1, 2, 3), PTS):
        f.point(k * TAU, T, r=1.9, color="accent")
    c.label(f(TAU, PTS[0]), "T_\\mathrm{a} + 0.368\\,\\Delta T", pos="above right", gap=3)
    c.text(f(90, TA - 2), "room", pos="below")
