"""F4, Chapter 3, fig:ftr-predict. Two tone bursts of 1.0 kHz.

The signal cos(2 pi nu_0 t) for |t| < tau/2 and zero outside, nu_0 = 1.0 kHz, of the same height 1, against t in ms
from -12 to 12: (a) tau = 2.0 ms, two periods; (b) tau = 20 ms, twenty periods (ink). The number of periods in each
burst is nu_0 tau (asserted).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

NU0 = 1.0                                  # kHz
TAUS = (2.0, 20.0)                         # ms
assert [round(NU0 * t) for t in TAUS] == [2, 20]

ALT = ("Two graphs of a signal against the time from minus 12 to 12 milliseconds. (a) A short burst of two "
       "oscillations in the middle, zero elsewhere. (b) A long burst of twenty oscillations from minus 10 to 10 "
       "milliseconds, of the same height.")


def burst(c, tau, cap):
    f = ph.Frame(c, (-12, 12), (-1.3, 1.3), box=(0, 0, 2.2, 1.4))
    f.axes("t", "", "ms", "", xticks=[-10, 0, 10], yticks=[-1, 0, 1], grid=False, xat=-1.3)
    t = np.linspace(-tau / 2, tau / 2, int(200 * tau) + 1)
    xs = np.concatenate([[-12.0, -tau / 2], t, [tau / 2, 12.0]])
    ys = np.concatenate([[0.0, 0.0], np.cos(2 * math.pi * NU0 * t), [0.0, 0.0]])
    f.curve((xs, ys), color="ink", width=style.CURVE)
    c.caption = cap


@figure("f4-03-predict", size=(WIDE, 1.5), panels=2, share=False, alt=ALT)
def predict(a, b):
    burst(a, TAUS[0], "$\\tau = 2.0\\,\\mathrm{ms}$")
    burst(b, TAUS[1], "$\\tau = 20\\,\\mathrm{ms}$")
