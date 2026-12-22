"""S14, Chapter 4, fig:ffa-exr-balcony (exr:ffa-balcony). The velocity-time graph of a ball thrown straight up at
8.0 m/s from a balcony 10.0 m above the ground, with the axis y up and no air. It lands with
v_y = -sqrt(8^2 + 2 g 10) = -16.13 m/s, after (8 + 16.13)/g = 2.460 s. The top is at 8/g = 0.8155 s.
"""

import math

from _s14_04a import G

from phb.figlib import figure, style
from phb.figlib import physics as ph

V0, H = 8.0, 10.0
VEND = -math.sqrt(V0 ** 2 + 2 * G * H)
TEND = (V0 - VEND) / G
assert (f"{VEND:.2f}", f"{TEND:.3f}") == ("-16.13", "2.460")

ALT = ("A graph of the velocity v_y in metres per second, from -20 to 10, against the time t in seconds, from 0 to "
       "3, with a grid and a dashed line at 0. A straight line falls from 8 at 0 s, crosses 0 a little after 0.8 s, "
       "and ends at about -16 at about 2.5 s, where it stops.")


@figure("s14-04-exr-balcony", size=(4.0, 2.1), aspect="auto", alt=ALT)
def exr_balcony(c):
    f = ph.Frame(c, (0, 3), (-20, 10), box=(0.0, 0.0, 3.0, 1.7))
    f.axes("t", "v_y", "s", "m/s", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3], yticks=[-20, -15, -10, -5, 0, 5, 10])
    c.path([f(0, 0), f(3, 0)], color="ink", width=style.CONSTR, dash="dashed")
    f.curve(lambda t: V0 - G * t, 0, TEND)
    f.point(TEND, VEND, r=2.2)
