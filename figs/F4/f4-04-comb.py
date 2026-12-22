"""F4, Chapter 4, fig:dlt-comb. A comb in time is a comb in frequency, eq:dlt-comb-transform.

(a) Kicks delta(t - n T_s), drawn as arrows of height 1, at t/T_s = -3..3. (b) Their transform, arrows of height 1 in
units of omega_s = 2 pi/T_s at omega/omega_s = -3..3. (c) Kicks 2 T_s apart, at t/T_s = -2, 0, 2. (d) Their
transform: arrows of height 1/2 at the multiples of omega_s/2, the weight 2 pi/(2 T_s) = omega_s/2. The Fourier
coefficients 1/T of a comb of the period T are checked against a trapezoid sum of a narrow Gaussian kick (asserted).
"""

import math

import numpy as np
from _f4_04 import pulse

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

for per in (1.0, 2.0):
    t = np.linspace(-per / 2, per / 2, 200001)
    for m in (0, 1, 3):
        c = np.trapezoid(pulse(t, 0.002) * np.exp(-2j * math.pi * m * t / per), t) / per
        assert abs(c - 1 / per) < 1e-3 / per

ALT = ("Four graphs with arrows standing on a horizontal axis. (a) Seven arrows of height 1, one at each whole "
       "number from minus 3 to 3 of the time over the spacing. (b) Seven arrows of height 1 at the whole numbers of "
       "the frequency over the sampling frequency. (c) Arrows of height 1 at minus 2, 0 and 2. (d) Arrows of height "
       "one half at every half from minus 3 to 3.")


def teeth(c, xs, h, xname, yname, yticks, cap):
    f = ph.Frame(c, (-3.4, 3.4), (0, 1.25), box=(0, 0, 2.3, 1.0))
    f.axes(xname, yname, xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=yticks, grid=False)
    for x in xs:
        c.arrow(f(x, 0.0), f(x, h), color="accent", width=style.CURVE)
    c.caption = cap


@figure("f4-04-comb", size=(FULL, 2.9), panels=4, cols=2, share=False, alt=ALT)
def comb(a, b, c, d):
    ts, ws = "t/T_\\mathrm{s}", "\\omega/\\omega_\\mathrm{s}"
    wt, wo = "\\text{weight}", "\\text{weight}/\\omega_\\mathrm{s}"
    teeth(a, range(-3, 4), 1.0, ts, wt, [0, 1], "kicks every $T_\\mathrm{s}$")
    teeth(b, range(-3, 4), 1.0, ws, wo, [0, 0.5, 1], "their transform")
    teeth(c, (-2, 0, 2), 1.0, ts, wt, [0, 1], "kicks every $2T_\\mathrm{s}$")
    teeth(d, np.arange(-3, 3.5, 0.5), 0.5, ws, wo, [0, 0.5, 1], "their transform")
