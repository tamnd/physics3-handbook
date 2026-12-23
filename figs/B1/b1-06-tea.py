"""B1, Chapter 6, fig:cok-tea, Section 4 (a cup of tea). The tea of ex:cok-tea against the time, by Newton's law of
cooling (eq:fod-cooling-solution) in a room at 20 °C. 0.25 kg of tea at 90 °C and 0.025 kg of milk at 5 °C, mixed
with one heat capacity. The tea alone has tau = 25 min, a model value; tau grows with the mass at the same surface, so
the mixture has tau = 27.5 min. Milk first (solid): 82.27 °C at t = 0, 63.29 °C at 10 min. Milk last (dashed):
66.92 °C at 10 min before the milk, 61.29 °C after it."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

TAU, TA, T0, TM, MT, MM = 25.0, 20.0, 90.0, 5.0, 0.25, 0.025
TAUMIX = TAU * (MT + MM) / MT


def mix(t):
    return (MT * t + MM * TM) / (MT + MM)


def cool(t0, t, tau=TAU):
    return TA + (t0 - TA) * math.exp(-t / tau)


FIRST0 = mix(T0)
FIRST10 = cool(FIRST0, 10, TAUMIX)
LAST10 = cool(T0, 10)
LAST = mix(LAST10)
assert (round(FIRST0, 2), round(FIRST10, 2), round(LAST10, 2), round(LAST, 2)) == (82.27, 63.29, 66.92, 61.29)
assert round(TAUMIX, 2) == 27.5 and round(FIRST10 - LAST, 1) == 2.0

ALT = ("A graph of the temperature of the tea in degrees Celsius, from 55 to 95, against the time in minutes, from 0 "
       "to 12. A solid curve, milk first, starts at 82.3 and falls gently to 63.3 at 10 minutes. A dashed curve, "
       "milk last, starts at 90, falls to 66.9 at 10 minutes and then drops straight down to 61.3. The two end "
       "points are marked with dots, 2 degrees apart.")


@figure("b1-06-tea", size=(4.2, 2.5), aspect="auto", alt=ALT)
def tea(c):
    ph.plot_frame(c, 0, 12, 55, 95, x="t", xunit="min", y="T", yunit="°C", xticks=[0, 2, 4, 6, 8, 10, 12],
                  yticks=[55, 65, 75, 85, 95])
    ts = [k / 10 for k in range(101)]
    c.curve([(t, cool(FIRST0, t, TAUMIX)) for t in ts], color="series1")
    c.curve([(0, T0)] + [(t, cool(T0, t)) for t in ts] + [(10, LAST)], color="series2", dash="dashed")
    c.point((10, FIRST10), color="series1", r=1.8)
    c.point((10, LAST), color="series2", r=1.8)
    c.label((10, FIRST10), r"63.3", pos="right", size="footnotesize", color="series1")
    c.label((10, LAST), r"61.3", pos="below right", size="footnotesize", color="series2")
    c.text((3.2, cool(FIRST0, 3.2, TAUMIX)), "milk first", pos="below left", color="series1")
    c.text((3.0, cool(T0, 3.0)), "milk last", pos="above right", color="series2")
