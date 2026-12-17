"""M1, Chapter 4, fig:slope-a-vs-angle. The acceleration of a block released on a slope against the angle of the slope
(the static state of the moving figure slope-a-vs-angle).

Without friction a = g sin theta. With mu_s = 0.50 and mu_k = 0.40 the block stays at rest up to tan theta = mu_s,
26.6 degrees; past that angle it slides with a = g (sin theta - mu_k cos theta), which starts at 0.88 m/s^2. In the
moving figure the reader tilts the slope and sets mu_s and mu_k.
"""

import math

from _m1_04 import FRICTION, G, Frame

from phb.figlib import WIDE, figure, style

MUS, MUK = 0.50, 0.40
THS = math.degrees(math.atan(MUS))
A0 = G * (math.sin(math.radians(THS)) - MUK * math.cos(math.radians(THS)))
assert abs(THS - 26.57) < 0.01 and abs(A0 - 0.877) < 1e-3


def a_free(d):
    return G * math.sin(math.radians(d))


def a_fric(d):
    r = math.radians(d)
    return G * (math.sin(r) - MUK * math.cos(r))


ALT = ("A graph of the acceleration of a block on a slope against the angle of the slope, from 0 to 90 degrees. A "
       "dashed curve, without friction, rises from 0 to 9.81 metres per second squared at 90 degrees. A solid curve, "
       "with friction, stays at 0 up to 26.6 degrees, jumps to about 0.9, and then rises to 9.81 at 90 degrees, below "
       "the dashed curve.")


@figure("m1-04-slope-a-vs-angle", size=(WIDE, 2.4), alt=ALT)
def slope_a(c):
    f = Frame(c, (0, 90), (0, 10), (0, 0, 8.0, 4.2))
    f.axes(xlabel="\\theta\\,(^\\circ)", ylabel="a\\,(\\mathrm{m/s^2})", xticks=[0, 15, 30, 45, 60, 75, 90],
           yticks=[0, 2, 4, 6, 8, 10])
    c.curve(f.fn(a_free, 0, 90), color="series1", width=style.VECTOR, dash="dashed")
    c.curve([f(0, 0), f(THS, 0)], color=FRICTION)
    c.curve(f.fn(a_fric, THS, 90), color=FRICTION)
    c.helper(f(THS, 0), f(THS, A0))
    c.point(f(THS, 0), color=FRICTION, hollow=True, r=2.0)
    c.point(f(THS, A0), color=FRICTION, r=2.0)
    c.text(f(52, 8.6), "no friction", pos="left", size="footnotesize", color="series1")
    c.label(f(60, 4.0), "\\mu_s = 0.50,\\ \\mu_k = 0.40", pos="right", size="footnotesize", color=FRICTION)
    c.label(f(THS - 1, 1.2), "\\theta = \\arctan\\mu_s", pos="left", size="footnotesize", color=FRICTION)
