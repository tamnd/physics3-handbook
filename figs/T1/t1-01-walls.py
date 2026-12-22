"""T1, Chapter 1, fig:tem-walls. Two bodies in contact through a diathermal wall and through an adiabatic wall.

Each panel has a sketch of the two bodies A and B with the wall between them and, below it, the readings of a gauge
on each body against the time, in arbitrary units (simulated). (a) Diathermal wall (a thin line): A starts at 80 and
B at 20, and both go to 50 as 50 +- 30 exp(-t/tau) with tau = 2 (equal bodies), and stop together. (b) Adiabatic wall
(a thick grey band): both readings stay at 80 and 20. Asserted: at t = 10 the two readings of (a) differ by less than
0.5.
"""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

TAU = 2.0
assert 2 * 30 * math.exp(-10 / TAU) < 0.5

ALT = ("Simulated readings. Two panels, each with a sketch of two boxes A and B side by side and a graph below. (a) "
       "The boxes share a thin wall. The reading of A starts at 80 and falls, the reading of B starts at 20 and "
       "rises, and both level off together at 50. (b) The boxes are separated by a thick insulating wall. The two "
       "readings stay flat, at 80 and at 20.")


def sketch(c, thick: bool):
    c.polygon([(0.2, 2.0), (1.1, 2.0), (1.1, 2.6), (0.2, 2.6)], fill=tint("series2", 0.8), color="ink",
              width=style.VECTOR)
    c.polygon([(1.2, 2.0), (2.1, 2.0), (2.1, 2.6), (1.2, 2.6)], fill=tint("series1", 0.8), color="ink",
              width=style.VECTOR)
    if thick:
        c.polygon([(1.1, 1.95), (1.2, 1.95), (1.2, 2.65), (1.1, 2.65)], fill=tint("muted", 0.4), color="ink",
                  width=style.CTRL)
    else:
        c.polygon([(1.1, 2.0), (1.2, 2.0), (1.2, 2.6), (1.1, 2.6)], fill="white", color="ink", width=style.CTRL)
    c.label((0.65, 2.3), "A")
    c.label((1.65, 2.3), "B")


def graph(c, flat: bool):
    f = ph.Frame(c, (0, 12), (0, 100), box=(0, 0, 2.3, 1.55))
    f.axes("t", r"\text{reading}", xticks=[], yticks=[0, 20, 50, 80], over=0.15)
    if flat:
        f.curve(lambda t: 80.0, 0, 12, color="series2")
        f.curve(lambda t: 20.0, 0, 12, color="series1")
    else:
        f.curve(lambda t: 50 + 30 * math.exp(-t / TAU), 0, 12, color="series2")
        f.curve(lambda t: 50 - 30 * math.exp(-t / TAU), 0, 12, color="series1")
    c.label(f(12, 80 if flat else 50), "A", pos="above left", color="series2", gap=2)
    c.label(f(12, 20 if flat else 50), "B", pos="below left", color="series1", gap=2)


@figure("t1-01-walls", size=(FULL, 2.9), panels=2, alt=ALT)
def walls(a, b):
    sketch(a, thick=False)
    graph(a, flat=False)
    a.caption = "diathermal wall"
    sketch(b, thick=True)
    graph(b, flat=True)
    b.caption = "adiabatic wall"
