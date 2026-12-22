"""F3, Chapter 13, fig:sod-envelope. The record of the car of ex:sod-car and its envelope.

The height x of the body above rest, in mm, against t from 0 to 2.4 s, for gamma = ln(40/6.0)/0.84 s = 2.25848 1/s
and omega_d = 2 pi/0.84 s: x = -X0 exp(-gamma t)(cos(omega_d t) + (gamma/omega_d) sin(omega_d t)), the body pushed
down to -X0 and let go at rest, with X0 = 40 mm exp(gamma pi/omega_d) = 103.3 mm so that the first peak, at
t1 = pi/omega_d = 0.42 s, is 40 mm high (accent). The peaks at t1 and t1 + 0.84 s are dots, at 40.0 and 6.0 mm
(asserted), and the envelopes +-(40 mm) exp(-gamma (t - t1)) are dashed (muted).
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TD = 0.84
G = math.log(40 / 6.0) / TD
WD = 2 * math.pi / TD
T1 = math.pi / WD
X0 = 40 * math.exp(G * T1)


def height(t: float) -> float:
    return -X0 * math.exp(-G * t) * (math.cos(WD * t) + G / WD * math.sin(WD * t))


assert round(G, 5) == 2.25848 and round(X0, 1) == 103.3 and round(T1, 2) == 0.42
assert round(height(T1), 1) == 40.0 and round(height(T1 + TD), 1) == 6.0

ALT = ("A graph of the height of a car body in millimetres against the time from 0 to 2.4 seconds. It starts at "
       "about minus 103 at rest, rises through zero to a first peak of 40 at 0.42 seconds, dips to about minus 15, "
       "and rises to a second peak of 6 at 1.26 seconds, then settles near zero. Two dots mark the two peaks. Two "
       "dashed curves, mirror images, fall from about plus and minus 103 toward zero and touch the swing at its "
       "peaks and troughs.")


@figure("f3-13-envelope", size=(WIDE, 2.1), alt=ALT)
def envelope(c):
    f = ph.Frame(c, (0, 2.4), (-110, 110), box=(0, 0, 3.0, 1.65))
    f.axes("t", "x", "s", "mm", xticks=[0, 0.42, 0.84, 1.26, 1.68, 2.1],
           xticklabels=["0", "0.42", "", "1.26", "", "2.10"], yticks=[-100, -50, 0, 50, 100], grid=False)
    c.segment(f(0, 0), f(2.4, 0), color="muted", width=style.CONSTR)
    for sgn in (1, -1):
        f.curve(lambda t, s=sgn: s * 40 * math.exp(-G * (t - T1)), 0, 2.4, color="muted", dash="dashed",
                width=style.CTRL)
    f.curve(height, 0, 2.4, color="accent", n=500)
    f.point(T1, height(T1), r=2.0)
    f.point(T1 + TD, height(T1 + TD), r=2.0)
