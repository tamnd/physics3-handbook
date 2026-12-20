"""M2, Chapter 3, fig:rsn-power. The mean power that the drive gives, against the drive frequency.

<P>/P_max = (u/Q)^2/((1 - u^2)^2 + (u/Q)^2) (@eq:rsn-power), for Q = 5, with u = omega/omega0. The peak is exactly at
omega0. Half the peak power is reached at u = sqrt(1 + 1/4Q^2) -+ 1/2Q = 0.905 and 1.105 (@eq:rsn-half-power), and
the full width between them is exactly gamma = omega0/Q = 0.2 omega0 (@eq:rsn-width). At these two points the lag is
45 and 135 degrees. The simulation `driven` finds the same points to 2e-8.
"""

import numpy as np
from _m2_03 import half_power, power

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Q = 5.0
U = np.linspace(0.5, 1.5, 801)
W1, W2 = half_power(Q)
assert abs((W2 - W1) - 1 / Q) < 1e-12 and round(W1, 3) == 0.905 and round(W2, 3) == 1.105

ALT = ("A graph of the mean power, divided by its peak value, against the drive frequency over the natural "
       "frequency from 0.5 to 1.5, for Q equal to 5. The curve is a peak at exactly 1. A dashed line at one half "
       "cuts it at 0.905 and 1.105, and a double arrow between these points is labelled with the width gamma, "
       "equal to omega zero over Q. The lag is 45 degrees at the left point and 135 degrees at the right.")


@figure("m2-03-power", size=(FULL, 2.5), alt=ALT)
def power_plot(c):
    f = ph.Frame(c, (0.5, 1.5), (0, 1.1), box=(0, 0, 8.0, 3.0))
    f.axes(r"\omega/\omega_0", r"\langle P\rangle/P_\mathrm{max}", xticks=[0.5, 0.75, 1, 1.25, 1.5],
           yticks=[0, 0.5, 1], over=0.2)
    c.segment(f(0.5, 0.5), f(1.5, 0.5), color="muted", width=style.CTRL, dash="dashed")
    f.curve((U, power(U, Q)), color="accent")
    for w, d, pos in ((W1, r"45^\circ", "left"), (W2, r"135^\circ", "right")):
        f.point(w, 0.5, r=2.0)
        c.segment(f(w, 0), f(w, 0.5), color="muted", width=style.CONSTR, dash="dotted")
        c.label(f(w, 0.5), rf"\delta = {d}", pos="above " + pos)
    c.arrow(f(W1, 0.36), f(W2, 0.36), color="ink", width=style.VECTOR, both=True)
    c.label(f(1.0, 0.36), r"\Delta\omega = \gamma = \omega_0/Q", pos="below")
