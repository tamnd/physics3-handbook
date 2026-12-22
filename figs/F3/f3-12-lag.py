"""F3, Chapter 12, fig:fod-lag. A thermometer in water that warms at a steady rate lags behind it.

The water starts at 20 C and warms at a = 0.30 C/s (ink). The probe, with the time constant tau = 6.0 s, starts at
20 C too; its reading T_w - a tau (1 - exp(-t/tau)) of eq:fod-ramp-solution (accent) bends away and then runs
parallel to the water, a tau = 1.8 C below it, or tau = 6.0 s behind it (asserted). At 30 s the gap is 1.788 C
(asserted), drawn as the vertical step, with the horizontal step of 6.0 s to the water.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

A, TAUP, TW0 = 0.30, 6.0, 20.0
water = lambda t: TW0 + A * t
probe = lambda t: water(t) - A * TAUP * (1 - math.exp(-t / TAUP))
assert round(A * TAUP, 2) == 1.8 and round(water(30) - probe(30), 3) == 1.788

ALT = ("A graph of temperature against the time from 0 to 40 seconds. A straight line, the water, rises from 20 "
       "degrees at the start to 32 degrees at 40 seconds. A curve, the reading of the probe, starts at the same point,"
       " stays level for a moment and then bends up and runs parallel to the line, a little below it. At 30 seconds a "
       "short vertical step marks the gap of about 1.8 degrees, and a horizontal step marks the delay of 6 seconds.")


@figure("f3-12-lag", size=(WIDE, 2.05), alt=ALT)
def lag(c):
    f = ph.Frame(c, (0, 40), (18, 34), box=(0, 0, 3.0, 1.65))
    f.axes("t", "T", "s", "^\\circ C", xticks=[0, 10, 20, 30, 40], yticks=[18, 22, 26, 30, 34], grid=False)
    f.curve(water, 0, 40, color="ink", width=style.VECTOR)
    f.curve(probe, 0, 40, color="accent")
    t = 30.0
    c.segment(f(t, probe(t)), f(t, water(t)), color="ink", width=style.CTRL)
    c.segment(f(t - TAUP, probe(t)), f(t, probe(t)), color="ink", width=style.CTRL)
    c.label(f(t, (probe(t) + water(t)) / 2), "a\\tau", pos="right", gap=3)
    c.label(f(t - TAUP, probe(t)), "\\tau", pos="below left", gap=2)
    c.text(f(10, water(10) + 0.6), "water", pos="above left")
    c.text(f(34, probe(34) - 0.6), "probe", pos="below right")
