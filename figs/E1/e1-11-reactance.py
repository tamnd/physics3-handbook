"""E1, Chapter 11, fig:lac-reactance. The reactance X_L = wL of a coil of 10 mH and X_C = 1/(wC) of a capacitor of
1.0 uF against f = w/(2 pi) from 0 to 4 kHz, with R = 10 ohm (dotted). They cross at f0 = 1.59 kHz, where both are
100 ohm. The dashed curve is |Z| = sqrt(R^2 + (X_L - X_C)^2) of the three in series, eq:lac-z-series; it touches R at
f0. The values at 50 Hz in the text, 3.1 ohm and 3.2 kohm, are off the scale to the left."""

import math

from _e1_11_ac import C, F0, L, R

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def xl(f):
    return 2 * math.pi * f * L


def xc(f):
    return 1 / (2 * math.pi * f * C)


def zabs(f):
    return math.hypot(R, xl(f) - xc(f))


assert round(xl(50), 1) == 3.1 and round(xc(50), -2) == 3200 and round(xl(F0)) == 100 and round(xc(F0)) == 100
assert abs(zabs(F0) - R) < 1e-9

ALT = ("A graph of reactance in ohms, from 0 to 400, against frequency in kilohertz, from 0 to 4. The reactance of the "
       "coil is a straight line rising from zero. The reactance of the capacitor falls from the top of the graph like "
       "one over the frequency. The two cross at 1.59 kilohertz and 100 ohms. A dotted horizontal line at 10 ohms is "
       "the resistance. A dashed curve, the size of the impedance of the three in series, dips down to touch the "
       "resistance line at 1.59 kilohertz and follows the larger of the two reactances elsewhere.")


@figure("e1-11-reactance", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def reactance(c):
    f = ph.Frame(c, (0, 4), (0, 400), box=(0, 0, 3.5, 2.1))
    f.axes("f", r"X\;(\Omega)", xunit="kHz", xticks=[0, 1, 2, 3, 4], yticks=[0, 100, 200, 300, 400])
    f.curve(lambda k: xl(k * 1e3), 0, 4, color="accent")
    k0 = 1 / (2 * math.pi * 400 * C) / 1e3
    f.curve(lambda k: xc(k * 1e3), k0, 4, color="ink", width=style.VECTOR)
    f.curve(lambda k: zabs(k * 1e3), 0.42, 4, color="muted", width=style.VECTOR, dash="dashed")
    f.curve(lambda k: R, 0, 4, color="ink", width=style.CTRL, dash="dotted")
    f.point(F0 / 1e3, 100, r"f_0", pos="below right", r=2.2)
    c.label(f(3.1, xl(3.1e3)), r"X_L = \omega L", pos="above left", color="accent")
    c.label(f(0.5, xc(0.5e3)), r"X_C = 1/(\omega C)", pos="right")
    c.label(f(3.0, zabs(3.0e3)), r"|Z|", pos="below right", color="muted")
    c.label(f(2.5, R), r"R", pos="above")
