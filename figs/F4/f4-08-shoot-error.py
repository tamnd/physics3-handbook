"""F4, Chapter 8, fig:stl-shoot-error. The error of lambda_1 L found by shooting, against the number of steps.

The size of the error of lambda_1 L for the plain chain, against N = 10, 20, 40, 80, 160 steps, on logarithmic
scales: Runge-Kutta of order four (accent), 5.7e-5 to 1.6e-9, falling by about 14 per doubling, and the Euler step
(dashed), 0.169 to 0.012, falling by about 2 per doubling (asserted in _f4_08b and here).
"""

import math

import numpy as np
from _f4_08b import ERR_EULER, ERR_RK4, NS

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

LX = [math.log2(n) for n in NS]
LR = [math.log10(abs(e)) for e in ERR_RK4]
LE = [math.log10(abs(e)) for e in ERR_EULER]
DROP_RK4 = [ERR_RK4[i] / ERR_RK4[i + 1] for i in range(4)]
DROP_EULER = [ERR_EULER[i] / ERR_EULER[i + 1] for i in range(4)]
assert all(13 < d < 15 for d in DROP_RK4) and all(1.8 < d < 2.0 for d in DROP_EULER)

ALT = ("Two lines of dots on logarithmic scales, the error against the number of steps from 10 to 160. The dashed "
       "line for the Euler step starts near 0.2 and falls gently to about 0.01. The highlighted line for "
       "Runge-Kutta starts near 0.0001 and falls steeply to about 0.000000002.")


@figure("f4-08-shoot-error", size=(WIDE, 1.9), alt=ALT)
def shoot_error(c):
    f = ph.Frame(c, (LX[0] - 0.2, LX[-1] + 0.3), (-9.5, 0.3), box=(0, 0, 3.4, 1.6))
    f.axes("N", "|\\Delta(\\lambda_1 L)|", "", "", xticks=LX, xticklabels=[str(n) for n in NS],
           yticks=[-9, -6, -3, 0], yticklabels=["10^{-9}", "10^{-6}", "10^{-3}", "1"], grid=True)
    f.curve((np.array(LX), np.array(LE)), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((np.array(LX), np.array(LR)), color="accent", width=style.CURVE)
    for x, ye, yr in zip(LX, LE, LR):
        f.point(x, ye, r=1.6)
        f.point(x, yr, r=1.6)
    c.text(f(LX[1], LE[1]), "Euler", pos="above right")
    c.text(f(LX[1], LR[1]), "Runge-Kutta", pos="above right")
