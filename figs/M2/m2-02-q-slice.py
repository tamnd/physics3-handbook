"""M2, Chapter 2, fig:dmp-q-slice. The energy of each cycle, and the slice that each cycle loses.

Q = 50, released from rest. Bar n is the energy E_n at the start of cycle n, at the turning point t = n T_d, where
E_n = E0 e^(-n gamma T_d) exactly (Section 2.4). The dark top of each bar is the energy lost in that cycle,
Delta E = E_n - E_(n+1). The fraction lost is 1 - e^(-gamma T_d) = 0.118 in every cycle, close to 2 pi/Q = 0.126:
for large Q, Q is 2 pi times the energy over the loss in one cycle. The moving figure sets Q and runs the cycles.
"""

import math

from _m2_02 import omega_d

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Q = 50.0
W0 = 1.0
GAM = W0 / Q
TD = 2 * math.pi / omega_d(W0, GAM)
FRAC = 1 - math.exp(-GAM * TD)
EN = [math.exp(-n * GAM * TD) for n in range(9)]
assert round(FRAC, 3) == 0.118 and round(2 * math.pi / Q, 3) == 0.126

ALT = ("A bar chart of the energy at the start of each of eight cycles. The bars shrink from 1 to about 0.37. The "
       "top of each bar is shaded dark: it is the energy lost in that cycle, about 12 percent of the bar each time.")


@figure("m2-02-q-slice", size=(FULL, 2.2), alt=ALT)
def q_slice(c):
    f = ph.Frame(c, (-0.6, 8.0), (0, 1.08), box=(0, 0, 8.0, 2.6))
    f.axes("n", r"E_n/E_0", xticks=list(range(8)), yticks=[0, 0.5, 1], over=0.2)
    w = 0.3
    for n in range(8):
        lo, hi = EN[n + 1], EN[n]
        c.path([f(n - w, 0), f(n + w, 0), f(n + w, lo), f(n - w, lo)], color="ink", width=style.CTRL,
               closed=True, fill="light")
        c.path([f(n - w, lo), f(n + w, lo), f(n + w, hi), f(n - w, hi)], color="accent", width=style.CTRL,
               closed=True, fill="accent")
    c.brace(f(7 + w + 0.1, EN[7]), f(7 + w + 0.1, EN[8]), r"\Delta E")
    c.label(f(4.5, 0.92), r"\Delta E/E = 0.118,\quad 2\pi/Q = 0.126", pos="right")
