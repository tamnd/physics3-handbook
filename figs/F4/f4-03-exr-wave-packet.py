"""F4, Chapter 3, fig:ftr-exr-wave-packet. A Gaussian wave packet and its spectrum.

Drawn with k_0 s = 8. (a) Re psi = e^(-x^2/4s^2) cos(k_0 x) (ink) inside its envelope +-e^(-x^2/4s^2) (dashed),
against x/s from -5 to 5. (b) |psi~|^2 divided by its peak, e^(-2 u^2) with u = (k - k_0) s (accent), against u
from -2 to 2; the rms width of |psi~|^2 is Delta k s = 1/2 (asserted from a sum), marked by dots at u = +-1/2, where
the curve is e^(-1/2) = 0.607. A trapezoid sum of psi~ at u = 0.3 matches 2 s sqrt(pi) e^(-u^2) (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

K0 = 8.0
XX = np.linspace(-30, 30, 60001)
PSI = np.exp(-XX ** 2 / 4) * np.exp(1j * K0 * XX)
U = 0.3
NUM = np.trapezoid(PSI * np.exp(-1j * (K0 + U) * XX), XX)
assert abs(NUM - 2 * math.sqrt(math.pi) * math.exp(-U * U)) < 1e-9
UU = np.linspace(-10, 10, 20001)
S = np.exp(-2 * UU ** 2)
assert abs(math.sqrt(float(np.trapezoid(UU ** 2 * S, UU) / np.trapezoid(S, UU))) - 0.5) < 1e-9

ALT = ("(a) A wave of fast oscillations against x over s from minus 5 to 5, tallest at 0, inside a dashed "
       "bell-shaped envelope and its mirror. (b) A coloured bell of height 1 against the offset of the wave number "
       "from minus 2 to 2, with dots at plus and minus one half where it has fallen to about 0.6.")


@figure("f4-03-exr-wave-packet", size=(FULL, 1.8), panels=2, ratios=(1.3, 1.0), share=False, alt=ALT)
def exr_wave_packet(a, b):
    f = ph.Frame(a, (-5, 5), (-1.1, 1.1), box=(0, 0, 3.0, 1.5))
    f.axes("x/s", "", xticks=[-4, -2, 0, 2, 4], yticks=[-1, 0, 1], grid=False, xat=-1.1)
    a.path([f(-5, 0.0), f(5, 0.0)], color="muted", width=style.GRID)
    x = np.linspace(-5, 5, 2001)
    env = np.exp(-x * x / 4)
    for s in (1, -1):
        f.curve((x, s * env), color="ink", width=style.CTRL, dash="dashed")
    f.curve((x, env * np.cos(K0 * x)), color="ink", width=style.CURVE)
    a.caption = "$\\operatorname{Re}\\psi$"

    g = ph.Frame(b, (-2, 2), (0, 1.1), box=(0, 0, 2.3, 1.5))
    g.axes("(k - k_0)s", "", xticks=[-2, -1, 0, 1, 2], yticks=[0, 0.5, 1], grid=False)
    u = np.linspace(-2, 2, 801)
    g.curve((u, np.exp(-2 * u * u)), color="accent", width=style.CURVE)
    for s in (-0.5, 0.5):
        g.point(s, math.exp(-0.5), r=1.8)
    b.caption = "$|\\tilde{\\psi}|^2$"
