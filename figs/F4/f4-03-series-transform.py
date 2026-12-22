"""F4, Chapter 3, fig:ftr-series-transform. From the lines of a train to the transform of one pulse.

A rectangular pulse of length tau and height 1 repeated with the period (a) T = 2 tau, (b) T = 4 tau, (c) T = 8 tau.
Above, the train (ink) against t/tau from -10 to 10. Below, the lines T c_n/tau = sinc(pi n tau/T) (stems and dots)
at the frequencies omega_n tau/2 pi = n tau/T, and the transform of the single pulse divided by tau,
p~(omega)/tau = sinc(omega tau/2) (dashed), against omega tau/2 pi from -3 to 3. The tops of the stems lie on the
dashed curve for every T (asserted), and the line c_n is missing where n tau/T is a nonzero whole number.
"""

import math

import numpy as np
from _f4_03 import sinc

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PERIODS = (2, 4, 8)


def lines(T):
    n = np.arange(-3 * T, 3 * T + 1)
    t = np.linspace(-0.5, 0.5, 20001)
    c = np.array([np.trapezoid(np.exp(-2j * math.pi * k * t / T), t) / T for k in n])
    return n / T, T * c.real


for T in PERIODS:
    x, h = lines(T)
    assert np.max(np.abs(h - sinc(math.pi * x))) < 1e-8

ALT = ("Three columns, for the period 2, 4 and 8 times the length of the pulse. At the top of each, a train of "
       "rectangular pulses, farther apart from left to right. Below each, vertical stems of a line spectrum against "
       "the frequency from minus 3 to 3, with the tallest stem of height 1 at 0. The tops of the stems all lie on "
       "the same dashed curve, a central hump with small ripples that cross zero; from left to right the stems come "
       "two, four and eight to each unit of the frequency.")


def column(c, T):
    f = ph.Frame(c, (-10, 10), (0, 1.2), box=(0, 1.55, 2.0, 2.1))
    f.axes("t/\\tau", "", xticks=[-8, 0, 8], yticks=[], grid=False)
    xs, ys = [-10.0], [0.0]
    for k in range(-6, 7):
        m = k * T
        if -10 < m - 0.5 and m + 0.5 < 10:
            xs += [m - 0.5, m - 0.5, m + 0.5, m + 0.5]
            ys += [0.0, 1.0, 1.0, 0.0]
    xs.append(10.0)
    ys.append(0.0)
    f.curve((np.array(xs), np.array(ys)), color="ink", width=style.CURVE)

    g = ph.Frame(c, (-3, 3), (-0.3, 1.1), box=(0, 0, 2.0, 1.15))
    g.axes("\\omega\\tau/2\\pi", "", xticks=[-3, -2, -1, 0, 1, 2, 3],
           xticklabels=["", "-2", "", "0", "", "2", ""], yticks=[0, 1], grid=False, xat=-0.3)
    c.path([g(-3, 0.0), g(3, 0.0)], color="muted", width=style.GRID)
    u = np.linspace(-3, 3, 1201)
    g.curve((u, sinc(math.pi * u)), color="ink", width=style.CTRL, dash="dashed")
    x, h = lines(T)
    for xi, hi in zip(x, h):
        if abs(hi) > 1e-9:
            c.path([g(xi, 0.0), g(xi, hi)], color="accent", width=style.CTRL)
            g.point(xi, hi, r=1.3, color="accent")
    c.caption = "$T = %d\\tau$" % T


@figure("f4-03-series-transform", size=(FULL, 2.4), panels=3, share=False, alt=ALT)
def series_transform(a, b, c):
    for p, T in zip((a, b, c), PERIODS):
        column(p, T)
