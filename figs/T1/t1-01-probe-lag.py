"""T1, Chapter 1, fig:tem-probe-lag. The reading of a probe with a time constant of 4 s (ex:tem-probe-lag).

The probe moves from air at 20 °C into stirred water at 80 °C at t = 0, and reads theta = 80 - 60 exp(-t/4) °C
(simulated, eq:tem-lag). The dashed line at t = tau = 4 s marks 63 % of the way, 57.9 °C; the point at t = 26 s is
the reading 79.9 °C, 0.1 K from the water, as in ex:tem-probe-lag (4 ln 600 = 25.6 s). All asserted.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TAU, T0, T1 = 4.0, 20.0, 80.0


def reading(t: float) -> float:
    return T1 - (T1 - T0) * math.exp(-t / TAU)


assert round(reading(TAU), 1) == 57.9 and round(1 - math.exp(-1), 2) == 0.63
assert round(reading(26.0), 1) == 79.9 and round(TAU * math.log(600), 1) == 25.6

ALT = ("Simulated readings. A graph of the reading of a probe in degrees Celsius against the time in seconds, from 0 "
       "to 40. The reading starts at 20 and rises fast, then more slowly, towards a dashed level line at 80, the "
       "temperature of the water. A dashed upright line at 4 seconds, the time constant, meets the curve at 57.9 "
       "degrees. A point at 26 seconds marks 79.9 degrees.")


@figure("t1-01-probe-lag", size=(WIDE, 2.4), alt=ALT)
def probe_lag(c):
    f = ph.Frame(c, (0, 40), (0, 90), box=(0, 0, 3.3, 2.0))
    f.axes("t", r"\theta", "s", r"^\circ C", xticks=[0, 10, 20, 30, 40], yticks=[0, 20, 40, 60, 80], over=0.15)
    c.path([f(0, T1), f(40, T1)], color="muted", width=style.CTRL, dash="dashed")
    c.text(f(40, T1), "water", pos="above left", gap=2, size="footnotesize", color="mutedtext")
    f.curve(reading, 0, 40, color="accent")
    c.path([f(TAU, 0), f(TAU, reading(TAU))], color="muted", width=style.CTRL, dash="dashed")
    c.label(f(TAU, reading(TAU)), r"t = \tau", pos="right", gap=3)
    f.point(26.0, reading(26.0), color="accent", r=2.4)
    c.label(f(26.0, reading(26.0)), r"79.9\,^\circ\mathrm{C}\ \text{at}\ 26\ \mathrm{s}", pos="below right",
            gap=3)
