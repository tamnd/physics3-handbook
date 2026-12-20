"""M2, Chapter 2, fig:dmp-underdamped. Weak damping: the motion and its envelope.

The motion released from rest at x0 with Q = 8, so gamma = omega0/8, in units of the period T0 = 2 pi/omega0 of
the oscillator with no damping. x = A e^(-gamma t/2) cos(omega_d t - phi), with tan phi = gamma/(2 omega_d) and
A = x0/cos phi (Section 2.2): the envelope +-A e^(-gamma t/2) (dashed) starts 0.2 per cent above x0 and touches
the curve near each turning point. The time between two maxima is T_d = 2 pi/omega_d.
"""

import math

import numpy as np
from _m2_02 import from_rest, omega_d

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W0 = 2 * math.pi
Q = 8.0
GAM = W0 / Q
WD = omega_d(W0, GAM)
PHI = math.atan2(GAM / 2, WD)
AMP = 1 / math.cos(PHI)
TD = 2 * math.pi / WD
assert 1.0 < AMP < 1.003 and abs(TD - 1.00196) < 1e-4

ALT = ("A graph of displacement against time over six periods. The curve oscillates, and its swings shrink. Two "
       "dashed curves, the envelope, close in from above and below like a funnel and touch the oscillation near "
       "each turning point. A brace marks the time between two maxima, the period of the damped motion.")


@figure("m2-02-underdamped", size=(FULL, 2.3), alt=ALT)
def underdamped(c):
    f = ph.Frame(c, (0, 6), (-1.15, 1.15), box=(0, -1.0, 8.0, 1.0))
    f.axes(r"t/T_0", r"x/x_0", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[-1, 0, 1], xat=0, over=0.2)
    t = np.linspace(0, 6, 1200)
    f.curve(lambda s: AMP * math.exp(-GAM * s / 2), color="muted", width=style.VECTOR, dash="dashed")
    f.curve(lambda s: -AMP * math.exp(-GAM * s / 2), color="muted", width=style.VECTOR, dash="dashed")
    f.curve((t, from_rest(t, W0, GAM)), color="accent")
    y2 = AMP * math.exp(-GAM * 2.6 / 2)
    c.label(f(2.6, y2), r"A e^{-\gamma t/2}", pos="above right", color="mutedtext")
    c.label(f(3.6, -AMP * math.exp(-GAM * 3.6 / 2)), r"-A e^{-\gamma t/2}", pos="below right", color="mutedtext")
    y = from_rest(np.array([4 * TD]), W0, GAM)[0]
    c.brace(f(4 * TD, y + 0.12), f(5 * TD, y + 0.12), r"T_\mathrm{d}")
