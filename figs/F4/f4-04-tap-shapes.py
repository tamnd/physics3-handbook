"""F4, Chapter 4, fig:dlt-tap-shapes. Three models of the force of the tap of ex:dlt-tap.

Each has the impulse J = 0.010 N s within tau = 1.0 ms (the areas asserted by the trapezoid rule): a rectangle of
J/tau = 10 N (ink), half a sine with the peak pi J/(2 tau) = 15.708 N (accent) and a triangle with the peak
2 J/tau = 20 N (ink, dashed), against t from -0.2 ms to 1.2 ms.
"""

import math

import numpy as np
from _f4_04 import halfsine, running

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

J, TAU = 0.010, 1.0e-3
T = np.linspace(-0.2e-3, 1.2e-3, 2801)
RECT = np.where((T > 0) & (T < TAU), J / TAU, 0.0)
HS = halfsine(T, TAU, J)
TRI = np.where((T > 0) & (T < TAU), 2 * J / TAU * (1 - np.abs(2 * T / TAU - 1)), 0.0)
for y in (RECT, HS, TRI):
    assert abs(running(T, y)[-1] - J) < 2e-5
assert round(math.pi * J / (2 * TAU), 3) == 15.708

ALT = ("A graph of force against time from minus 0.2 to 1.2 milliseconds with three shapes that each last 1 "
       "millisecond: a flat rectangle at 10 newtons, a hump of half a sine that peaks near 15.7 newtons, and a dashed "
       "triangle that peaks at 20 newtons in the middle.")


@figure("f4-04-tap-shapes", size=(WIDE, 1.8), alt=ALT)
def tap_shapes(c):
    f = ph.Frame(c, (-0.2, 1.2), (0, 22), box=(0, 0, 3.6, 1.6))
    f.axes("t", "F", "ms", "N", xticks=[0, 0.25, 0.5, 0.75, 1.0], yticks=[0, 5, 10, 15, 20], grid=False)
    f.curve((T * 1e3, RECT), color="ink", width=style.CURVE)
    f.curve((T * 1e3, HS), color="accent", width=style.CURVE)
    f.curve((T * 1e3, TRI), color="ink", width=style.VECTOR, dash="dashed")
