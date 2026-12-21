"""F3, Chapter 2, fig:ser-lift-pressure. The pressure that a phone reads in a lift (ex:ser-lift-pressure).

The lift starts 3 s after the reading begins. It speeds up at 1.5 m/s^2 for 2 s, rises at v = 3.0 m/s for 28 s and
slows down for 2 s: 90 m in 32 s (asserted). The pressure starts at 1013.0 hPa and falls by rho g z with rho = 1.20
kg/m^3 and g = 9.80665 m/s^2: 1059 Pa in all, to 1002.4 hPa, and at -rho g v = -35.3 Pa/s on the straight part
(asserted, with the slope of the computed curve at mid-ride). The rounded ends are marked with grey circles.
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

RHO, G, V, D, TA = 1.20, 9.80665, 3.0, 90.0, 2.0
P0 = 1013.0                                 # hPa
START = 3.0
A = V / TA
TC = (D - V * TA) / V                       # the time at steady speed
TOTAL = 2 * TA + TC
assert TOTAL == 32.0


def z(t: float) -> float:
    """The height of the lift above its start, t seconds after the reading begins."""
    s = t - START
    if s <= 0:
        return 0.0
    if s <= TA:
        return A * s ** 2 / 2
    if s <= TA + TC:
        return A * TA ** 2 / 2 + V * (s - TA)
    if s <= TOTAL:
        r = TOTAL - s
        return D - A * r ** 2 / 2
    return D


def p(t: float) -> float:
    """The pressure in hPa."""
    return P0 - RHO * G * z(t) / 100


END = START + TOTAL
assert abs(z(END) - D) < 1e-12 and round(RHO * G * D) == 1059 and round(p(END), 1) == 1002.4
MID = START + TOTAL / 2
SLOPE = 100 * (p(MID + 0.5) - p(MID - 0.5))  # Pa/s
assert round(SLOPE, 1) == -35.3 and round(-RHO * G * V, 1) == -35.3

ALT = ("A graph of the pressure p in hectopascals against the time t in seconds, from 0 to 38 seconds. The pressure "
       "is flat at 1013.0 for the first 3 seconds, then falls in a straight line with the slope minus 35.3 pascals "
       "per second, and is flat again at 1002.4 after 35 seconds. Grey circles mark the two short rounded bends "
       "where the lift speeds up and slows down.")


@figure("f3-02-lift-pressure", size=(4.4, 2.8), alt=ALT)
def lift(c):
    f = ph.Frame(c, (0, 38), (1000, 1015), box=(0, 0, 7.6, 5.0))
    f.axes("t", "p", "s", "hPa", xticks=[0, 10, 20, 30], yticks=[1002.4, 1005, 1010, P0],
           yticklabels=["1002.4", "1005", "1010", "1013.0"])
    ts = np.linspace(0, 38, 761)
    f.curve((ts, [p(t) for t in ts]), color="ink")
    s0, s1 = START + TA, START + TA + TC
    f.curve((np.linspace(s0, s1, 50), [p(t) for t in np.linspace(s0, s1, 50)]), color="accent")
    for t, words, pos in ((START + TA / 2, "speeds up", "above"), (END - TA / 2, "slows down", "below")):
        c.circle(f(t, p(t)), 0.32, color="muted", width=style.CTRL)
        c.text(f(t, p(t)), words, pos=pos, gap=11, size="footnotesize", color="mutedtext")
    c.label(f(MID, p(MID)), f"{SLOPE:.1f}\\ \\mathrm{{Pa/s}}", pos="above right", color="accent", gap=4)
