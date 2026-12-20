"""E1, Chapter 11, fig:lac-power-curves. The power p = V I of one part at each moment (colour), over V0 I0, against
t/T, with V/V0 (solid), I/I0 (dashed) and the mean power (dotted). (a) A resistor: V = I = cos, p = cos^2, mean 1/2.
(b) A coil: I = cos, V = cos(. + pi/2) = -sin, p = -sin(2 w t)/2, mean 0. (c) A current that lags the voltage by 60
degrees: p = cos(w t) cos(w t - 60 deg), mean cos(60 deg)/2 = 1/4."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TS = np.linspace(0, 1.5, 601)
W = 2 * math.pi * TS
LAG = math.radians(60)
PANELS = [("resistor", np.cos(W), np.cos(W)), ("coil", np.cos(W + math.pi / 2), np.cos(W)),
          (r"lag $60^\circ$", np.cos(W), np.cos(W - LAG))]
MEANS = [float(np.mean((v * i)[:400])) for _, v, i in PANELS]
assert np.allclose(MEANS, [0.5, 0.0, 0.25], atol=1e-12)

ALT = ("Three graphs against time over one and a half periods, each with a voltage, a current and the power, their "
       "product. For a resistor the power is a curve between 0 and 1 that never goes negative, with a mean of one "
       "half. For a coil the power swings between minus one half and plus one half at twice the frequency, and its "
       "mean is zero. For a current that lags the voltage by 60 degrees the power is mostly positive with short "
       "negative parts, and its mean is one quarter.")


@figure("e1-11-power-curves", size=(FULL, 1.9), panels=3, share=False, aspect="auto", alt=ALT)
def power_curves(a, b, c):
    for cv, (name, v, i), m in zip((a, b, c), PANELS, MEANS):
        f = ph.Frame(cv, (0, 1.5), (-1.15, 1.15), box=(0, 0, 2.0, 1.6))
        f.axes("t/T", "", xticks=[0, 0.5, 1, 1.5], yticks=[-1, -0.5, 0, 0.5, 1], xat=-1.15, over=(0.2, 0.15))
        f.curve((TS, v), color="ink", width=style.CTRL)
        f.curve((TS, i), color="ink", width=style.CTRL, dash="dashed")
        f.curve((TS, v * i), color="accent")
        f.curve(lambda t, m=m: m, color="ink", width=style.VECTOR, dash="dotted")
        cv.label(f(1.5, m), r"\bar{p}", pos="right")
        if cv is a:
            cv.label(f(0.5, float(np.interp(0.5, TS, v * i))), "p", pos="above", color="accent")
        cv.caption = name
