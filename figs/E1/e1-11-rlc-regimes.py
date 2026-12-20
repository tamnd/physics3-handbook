"""E1, Chapter 11, fig:lac-rlc-regimes. The charge of a series RLC circuit that starts with q0 on the capacitor and no
current, against w0 t, for three values of the damping rate gamma = R/(2L): gamma = 0.1 w0 (under damped, it rings),
gamma = w0 (critically damped, the fastest return with no overshoot) and gamma = 3 w0 (over damped, a slow creep)."""

import math

import numpy as np
from _e1_11 import rlc_charge

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

XS = np.linspace(0, 20, 801)
UNDER, CRIT, OVER = (rlc_charge(XS, g, 1.0) for g in (0.1, 1.0, 3.0))
assert min(UNDER) < -0.5 and min(CRIT) >= 0 and min(OVER) >= 0
assert all(CRIT[k] <= OVER[k] for k in range(len(XS)) if XS[k] > 0.5)      # the critical one is the fastest

ALT = ("A graph of the charge over its first value against omega 0 times t, from 0 to 20. The under damped curve "
       "swings above and below zero with a shrinking size. The critically damped curve falls smoothly to zero in a "
       "few units of time without crossing it. The over damped curve also stays above zero but falls much more "
       "slowly.")


@figure("e1-11-rlc-regimes", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def rlc_regimes(c):
    f = ph.Frame(c, (0, 20), (-1.0, 1.1), box=(0, 0, 3.6, 2.2))
    f.axes("\\omega_0 t", "q/q_0", xticks=[0, 5, 10, 15, 20], yticks=[-1, -0.5, 0, 0.5, 1], xat=0)
    f.curve((XS, UNDER), color="accent")
    f.curve((XS, CRIT), color="ink", width=style.VECTOR)
    f.curve((XS, OVER), color="ink", width=style.VECTOR, dash="dashed")
    c.label(f(5.6, -0.55), r"\gamma = 0.1\,\omega_0", pos="below", color="accent")
    c.label(f(2.8, 0.25), r"\gamma = \omega_0", pos="right")
    c.label(f(12, 0.55), r"\gamma = 3\,\omega_0", pos="above")
