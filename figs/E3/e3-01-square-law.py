"""E3, Chapter 1, fig:lit-square-law. What a square-law detector sees.

Red light of 461 THz (650 nm), over four periods, 4/461e12 s = 8.67 fs (asserted). (a) The field E/E0 = cos(2 pi nu t).
(b) Its square, which goes through two cycles in each period, and its mean 1/2 (dashed). (c) A wave of half the
amplitude: the square peaks at 1/4 and its mean is 1/8, a quarter of the mean of (b).
"""

import numpy as np

from _e3_01 import C
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

NU = C / 650e-9
assert round(NU / 1e12) == 461
T4 = 4 / NU * 1e15
assert round(T4, 2) == 8.67
TS = np.linspace(0.0, T4, 600)
PH = 2 * np.pi * NU * TS * 1e-15

ALT = ("Three graphs against the time from 0 to 8.7 femtoseconds. (a) The field of red light, a cosine wave between "
       "minus 1 and 1 in units of its amplitude, through four periods. (b) Its square, a wave between 0 and 1 with "
       "eight humps, and a dashed line at one half, its mean. (c) The square of a wave of half the amplitude, with "
       "humps up to one quarter and a dashed mean at one eighth.")


def frame(p, yr, ylab, yticks):
    f = ph.Frame(p, (0.0, 10.5), yr, box=(0.0, 0.0, 3.6, 2.4))
    f.axes("t", ylab, "fs", "", xticks=[0, 4, 8], yticks=yticks)
    return f


@figure("e3-01-square-law", size=(FULL - 0.1, 1.7), panels=3, share=False, alt=ALT)
def square_law(a, b, c):
    f = frame(a, (-1.1, 1.1), "E/E_0", [-1, 0, 1])
    f.curve((TS, np.cos(PH)))
    a.caption = "the field"
    f = frame(b, (0.0, 1.1), "E^2/E_0^2", [0, 0.5, 1])
    f.curve((TS, np.cos(PH) ** 2))
    f.curve(([0.0, T4], [0.5, 0.5]), color="ink", width=style.VECTOR, dash="dashed")
    b.label(f(T4, 0.5), r"\tfrac{1}{2}", pos="right")
    b.caption = "its square and its mean"
    f = frame(c, (0.0, 1.1), "E^2/E_0^2", [0, 0.5, 1])
    f.curve((TS, 0.25 * np.cos(PH) ** 2))
    f.curve(([0.0, T4], [0.125, 0.125]), color="ink", width=style.VECTOR, dash="dashed")
    c.label(f(T4, 0.125), r"\tfrac{1}{8}", pos="right")
    c.caption = "half the amplitude"
