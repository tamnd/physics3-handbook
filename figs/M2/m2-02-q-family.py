"""M2, Chapter 2, fig:dmp-q-family. Decays from the same start for Q = 2, 5, 20 and 100.

Each panel is the motion released from rest at x0, in units of the period T0 = 2 pi/omega0, over 12 periods, with
its envelope (dashed). By Section 2.4 the amplitude falls by e^(-pi) = 0.043 in about Q cycles: in 2 cycles for
Q = 2, in 5 for Q = 5, while for Q = 100 it keeps 0.69 of its amplitude after 12 cycles.
"""

import math

import numpy as np
from _m2_02 import from_rest, omega_d

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W0 = 2 * math.pi
QS = [2, 5, 20, 100]
assert round(math.exp(-W0 / 100 * 12 / 2), 2) == 0.69

ALT = ("Four graphs of displacement against time over 12 periods, for quality factors 2, 5, 20 and 100. For Q equal "
       "to 2 the motion swings once or twice and stops. For Q equal to 5 it dies in about five swings. For Q equal "
       "to 20 the swings shrink slowly, and for Q equal to 100 they hardly shrink in 12 periods.")


@figure("m2-02-q-family", size=(FULL, 2.9), panels=4, cols=2, share=True, alt=ALT)
def q_family(*cs):
    for c, q in zip(cs, QS, strict=True):
        g = W0 / q
        amp = W0 / omega_d(W0, g)        # 1/cos(phi) = omega0/omega_d
        f = ph.Frame(c, (0, 12), (-1.2, 1.2), box=(0, -0.65, 4.0, 0.65))
        f.axes(r"t/T_0", r"x/x_0", xticks=[0, 4, 8, 12], yticks=[-1, 0, 1], xat=0, over=0.15)
        f.curve(lambda s, g=g, amp=amp: amp * math.exp(-g * s / 2), color="muted", width=style.VECTOR,
                dash="dashed")
        f.curve(lambda s, g=g, amp=amp: -amp * math.exp(-g * s / 2), color="muted", width=style.VECTOR,
                dash="dashed")
        t = np.linspace(0, 12, 2400)
        f.curve((t, from_rest(t, W0, g)), color="accent", width=style.VECTOR)
        c.caption = f"$Q = {q}$"
