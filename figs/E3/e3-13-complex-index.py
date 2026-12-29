"""E3, Chapter 13, fig:lim-complex-index. A dense material with one resonance, omega_p = 0.6 omega_0, gamma = 0.1
omega_0 (DENSE of _e3_13), from eq:lim-dense.

Against w = omega/omega_0 from 0 to 2:
(a) the index n (solid) and the extinction index kappa (dashed) of n - i kappa = sqrt(1 + chi) (nk, chi of _e3_13).
Asserted in _e3_13: n(0) = 1.166 = sqrt(1.36); the top of n is 1.80 at 0.96, its bottom 0.42 at 1.14; the top of kappa
is 1.28 at 1.02. A thin line marks n = 1.
(b) The reflectance at normal incidence from air, R = ((n - 1)^2 + kappa^2)/((n + 1)^2 + kappa^2): 0.010 at w = 0.5,
a top of 0.32 between 1.05 and 1.10 (asserted in _e3_13), in the band above the resonance.
This figure has a moving version (interactive=lim-oscillator), whose start values draw this figure.
"""

import math

import numpy as np

from _e3_13 import DENSE, W, chi, nk, refl
from phb.figlib import figure, style
from phb.figlib import physics as ph

WS = np.linspace(0.0, 2.0, 2001)
NS, KS = nk(chi(WS, *DENSE))
RS = refl(NS, KS)
assert abs(float(NS[0]) - math.sqrt(1 + DENSE[0] ** 2)) < 1e-12
BOX = (0.0, 0.0, 4.4, 1.3)

ALT = ("Two graphs against the frequency over the natural frequency, from 0 to 2, for a dense material with one "
       "resonance. (a) The index, solid, starts at 1.17, climbs to 1.80 just below the resonance, drops to 0.42 just "
       "above it, then rises slowly towards 1. The extinction index, dashed, is near 0 far from the resonance and "
       "peaks at 1.28 a little above it. (b) The reflectance at normal incidence: about 0.01 at low frequency, "
       "rising to a peak of 0.32 in the band just above the resonance, then falling again.")


@figure("e3-13-complex-index", size=(W(0.85), 3.0), panels=2, cols=1, share=False, alt=ALT)
def complex_index(a, b):
    f = ph.Frame(a, (0, 2), (0, 2), box=BOX)
    f.axes(r"\omega/\omega_0", "", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 1, 2], grid=False, over=(0.15, 0.1))
    a.segment(f(0, 1), f(2, 1), color="muted", width=style.CONSTR)
    f.curve((WS, KS), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((WS, NS), color="accent", width=style.CURVE)
    a.label(f(0.5, 1.5), "n", pos="center")
    a.label(f(1.2, 1.25), r"\kappa", pos="center")
    g = ph.Frame(b, (0, 2), (0, 0.4), box=BOX)
    g.axes(r"\omega/\omega_0", "R", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 0.2, 0.4], grid=False,
           over=(0.15, 0.1))
    g.curve((WS, RS), color="accent", width=style.CURVE)
