"""F4, Chapter 3, fig:ftr-exp-lorentz. A decaying wave and its Lorentzian line.

(a) The real part e^(-gamma t) cos(omega_0 t) of the decaying wave of eq:ftr-decay (ink) for omega_0 = 20 gamma,
zero before t = 0, inside its envelope +-e^(-gamma t) (dashed), against gamma t from -1 to 5. (b) Its energy spectrum
|f~|^2 = 1/(gamma^2 + (omega - omega_0)^2) in units of its peak 1/gamma^2 (accent), against (omega - omega_0)/gamma
from -6 to 6; it is 1/2 at +-1 (dots), so the full width is 2 gamma. A trapezoid sum of the transform of the wave at
omega = omega_0 + gamma agrees with 1/(gamma + i gamma) to 1e-4 (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W0 = 20.0
T = np.linspace(0, 40, 400001)
NUM = np.trapezoid(np.exp(-T) * np.exp(1j * W0 * T) * np.exp(-1j * (W0 + 1) * T), T)
assert abs(NUM - 1 / (1 + 1j)) < 1e-4


def lor(u):
    return 1 / (1 + u * u)


assert lor(1.0) == 0.5

ALT = ("(a) A graph of a wave against the time from minus 1 to 5 decay times: zero before the time 0, then fast "
       "oscillations whose height shrinks between two dashed curves that fall from 1 and minus 1 toward zero. "
       "(b) A bell-shaped peak of height 1 at 0 against the offset of the frequency from minus 6 to 6, with long "
       "tails; dots mark the half height at plus and minus 1.")


@figure("f4-03-exp-lorentz", size=(FULL, 1.9), panels=2, ratios=(1.3, 1.0), share=False, alt=ALT)
def exp_lorentz(a, b):
    f = ph.Frame(a, (-1, 5), (-1.1, 1.1), box=(0, 0, 3.0, 1.6))
    f.axes("\\gamma t", "", xticks=[-1, 0, 1, 2, 3, 4, 5], yticks=[-1, 0, 1], grid=False, xat=-1.1)
    a.path([f(-1, 0.0), f(5, 0.0)], color="muted", width=style.GRID)
    t = np.linspace(0, 5, 4001)
    for s in (1, -1):
        f.curve((t, s * np.exp(-t)), color="ink", width=style.CTRL, dash="dashed")
    f.curve((np.concatenate([[-1.0, 0.0], t]), np.concatenate([[0.0, 0.0], np.exp(-t) * np.cos(W0 * t)])),
            color="ink", width=style.CURVE)
    a.caption = "the decaying wave"

    g = ph.Frame(b, (-6, 6), (0, 1.1), box=(0, 0, 2.4, 1.6))
    g.axes("(\\omega - \\omega_0)/\\gamma", "", xticks=[-6, -3, -1, 1, 3, 6], yticks=[0, 0.5, 1], grid=False)
    u = np.linspace(-6, 6, 1201)
    g.curve((u, lor(u)), color="accent", width=style.CURVE)
    for s in (-1, 1):
        g.point(s, 0.5, r=1.8)
    b.caption = "its energy spectrum"
