"""M2, Chapter 3, fig:rsn-motion. The steady motion and the drive in time, below, at and above resonance.

For Q = 5, over two periods T of the drive: the drive F/F0 = cos(omega t) (dashed) and the motion x/A =
cos(omega t - delta), each divided by its own amplitude so that the lag shows. (a) omega = 0.5 omega0: delta = 7.6
degrees, A = 1.32 F0/k. (b) omega = omega0: delta = 90 degrees, A = 5 F0/k; the velocity is in step with the drive.
(c) omega = 2 omega0: delta = 172.4 degrees, A = 0.33 F0/k; the motion is nearly opposite to the drive.
"""

import math

import numpy as np
from _m2_03 import amp, lag

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Q = 5.0
CASES = (0.5, 1.0, 2.0)
T = np.linspace(0, 2, 400)
assert [round(math.degrees(float(lag(u, Q))), 1) for u in CASES] == [7.6, 90.0, 172.4]

ALT = ("Three graphs over two periods of the drive. Each shows the drive as a dashed cosine and the motion as a "
       "solid cosine, both scaled to the same height. At half the natural frequency the two curves almost "
       "coincide, the motion 7.6 degrees behind. At the natural frequency the motion is a quarter period behind, "
       "90 degrees. At twice the natural frequency the motion is almost opposite to the drive, 172 degrees "
       "behind.")


@figure("m2-03-motion", size=(FULL, 1.9), panels=3, share=True, alt=ALT)
def motion(*cs):
    for c, u in zip(cs, CASES, strict=True):
        d = float(lag(u, Q))
        f = ph.Frame(c, (0, 2), (-1.25, 1.65), box=(0, -0.8, 2.6, 1.05))
        f.axes(r"t/T", "", xticks=[0, 1, 2], yticks=[-1, 0, 1], over=0.15)
        f.curve((T, np.cos(2 * math.pi * T)), color="muted", width=style.VECTOR, dash="dashed")
        f.curve((T, np.cos(2 * math.pi * T - d)), color="accent")
        c.label(f(0.02, 1.42), rf"\delta = {math.degrees(d):.1f}^\circ".replace(".0^", "^"), pos="right")
        c.caption = rf"$\omega = {u}\,\omega_0$, $A = {float(amp(u, Q)):.2f}\,F_0/k$"
