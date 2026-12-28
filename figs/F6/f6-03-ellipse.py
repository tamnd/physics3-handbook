"""F6, Chapter 3, fig:nlf-ellipse. The height and the width of the simulated resonance: the error ellipse and toys.

The ellipse is (theta - theta_hat)^T V^-1 (theta - theta_hat) = 1 in the plane of Gamma and H, with V the 2 x 2 part of
the covariance (J^T J)^-1 of the fit; its shadows on the two axes (dashed) are the bands of one standard deviation,
u(Gamma) = 0.090 Hz and u(H) = 0.016. The dots are 400 fits to simulated sets made like the first, with numpy's
generator, not that of the Go tests; they fall along the tilt of the ellipse, the correlation -0.71: a taller peak
goes with a narrower one.
"""
import math

import numpy as np

from _f6_03 import F, PL, RHO_HG, SL, U, VL, lm, lorentz

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

RNG = np.random.default_rng(880)
TRUE = [1.0, 880.0, 4.0]
TOYS = []
for _ in range(400):
    y = lorentz(F, TRUE) + U * RNG.standard_normal(len(F))
    path, _, ok = lm(lorentz, F, y, U, [0.8, 879, 6])
    assert ok and path[-1][2] > 0
    TOYS.append(path[-1])
TOYS = np.array(TOYS)
R = float(np.corrcoef(TOYS[:, 0], TOYS[:, 2])[0, 1])
assert abs(R - RHO_HG) < 0.08 and abs(TOYS[:, 2].std() / SL[2] - 1) < 0.12

C = np.array([[VL[2, 2], VL[2, 0]], [VL[0, 2], VL[0, 0]]])          # (Gamma, H)
W, E = np.linalg.eigh(C)
ELL = [PL[[2, 0]] + E @ (np.sqrt(W) * np.array([math.cos(t), math.sin(t)]))
       for t in np.linspace(0, 2 * math.pi, 241)]

ALT = ("A graph of the height H, from 0.94 to 1.06, against the width Gamma, from 3.7 to 4.3 Hz. A cloud of small "
       "dots runs from upper left to lower right. A tilted ellipse, also from upper left to lower right, sits in "
       "the middle of the cloud. Two dashed vertical lines touch the ellipse on the left and the right, and two "
       "dashed horizontal lines touch it at the top and the bottom.")


@figure("f6-03-ellipse", size=(FULL, 2.4), aspect="auto", alt=ALT)
def ellipse(c):
    f = ph.Frame(c, (3.7, 4.3), (0.94, 1.06), box=(0, 0, 2.6, 2.0))
    f.axes("\\Gamma", "H", "Hz", "", xticks=[3.7, 3.8, 3.9, 4.0, 4.1, 4.2, 4.3], yticks=[0.95, 1.0, 1.05],
           grid=False, over=0.1)
    for g, h in TOYS[:, [2, 0]]:
        if 3.7 <= g <= 4.3 and 0.94 <= h <= 1.06:
            f.point(g, h, r=0.8, color="ink")
    g0, h0 = PL[2], PL[0]
    for x in (g0 - SL[2], g0 + SL[2]):
        c.segment(f(x, 0.94), f(x, 1.06), color="ink", width=style.CTRL, dash="dashed")
    for y in (h0 - SL[0], h0 + SL[0]):
        c.segment(f(3.7, y), f(4.3, y), color="ink", width=style.CTRL, dash="dashed")
    c.path(f.pts([p[0] for p in ELL], [p[1] for p in ELL]), color="accent", width=style.CURVE)
    f.point(g0, h0, r=1.8, color="accent")
