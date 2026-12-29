"""E3, Chapter 13, fig:lim-decay. A wave in an absorbing material, eq:lim-damped-wave, with n = 1.5 and kappa = 0.05.

The field at one moment (t = 0), E/E_0 = exp(-2 pi kappa u) cos(2 pi n u), against the depth u = z/lambda from 0 to 8
(lambda the vacuum wavelength), the solid curve; the envelope +-exp(-2 pi kappa u), dashed. A dotted upright line
at the depth 1/(2 pi kappa) = 3.18 lambda (asserted, the text rounds it to 3.2), where the envelope is 1/e = 0.368,
marked by a dot and the label 1/e. A double arrow between two neighbouring crests near u = 6 shows their distance
lambda/n = 0.667 lambda (asserted).
"""

import math

import numpy as np

from _e3_13 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

N, K = 1.5, 0.05
DEPTH = 1 / (2 * math.pi * K)
assert round(DEPTH, 2) == 3.18 and round(DEPTH, 1) == 3.2 and round(1 / N, 3) == 0.667
US = np.linspace(0, 8, 2001)
ENV = np.exp(-2 * math.pi * K * US)
FIELD = ENV * np.cos(2 * math.pi * N * US)
C1, C2 = 6.0, 6.0 + 1 / N              # crests: cos(2 pi n u) = 1 at u = m/n; m = 9 and 10
assert abs(math.cos(2 * math.pi * N * C1) - 1) < 1e-12 and abs(math.cos(2 * math.pi * N * C2) - 1) < 1e-12
BOX = (0.0, 0.0, 4.6, 1.8)

ALT = ("A graph of the field of a wave against the depth in a material, in units of the vacuum wavelength, from 0 "
       "to 8. The wave swings up and down with crests two thirds of a wavelength apart, and its swings shrink with "
       "depth. Two dashed curves, the envelope, fall from plus and minus 1. A dotted line at 3.2 wavelengths marks "
       "where the envelope has fallen to 1 over e.")


@figure("e3-13-decay", size=(W(0.85), 1.9), alt=ALT)
def decay(c):
    f = ph.Frame(c, (0, 8), (-1.0, 1.0), box=BOX)
    f.axes(r"z/\lambda", r"E/E_0", xticks=[0, 2, 4, 6, 8], yticks=[-1, 0, 1], grid=False, over=(0.15, 0.1))
    c.segment(f(0, 0), f(8, 0), color="muted", width=style.CONSTR)
    for s in (1, -1):
        f.curve((US, s * ENV), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((US, FIELD), color="accent", width=style.CURVE)
    e = math.exp(-1)
    c.segment(f(DEPTH, -1.0), f(DEPTH, 1.0), color="muted", width=style.CTRL, dash="dotted")
    f.point(DEPTH, e, r=2.0)
    c.label(f(DEPTH, e), r"1/\mathrm{e}", pos="above right", gap=2)
    top = float(np.exp(-2 * math.pi * K * C1)) + 0.12
    c.arrow(f(C1, top), f(C2, top), color="ink", width=style.CTRL, both=True)
    c.label(f((C1 + C2) / 2, top), r"\lambda/n", pos="above", gap=2)
