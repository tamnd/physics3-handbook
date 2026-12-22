"""S14, Chapter 2, fig:vel-cars-meet. The position-time graphs of the two cars of ex:vel-cars-meet.

Car A: x = 20 t from the town; car B: x = 900 - 25 t (CAR_A, CAR_B, GAP in _s14_02b.py). The lines cross at 20 s and
400 m, where the cars meet; the dashed helpers go from the crossing to the two axes.
"""

from _s14_02b import CAR_A, CAR_B, GAP, MEET_T, MEET_X

from phb.figlib import figure, style
from phb.figlib import physics as ph

T1 = 36.0

ALT = ("A graph of position x from 0 to 1000 metres against time t from 0 to 40 seconds. A straight line A rises "
       "from 0 m at 0 s to 720 m at 36 s. A straight line B falls from 900 m at 0 s to 0 m at 36 s. The lines cross "
       "at a dot at 20 s and 400 m, with dashed lines from the dot down to the time axis and across to the position "
       "axis.")


@figure("s14-02-cars-meet", size=(4.6, 2.4), aspect="auto", alt=ALT)
def meet(c):
    f = ph.Frame(c, (0, 40), (0, 1000))
    f.axes("t", "x", "s", "m", xticks=range(0, 41, 10), yticks=range(0, 1001, 200))
    c.path([f(0, 0), f(T1, CAR_A * T1)], color="accent", width=style.CURVE)
    c.path([f(0, GAP), f(T1, GAP + CAR_B * T1)], color="ink", width=style.CURVE)
    c.label(f(T1, CAR_A * T1), r"\text{A}", pos="right", color="accent", gap=3)
    c.label(f(4, GAP + CAR_B * 4), r"\text{B}", pos="above right", gap=3)
    c.helper(f(MEET_T, 0), f(MEET_T, MEET_X))
    c.helper(f(0, MEET_X), f(MEET_T, MEET_X))
    f.point(MEET_T, MEET_X, r=2.4)
    c.text(f(MEET_T, MEET_X), "they meet", pos="right", gap=6)
