"""F3, Chapter 12, fig:fod-lid. An open cup and a cup with a lid, in the model of sec:fod-limits.

Both cups start at 80 C in a room at 20 C and lose heat by contact and radiation with the time constant TAU_S = 40 min
of _f3_12. The open cup also loses heat by evaporation, B_EVAP (psat(T) - psat(Ta))/TAU_S, with the vapour pressure of
water from IAPWS (wagner2002), half of its loss at 80 C; the lid stops the evaporation. The curve of the open cup is
computed by cup() of _f3_12 (the classical Runge-Kutta method with a step of 0.01 min). (a) The temperature against the
time from 0 to 60 min: the open cup (accent) reaches 40 C at 28.6 min and the cup with a lid (ink) at 43.9 min
(asserted); the room (muted, dashed). (b) The natural logarithm of the excess over the room as a fraction of its start,
ln((T - 20)/60): a straight line of slope -1/(40 min) for the lid (ink), and a curve that starts twice as steep and
bends toward it for the open cup (accent).
"""

import math

import numpy as np
from _f3_12 import TAU_S, cup

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

OPEN = cup(60.0, 80.0, 20.0, evap=True)
LID = cup(60.0, 80.0, 20.0, evap=False)
T40_OPEN = float(np.interp(40.0, OPEN[::-1], np.arange(61)[::-1]))
assert abs(LID[60] - (20 + 60 * math.exp(-60 / TAU_S))) < 1e-9
assert round(float(OPEN[10]), 2) == 58.82 and round(float(OPEN[60]), 2) == 27.36
assert round(T40_OPEN, 1) == 28.6 and round(TAU_S * math.log(3), 1) == 43.9

ALT = ("(a) A graph of the temperature against the time from 0 to 60 minutes for two cups that start at 80 degrees in a"
       " room at 20 degrees, shown by a dashed level. The open cup falls faster at first, to about 59 degrees at 10 "
       "minutes and 40 degrees near 29 minutes; the cup with a lid falls more slowly and reaches 40 degrees near 44 "
       "minutes. (b) The logarithm of the excess over the room, as a fraction of its start, against the time: for the "
       "lid a straight line that falls to minus 1.5 at 60 minutes; for the open cup a curve that starts twice as steep "
       "and bends toward a slope a little steeper than the line, reaching about minus 2.1 at 60 minutes.")


@figure("f3-12-lid", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def lid(a, b):
    t = np.arange(61)
    f = ph.Frame(a, (0, 60), (0, 90), box=(0, 0, 2.3, 1.7))
    f.axes("t", "T", "min", "^\\circ C", xticks=[0, 20, 40, 60], yticks=[0, 20, 40, 60, 80], grid=False)
    a.segment(f(0, 20), f(60, 20), color="muted", width=style.CTRL, dash="dashed")
    f.curve((t, LID), color="ink", width=style.VECTOR)
    f.curve((t, OPEN), color="accent")
    a.text(f(30, float(LID[30]) + 3), "lid", pos="above right")
    a.text(f(14, float(OPEN[14]) - 4), "open", pos="below left")
    a.text(f(52, 18), "room", pos="below")
    a.caption = "the temperature"

    g = ph.Frame(b, (0, 60), (-2.5, 0), box=(0, 0, 2.3, 1.7))
    g.axes("t", "\\ln(\\Delta/\\Delta_0)", "min", "", xticks=[0, 20, 40, 60], yticks=[-2, -1, 0],
           grid=False, xat=-2.5)
    g.curve((t, np.log((LID - 20) / 60)), color="ink", width=style.VECTOR)
    g.curve((t, np.log((OPEN - 20) / 60)), color="accent")
    b.text(g(40, -0.85), "lid", pos="above right")
    b.text(g(30, -1.6), "open", pos="below left")
    b.caption = "the log of the excess"
