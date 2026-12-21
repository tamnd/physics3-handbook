"""F3, Chapter 7, fig:lsi-umbrella. Rain through a tilted umbrella, in the frame of a walker.

Rain of 10 mm per hour falls at u = 6.0 m/s, so the air holds c = 10 mm/h / u = 4.63e-7 m^3 of water per m^3. You walk
at v = 2.0 m/s; in your frame the rain moves at (-v, -u), at 18.4 degrees from the vertical (asserted). (a) The
umbrella, a disc of radius 0.50 m (A = 0.785 m^2), tilted forward by alpha, with its normal n, and the rain in your
frame. (b) The water that the umbrella catches, c (v sin(alpha) + u cos(alpha)) A, in litres per hour, against alpha:
7.85 L/h held level, a maximum of 8.28 L/h at 18.4 degrees, and 7.40 L/h at 45 degrees (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

RATE, U, V, RAD = 10e-3 / 3600, 6.0, 2.0, 0.50
C = RATE / U
AREA = math.pi * RAD**2
ALPHA = math.degrees(math.atan(V / U))


def catch(alpha):
    a = math.radians(alpha)
    return C * (V * math.sin(a) + U * math.cos(a)) * AREA * 3.6e6


assert round(C, 9) == 4.63e-7 and round(AREA, 3) == 0.785 and round(ALPHA, 1) == 18.4
assert round(catch(0), 2) == 7.85 and round(catch(ALPHA), 2) == 8.28 and round(catch(45), 2) == 7.40

ALT = ("(a) A stick person walking to the right holds an umbrella, drawn as a short thick line tilted forward, with "
       "its normal arrow pointing up and forward. Thin slanted lines of rain come down from the upper right toward the "
       "lower left, at the angle of the rain as the walker sees it. (b) A graph of the water the umbrella catches, in "
       "litres per hour, against the tilt angle alpha from 0 to 60 degrees. It starts at 7.85, rises to a maximum of "
       "8.28 at 18.4 degrees, and falls to about 6.2 at 60 degrees.")


@figure("f3-07-umbrella", size=(FULL, 2.3), panels=2, ratios=(0.85, 1.15), share=False, alt=ALT)
def umbrella(a, b):
    a.view(-1.3, 1.5, -0.1, 2.75)
    ph.ground(a, -1.2, 1.4, 0.0)
    hand = ph.person(a, (0, 0), h=1.7, arm=35.0)
    t = math.radians(ALPHA)
    n = np.array([math.sin(t), math.cos(t)])
    top = hand + 0.85 * n
    u = np.array([math.cos(t), -math.sin(t)])
    a.path([hand, top], color="ink", width=style.VECTOR)
    a.path([top - RAD * 1.2 * u, top + RAD * 1.2 * u], color="ink", width=2.2)
    a.path([top, top + 0.5 * n], color="accent", width=style.VECTOR, arrow="->")
    a.label(top + 0.5 * n, r"\hat{\mathbf{n}}", pos="right", color="accent", gap=2)
    w = np.array([-V, -U]) / math.hypot(V, U)
    for x0 in np.arange(-0.9, 1.6, 0.32):
        for y0 in (2.7, 1.5):
            p = np.array([x0, y0])
            if y0 < 2 and abs(x0 - 0.3) < 0.75:
                continue
            a.path([p, p + 0.45 * w], color="muted", width=style.CONSTR, arrow="->")
    a.path([(0.1, 0.25), (0.6, 0.25)], color="ink", width=style.VECTOR, arrow="->")
    a.label((0.6, 0.25), r"\mathbf{v}", pos="right", gap=2)
    a.caption = "the rain as you see it"

    f = ph.Frame(b, (0, 60), (6.0, 8.6), box=(0, 0, 2.6, 1.9))
    f.axes(r"\alpha", "", r"{}^\circ", "", xticks=[0, 20, 40, 60], yticks=[6, 7, 8])
    f.curve(catch, 0, 60, color="accent", width=style.CURVE)
    f.point(ALPHA, catch(ALPHA), color="ink")
    b.path([f(ALPHA, 6.0), f(ALPHA, catch(ALPHA))], color="muted", width=style.CONSTR, dash="dashed")
    b.label(f(ALPHA, catch(ALPHA)), r"8.28", pos="above", size="footnotesize")
    b.label(f(2, 8.55), r"\mathrm{L/h}", pos="right", size="footnotesize")
    b.caption = "the water caught"
