"""F4, Chapter 11, fig:grn-overshoot. The deepest point of the corner over F0/k, against the time of the ramp.

From _f4_11, tau in units of Td = 0.87 s from 0 to 2.5. The damped corner (accent): the largest car_ramp(t, tau) on a
step of 1 ms over 6 s, over F0/k: 1.372 for tau = 0, 1.338 for 0.2 s, 1.231 for Td/2 and 1.073 for Td (asserted),
as dots. With no damper (dashed): 1 + |sin(pi tau/T0)|/(pi tau/T0), with T0 = 0.83 s, 2 at tau = 0 and 1 at T0.
"""

import math

import numpy as np

from _f4_11 import CK, F0, T0, TD, car_ramp

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TS = np.linspace(0, 6, 6001)
END = F0 / CK


def over(tau):
    return float(np.max(car_ramp(TS, tau))) / END


RS = np.linspace(0, 2.5, 126)
DAMPED = [over(r * TD) for r in RS]
FREE = [1 + abs(math.sin(math.pi * r * TD / T0)) / (math.pi * r * TD / T0) if r > 0 else 2.0 for r in RS]
MARKS = [0.0, 0.2 / TD, 0.5, 1.0]
VALS = [over(r * TD) for r in MARKS]
assert [round(v, 3) for v in VALS] == [1.372, 1.338, 1.231, 1.073]

ALT = ("The deepest point of the corner divided by its end sag, against the time over which the load comes on, in "
       "periods. The highlighted curve for the corner with its damper starts at 1.372 for a sudden load and sinks "
       "toward 1, with dots at 1.338, 1.231 and 1.073 for 0.2 seconds, half a period and a whole period. The dashed "
       "curve with no damper starts at 2, drops to 1 where the ramp is one whole period long, and rises and falls "
       "in ever smaller humps.")


@figure("f4-11-overshoot", size=(WIDE, 1.8), alt=ALT)
def overshoot(c):
    f = ph.Frame(c, (0, 2.5), (1, 2.05), box=(0, 0, 3.4, 1.6))
    f.axes("\\tau/T_\\mathrm{d}", "x_\\mathrm{max}/(F_0/k)", "", "", xticks=[0, 0.5, 1, 1.5, 2, 2.5],
           yticks=[1, 1.5, 2], grid=False)
    f.curve((RS, FREE), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((RS, DAMPED), color="accent")
    for r, v in zip(MARKS, VALS):
        f.point(r, v, color="accent", r=1.8)
    c.label(f(0, VALS[0]), "1.372", pos="above right", size="small", gap=4)
    c.label(f(1.0, VALS[3]), "1.073", pos="above", size="small", gap=6)
