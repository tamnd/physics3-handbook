"""M2, Chapter 3, fig:rsn-lag. The phase lag of the steady motion behind the drive.

tan(delta) = (u/Q)/(1 - u^2) with u = omega/omega0 (@eq:rsn-lag), delta from 0 to 180 degrees, for Q = 1, 2, 5, 10
and 30. Every curve passes 90 degrees at omega0; the higher Q, the sharper the step. The dots mark 45 and 135 degrees
at the half-power frequencies of Q = 5, 0.905 and 1.105 omega0 (Section 3.4).
"""

import math

import numpy as np
from _m2_03 import QS, half_power, lag

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

U = np.concatenate([np.linspace(0.0, 0.9, 200), np.linspace(0.9, 1.1, 800), np.linspace(1.1, 3.0, 300)])

ALT = ("A graph of the phase lag in degrees, from 0 to 180, against the drive frequency over the natural frequency "
       "from 0 to 3, for quality factors 1, 2, 5, 10 and 30. All curves start at 0 and end near 180, and all pass "
       "90 degrees at the natural frequency. For Q equal to 1 the change is gradual; for Q equal to 30 it is "
       "almost a step at 1. Two dots on the curve for Q equal to 5 mark 45 degrees at 0.905 and 135 degrees at "
       "1.105.")


@figure("m2-03-lag", size=(FULL, 2.6), alt=ALT)
def lag_plot(c):
    f = ph.Frame(c, (0, 3), (0, 180), box=(0, 0, 8.4, 3.0))
    f.axes(r"\omega/\omega_0", r"\delta", yunit="", xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3], yticks=[0, 45, 90, 135, 180],
           yticklabels=[r"0^\circ", r"45^\circ", r"90^\circ", r"135^\circ", r"180^\circ"], over=0.2)
    for i, q in enumerate(QS):
        col = f"series{i + 1}"
        f.curve((U, np.degrees(lag(U, q))), color=col, width=style.VECTOR if q != 5 else style.CURVE)
    for i, q in enumerate(QS):                       # a legend in the empty lower right corner
        yl = 85 - 16 * (len(QS) - 1 - i)
        col = f"series{i + 1}"
        c.segment(f(2.2, yl), f(2.38, yl), color=col, width=style.VECTOR if q != 5 else style.CURVE)
        c.label(f(2.38, yl), rf"Q = {q}", pos="right", color=col, gap=3)
    for u, d in zip(half_power(5), (45, 135), strict=True):
        assert abs(math.degrees(float(lag(u, 5))) - d) < 1e-9
        f.point(u, d, color="series3", r=2.0)
