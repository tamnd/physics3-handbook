"""F4, Chapter 3, fig:ftr-exr-two-pulses. The spectrum of two equal pulses, one delayed by t_0.

Gaussian pulses with sigma = 0.10 ps (field e^(-t^2/2 sigma^2)) on a carrier nu_0 with nu_0 t_0 a whole number, and
t_0 = 1.0 ps. Against the offset x = nu - nu_0 in THz from -4 to 4: the energy spectrum of the pair divided by four
times the peak of one pulse, cos^2(pi x t_0) e^(-(2 pi sigma x)^2) (accent), and four times the spectrum of one pulse
on the same scale, e^(-(2 pi sigma x)^2), the envelope of the fringes (dashed); grid every 0.5 THz and every 0.1.
The fringes cos^2 peak every 1/t_0 = 1.0 THz and touch the envelope there (the product peaks 0.04 THz nearer 0
at +-1 THz), with zeros at the half-whole offsets; the envelope falls to 1/2 at +-1.325 THz, a full width of
2.650 THz (asserted), which gives 0.441/2.650 THz = 0.1665 ps for each pulse, equal to 2 sigma sqrt(ln 2) (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SIG, T0 = 0.10, 1.0                     # ps
X = np.linspace(-4, 4, 3201)
ENV = np.exp(-(2 * math.pi * SIG * X) ** 2)
PAIR = np.cos(math.pi * X * T0) ** 2 * ENV
HALF = math.sqrt(math.log(2)) / (2 * math.pi * SIG)
assert round(HALF, 3) == 1.325 and round(2 * HALF, 3) == 2.650
FW = 2 * math.log(2) / math.pi / (2 * HALF)
assert round(FW, 4) == 0.1665 and abs(FW - 2 * SIG * math.sqrt(math.log(2))) < 1e-12
FR = np.cos(math.pi * X * T0) ** 2
k = np.argmax(np.where((X > 0.5) & (X < 1.5), FR, 0.0))
assert abs(X[k] - 1 / T0) < 1e-9                    # the fringes peak at whole THz
k = np.argmax(np.where((X > 0.5) & (X < 1.5), PAIR, 0.0))
assert round(X[k], 2) == 0.96                       # the falling envelope pulls the peak in by 0.04 THz

ALT = ("A graph against the offset of the frequency from minus 4 to 4 terahertz, on a grid. A dashed bell of height "
       "1 at 0 encloses a coloured curve of fringes: peaks at 0 and near each whole terahertz, which touch the dashed "
       "bell and shrink with it, and zeros halfway between them.")


@figure("f4-03-exr-two-pulses", size=(FULL, 1.8), alt=ALT)
def exr_two_pulses(c):
    f = ph.Frame(c, (-4, 4), (0, 1.0), box=(0, 0, 4.6, 1.8))
    xt = [0.5 * k for k in range(-8, 9)]
    yt = [round(0.1 * k, 1) for k in range(11)]
    f.axes("\\nu - \\nu_0", "", "THz", "", xticks=xt, yticks=yt,
           xticklabels=[("%d" % x) if x == int(x) else "" for x in xt],
           yticklabels=[("%g" % y) if y in (0.0, 0.5, 1.0) else "" for y in yt], grid=True)
    f.curve((X, ENV), color="ink", width=style.CTRL, dash="dashed")
    f.curve((X, PAIR), color="accent", width=style.CURVE)
