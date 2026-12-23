"""F4, Chapter 6, fig:pde-wall. The steady temperature in the brick wall of ex:pde-wall.

A wall L = 0.20 m thick with k = 0.72 W/(m K), its inner face (x = 0) at 20 C and its outer face at 5 C: T = 20 - 75 x
in C with x in m, 12.5 C in the middle (dot), and the flux q = k 75 K/m = 54 W/m^2 (asserted) at every depth
(an accent arrow across the wall). The wall is shaded; the inside room is to the left and the outside to the right.
"""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

L, K, TIN, TOUT = 0.20, 0.72, 20.0, 5.0
GRAD = (TIN - TOUT) / L
Q = K * GRAD
assert GRAD == 75.0 and round(Q, 9) == 54.0 and (TIN + TOUT) / 2 == 12.5

ALT = ("A graph of temperature in degrees Celsius against the depth in a wall in centimetres. A grey band from 0 to "
       "20 centimetres is the wall, with the inside to its left and the outside to its right. A coloured straight "
       "line falls across the band from 20 degrees at the inner face to 5 degrees at the outer face, with a dot at "
       "12.5 degrees in the middle. A coloured arrow near the bottom points outwards through the wall, "
       "labelled q equals 54 watts per square metre.")


@figure("f4-06-wall", size=(WIDE, 1.75), alt=ALT)
def wall(c):
    f = ph.Frame(c, (-10, 30), (0, 25), box=(0, 0, 3.4, 1.5))
    c.region([f(0, 0), f(20, 0), f(20, 25), f(0, 25)], color="muted", k=0.85)
    f.axes("x", "T", "cm", "°C", xticks=[0, 10, 20], yticks=[0, 5, 10, 15, 20], grid=False, yat=-10)
    for x in (0, 20):
        c.path([f(x, 0), f(x, 25)], color="ink", width=style.AXIS)
    x = np.linspace(0, 20, 201)
    f.curve((x, TIN - GRAD * x / 100), color="accent", width=style.CURVE)
    f.point(10, 12.5, r=1.8)
    c.label(f(10, 12.5), "12.5\\,\\mathrm{°C}", pos="above right", size="small", gap=3)
    c.arrow(f(4, 3.0), f(16, 3.0), color="accent", width=style.VECTOR)
    c.label(f(10, 3.0), "q = 54\\,\\mathrm{W/m^2}", pos="above", size="small", gap=2)
    c.text(f(-5, 22.5), "inside", pos="center", size="small")
    c.text(f(25, 22.5), "outside", pos="center", size="small")
