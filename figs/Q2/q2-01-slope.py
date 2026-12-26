"""Q2, Chapter 1, fig:wfn-slope. A neutron packet with the width 0.2 um up and down, let go at rest: its centre -g
t^2/2 and the band of one standard deviation, hbar t/(2 m s) to both sides, with the places of a stone. Asserted: 49
mm and 16 mm at 0.1 s.
"""

import math
import sys

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, "figs/Q2")
from _q2_01b import HB, MN  # noqa: E402

ALT = ("A graph of the height in millimetres against the time from 0 to 0.1 seconds. A curve starts level at 0 "
       "and bends down to minus 49. A shaded band around it starts with no width and grows to 16 millimetres on "
       "each side. Six dots, the places of a stone, lie on the curve.")
G, S0 = 9.81, 0.2e-6


def y(t):
    return -G * t * t / 2 * 1e3


def width(t):
    return S0 * math.sqrt(1 + (HB * t / (2 * MN * S0 * S0)) ** 2) * 1e3


assert (f"{y(0.1):.0f}", f"{width(0.1):.0f}") == ("-49", "16")


@figure("q2-01-slope", size=(WIDE, 2.7), alt=ALT)
def slope(c):
    g = ph.Frame(c, (0, 0.105), (-70, 10), box=(0, 0, 8.6, 3.9))
    ts = [k / 1000 for k in range(101)]
    c.region([g(t, y(t) + width(t)) for t in ts] + [g(t, y(t) - width(t)) for t in reversed(ts)],
             color="accent", k=0.75)
    g.axes("t", "x", "s", "mm", xticks=[0, 0.02, 0.04, 0.06, 0.08, 0.1], yticks=[-60, -40, -20, 0], over=(0.05, 0.08))
    g.curve(y, 0, 0.1, n=101, color="accent", width=style.VECTOR)
    for k in range(6):
        c.point(g(k * 0.02, y(k * 0.02)), r=2.6, color="ink")
    c.label(g(0.1, y(0.1)), r"\langle x \rangle", pos="right", color="accent", gap=4)
