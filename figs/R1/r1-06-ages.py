"""R1, Chapter 6, fig:twn-ages and eq:twn-trip. The ages that the twins gain on a trip to a star 4 light years away and
back, against the speed beta of the trip.

The time at home is 2D/(beta c) and the time of the traveller 2D sqrt(1 - beta^2)/(beta c), with D = 4 light years,
drawn from beta = 0.4 (20 and 18.3 years) to 0.999. The dashed line at 8 years is the time of a ray of light there and
back. Dots mark the trips of the text: 13.33 and 10.67 years at 0.6c, 10 and 6 at 0.8c, 8.89 and 3.87 at 0.9c, 8.08
and 1.14 at 0.99c.
"""

import math

from _r1_06 import D

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def home(b: float) -> float:
    return 2 * D / b


def away(b: float) -> float:
    return 2 * D / b * math.sqrt(1 - b * b)


DOTS = (0.6, 0.8, 0.9, 0.99)
assert [f"{home(b):.2f}" for b in DOTS] == ["13.33", "10.00", "8.89", "8.08"]
assert [f"{away(b):.2f}" for b in DOTS] == ["10.67", "6.00", "3.87", "1.14"]

ALT = ("A graph of the years that each twin gains, from 0 to 20, against the speed of the trip as a fraction of c, "
       "from 0.4 to 1. The upper curve, at home, falls from 20 years at 0.4 toward a dashed line at 8 years. The "
       "lower curve, the traveller, falls from 18.3 years at 0.4 to zero at 1. Dots on both curves mark the speeds "
       "0.6, 0.8, 0.9 and 0.99: 13.33 and 10.67 years, 10 and 6, 8.89 and 3.87, 8.08 and 1.14.")


@figure("r1-06-ages", size=(WIDE, 2.5), alt=ALT)
def ages(c):
    f = ph.Frame(c, (0.4, 1.0), (0, 20), box=(0, 0, 3.2, 1.9))
    f.axes(r"v/c", "", "", "", xticks=[0.4, 0.6, 0.8, 1.0], yticks=[0, 4, 8, 12, 16, 20])
    c.text(f(0.4, 20) + (-0.1, 0.3), "age gained (years)", pos="right", gap=2)
    c.path([f(0.4, 8.0), f(1.0, 8.0)], color="ink", width=style.CTRL, dash="dashed")
    f.curve(home, 0.4, 0.999, color="ink", n=200)
    f.curve(away, 0.4, 0.999, color="accent", n=200)
    for b in DOTS:
        f.point(b, home(b), color="ink", r=2.0)
        f.point(b, away(b), color="accent", r=2.0)
    c.text(f(0.5, home(0.5)), "at home", pos="above right", gap=3)
    c.text(f(0.58, away(0.58)), "traveller", pos="below left", color="accent", gap=3)
    c.text(f(0.45, 8.0), "light", pos="below", gap=2)
