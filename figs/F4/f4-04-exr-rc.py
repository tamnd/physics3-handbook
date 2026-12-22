"""F4, Chapter 4, fig:dlt-exr-rc. A pulse through a filter of a resistor and a capacitor.

The input of exr:dlt-rc-pulse is 1.0 V from t = 0 to 2.0 ms (ink); the filter has tau = 1.0 ms and the impulse
response Theta(t) e^(-t/tau)/tau. The output (accent) is 1 - e^(-t/tau) during the pulse and
(1 - e^(-2)) e^(-(t - 2 ms)/tau) after it: 0.8647 V at 2.0 ms and 0.1170 V at 4.0 ms (asserted, and checked against
a numerical convolution on the grid).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TAU, LEN = 1.0, 2.0
T = np.linspace(-1, 6, 1401)
VIN = np.where((T >= 0) & (T < LEN), 1.0, 0.0)


def out(t):
    t = np.asarray(t, float)
    during = 1 - np.exp(-np.clip(t, 0, None) / TAU)
    after = (1 - math.exp(-LEN / TAU)) * np.exp(-(t - LEN) / TAU)
    return np.where(t < 0, 0.0, np.where(t < LEN, during, after))


VOUT = out(T)
assert round(float(out(2.0)), 4) == 0.8647 and round(float(out(4.0)), 4) == 0.1170
DT = T[1] - T[0]
H = np.where(T >= 0, np.exp(-np.clip(T, 0, None) / TAU) / TAU, 0.0)
NUM = np.convolve(VIN, H[T >= 0])[: T.size] * DT
assert float(abs(NUM - VOUT).max()) < 0.01

ALT = ("A rectangle of height 1 from 0 to 2 milliseconds, drawn as the input, and the output, which starts at 0, "
       "climbs with a bending curve to 0.86 at the end of the pulse, then falls smoothly towards zero, to about 0.12 "
       "at 4 milliseconds.")


@figure("f4-04-exr-rc", size=(WIDE, 1.8), alt=ALT)
def exr_rc(c):
    f = ph.Frame(c, (-1, 6), (0, 1.15), box=(0, 0, 3.6, 1.6))
    f.axes("t", "\\text{voltage}", xunit="ms", yunit="V", xticks=[-1, 0, 1, 2, 3, 4, 5, 6], yticks=[0, 0.5, 1],
           grid=False)
    f.curve((T, VIN), color="ink", width=style.CURVE)
    f.curve((T, VOUT), color="accent", width=style.CURVE)
    f.point(2.0, float(out(2.0)), r=1.6, hollow=False, color="accent")
    f.point(4.0, float(out(4.0)), r=1.6, hollow=False, color="accent")
    c.label(f(2.0, float(out(2.0))), "0.865", pos="right", size="small")
    c.label(f(4.0, float(out(4.0))), "0.117", pos="above", size="small")
