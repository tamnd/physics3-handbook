"""F4, Chapter 3, fig:ftr-shift. A delay turns the phase and leaves the size.

(a) The Gaussian pulse e^(-t^2/2 sigma^2) (dashed) and the same pulse delayed by t_0 = 3 sigma (ink), against
t/sigma from -3 to 7. (b) The transform of the delayed pulse divided by sigma sqrt(2 pi), e^(-x^2/2) e^(-3ix) with
x = sigma omega: its real part e^(-x^2/2) cos 3x (accent) inside the size +-e^(-x^2/2) (dashed), against x from -3
to 3. A trapezoid sum of the transform of the delayed pulse matches e^(-x^2/2) e^(-3ix) to 1e-9 at x = 0.4, and the
real part is zero at x = pi/6, pi/2 and 5 pi/6 (asserted; hollow dots).
"""

import math

import numpy as np
from _f4_03 import gauss

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T0 = 3.0
T = np.linspace(-15, 21, 36001)
X = 0.4
NUM = np.trapezoid(gauss(T - T0) * np.exp(-1j * X * T), T) / math.sqrt(2 * math.pi)
assert abs(NUM - math.exp(-X * X / 2) * np.exp(-3j * X)) < 1e-9
ZEROS = [math.pi / 6, math.pi / 2, 5 * math.pi / 6]
for z in ZEROS:
    assert abs(math.cos(3 * z)) < 1e-12

ALT = ("(a) Two bell-shaped pulses of height 1 against the time: a dashed one centred at 0 and a dark one centred "
       "at 3. (b) A coloured curve that oscillates between two dashed bell curves, the upper one of height 1 and "
       "its mirror below, against a horizontal axis from minus 3 to 3; hollow dots mark where it crosses zero on "
       "the right.")


@figure("f4-03-shift", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def shift(a, b):
    f = ph.Frame(a, (-3, 7), (0, 1.1), box=(0, 0, 2.6, 1.6))
    f.axes("t/\\sigma", "", xticks=[-2, 0, 2, 3, 4, 6], yticks=[0, 0.5, 1], grid=False)
    t = np.linspace(-3, 7, 1001)
    f.curve((t, gauss(t)), color="ink", width=style.CTRL, dash="dashed")
    f.curve((t, gauss(t - T0)), color="ink", width=style.CURVE)
    a.caption = "the pulse, delayed by $3\\sigma$"

    g = ph.Frame(b, (-3, 3), (-1.1, 1.1), box=(0, 0, 2.6, 1.6))
    g.axes("\\sigma\\omega", "", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[-1, 0, 1], grid=False, xat=-1.1)
    b.path([g(-3, 0.0), g(3, 0.0)], color="muted", width=style.GRID)
    x = np.linspace(-3, 3, 1201)
    for s in (1, -1):
        g.curve((x, s * gauss(x)), color="ink", width=style.CTRL, dash="dashed")
    g.curve((x, gauss(x) * np.cos(T0 * x)), color="accent", width=style.CURVE)
    for z in ZEROS:
        g.point(z, 0.0, r=1.8, hollow=True)
    b.caption = "the real part of its transform"
