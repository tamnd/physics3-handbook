"""M2, Chapter 2, fig:dmp-energy-log. The energy of a damped oscillator on a log scale.

Q = 10, released from rest, against t/T0 with T0 = 2 pi/omega0. The solid curve is the exact energy
E = (m v^2 + k x^2)/2 of the motion of Section 2.3, in units of its start E0. It falls in steps: fast where the speed
is large, since dE/dt = -b v^2 (der:dmp-energy-loss), and not at all at the turning points, where v = 0. The dashed
line is E0 e^(-gamma t), straight on the log scale. At t = tau = 1/gamma = Q/omega0 = 1.59 T0 the energy is E0/e.
"""

import math

import numpy as np
from _m2_02 import energy_from_rest, omega_d, pow10

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W0 = 2 * math.pi
Q = 10.0
GAM = W0 / Q
TAU = 1 / GAM
T = np.linspace(0, 6, 1801)
E = energy_from_rest(T, W0, GAM)
assert round(TAU, 2) == 1.59
assert np.all(np.diff(E) <= 1e-9)                                   # the energy never grows
TD = 2 * math.pi / omega_d(W0, GAM)
assert abs(energy_from_rest([TD], W0, GAM)[0] / math.exp(-GAM * TD) - 1) < 1e-6    # on the line at each turning point

ALT = ("A graph of the energy against time over six periods, on a logarithmic scale from 1 down to one hundredth. "
       "A dashed straight line falls from 1 to about 0.02. The exact energy follows it in a staircase: it drops "
       "steeply twice in each period and is flat between the drops, touching the line at each turning point. A "
       "mark at 1.59 periods shows where the energy is one over e of its start.")


@figure("m2-02-energy-log", size=(FULL, 2.4), alt=ALT)
def energy_log(c):
    f = ph.Frame(c, (0, 6), (-2, 0.05), box=(0, 0, 8.0, 3.0))
    f.axes(r"t/T_0", r"E/E_0", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[-2, -1, 0],
           yticklabels=[pow10(-2), pow10(-1), "1"], over=0.2)
    f.curve(lambda s: -GAM * s / math.log(10), color="muted", width=style.VECTOR, dash="dashed")
    f.curve((T, np.log10(E)), color="accent")
    y = -1 / math.log(10)
    c.segment(f(0, y), f(TAU, y), color="muted", width=style.CONSTR, dash="dotted")
    c.segment(f(TAU, -2), f(TAU, y), color="muted", width=style.CONSTR, dash="dotted")
    c.label(f(TAU, -2), r"\tau", pos="above right")
    c.label(f(0, y), r"1/e", pos="above right", color="mutedtext")
    c.label(f(4.2, -GAM * 4.2 / math.log(10)), r"e^{-\gamma t}", pos="above right", color="mutedtext")
