"""B1, Chapter 6, fig:cok-tea, Section 4 (a cup of tea). The tea of ex:cok-tea against the time, by Newton's law of
cooling (eq:fod-cooling-solution) with tau = 25 min, a model value, in a room at 20 °C. 0.25 kg of tea at 90 °C and
0.025 kg of milk at 5 °C, mixed with one heat capacity. Milk first (solid): 82.27 °C at t = 0, 61.74 °C at 10 min.
Milk last (dashed): 66.92 °C at 10 min before the milk, 61.29 °C after it."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

TAU, TA, T0, TM, MT, MM = 25.0, 20.0, 90.0, 5.0, 0.25, 0.025


def mix(t):
    return (MT * t + MM * TM) / (MT + MM)


def cool(t0, t):
    return TA + (t0 - TA) * math.exp(-t / TAU)


FIRST0 = mix(T0)
FIRST10 = cool(FIRST0, 10)
LAST10 = cool(T0, 10)
LAST = mix(LAST10)
assert (round(FIRST0, 2), round(FIRST10, 2), round(LAST10, 2), round(LAST, 2)) == (82.27, 61.74, 66.92, 61.29)
assert round(FIRST10 - LAST, 2) == 0.45

ALT = ("A graph of the temperature of the tea in degrees Celsius, from 55 to 95, against the time in minutes, from 0 "
       "to 12. A solid curve, milk first, starts at 82.3 and falls gently to 61.7 at 10 minutes. A dashed curve, "
       "milk last, starts at 90, falls to 66.9 at 10 minutes and then drops straight down to 61.3. The two end "
       "points are marked with dots and are close together.")


@figure("b1-06-tea", size=(4.2, 2.5), aspect="auto", alt=ALT)
def tea(c):
    ph.plot_frame(c, 0, 12, 55, 95, x="t", xunit="min", y="T", yunit="°C", xticks=[0, 2, 4, 6, 8, 10, 12],
                  yticks=[55, 65, 75, 85, 95])
    ts = [k / 10 for k in range(101)]
    c.curve([(t, cool(FIRST0, t)) for t in ts], color="series1")
    c.curve([(0, T0)] + [(t, cool(T0, t)) for t in ts] + [(10, LAST)], color="series2", dash="dashed")
    c.point((10, FIRST10), color="series1", r=1.8)
    c.point((10, LAST), color="series2", r=1.8)
    c.label((10, FIRST10), r"61.7", pos="right", size="footnotesize", color="series1")
    c.label((10, LAST), r"61.3", pos="below right", size="footnotesize", color="series2")
    c.text((3.2, cool(FIRST0, 3.2)), "milk first", pos="below left", color="series1")
    c.text((3.0, cool(T0, 3.0)), "milk last", pos="above right", color="series2")
