"""F4, Chapter 3, fig:ftr-parseval. The energy of a decay counted in time and in frequency.

(a) |f|^2 = e^(-2 gamma t) against gamma t from 0 to 3 (ink), the area under it shaded; the area is 1/(2 gamma).
(b) The energy spectrum |f~|^2/2 pi = 1/(2 pi (gamma^2 + (omega - omega_0)^2)), in units of 1/gamma^2, against
u = (omega - omega_0)/gamma from -8 to 8 (accent), peak 1/2 pi = 0.159; its total area, in units of 1/gamma, is
1/2 (eq:ftr-parseval), and the band |u| < 1 (shaded) holds (1/pi) arctan 1 = 1/4 of it, half (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

U = np.linspace(-20000, 20000, 4000001)
TOTAL = float(np.trapezoid(1 / (2 * math.pi * (1 + U * U)), U))
assert abs(TOTAL - 0.5) < 1e-4
assert abs(math.atan(1) / math.pi - 0.25) < 1e-15
T = np.linspace(0, 40, 400001)
assert abs(float(np.trapezoid(np.exp(-2 * T), T)) - 0.5) < 1e-8

ALT = ("(a) A curve that falls from 1 at the time 0 toward zero by the time 3, with the area under it shaded. "
       "(b) A narrow peak of height about 0.16 at 0, against the offset of the frequency from minus 8 to 8, with "
       "the band from minus 1 to 1 under it shaded.")


@figure("f4-03-parseval", size=(FULL, 1.8), panels=2, share=False, alt=ALT)
def parseval(a, b):
    f = ph.Frame(a, (0, 3), (0, 1.1), box=(0, 0, 2.6, 1.5))
    f.axes("\\gamma t", "|f|^2", xticks=[0, 1, 2, 3], yticks=[0, 0.5, 1], grid=False)
    t = np.linspace(0, 3, 301)
    a.region([f(0, 0)] + [f(x, math.exp(-2 * x)) for x in t] + [f(3, 0)], color="muted", k=0.8)
    f.curve((t, np.exp(-2 * t)), color="ink", width=style.CURVE)
    a.caption = "in time"

    g = ph.Frame(b, (-8, 8), (0, 0.18), box=(0, 0, 2.6, 1.5))
    g.axes("(\\omega - \\omega_0)/\\gamma", "", xticks=[-8, -4, -1, 1, 4, 8], yticks=[0, 0.08, 0.16], grid=False)
    u = np.linspace(-8, 8, 1601)
    s = 1 / (2 * math.pi * (1 + u * u))
    ub = np.linspace(-1, 1, 201)
    b.region([g(-1, 0)] + [g(x, 1 / (2 * math.pi * (1 + x * x))) for x in ub] + [g(1, 0)], color="accent", k=0.75)
    g.curve((u, s), color="accent", width=style.CURVE)
    b.caption = "in frequency"
