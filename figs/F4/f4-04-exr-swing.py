"""F4, Chapter 4, fig:dlt-exr-swing. A swing kicked once in every period.

The swing of exr:dlt-swing-kicks: m = 25 kg, T = 3.0 s, Q = 30, kicks of 2.0 N s once in every period. The first
kick gives A1 = J/(m omega_0) = 3.82 cm, and after n kicks the amplitude is A1 (1 - e^(-n gamma T))/(1 - e^(-gamma T)),
with gamma T = pi/Q = 0.10472. The dots (accent) are A_n for n = 1 to 40; the dashed line is the limit 38.4 cm, and
the swing passes 90 % of it at the 22nd kick (all asserted).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

M, T, Q, J = 25.0, 3.0, 30.0, 2.0
W0 = 2 * math.pi / T
GT = W0 / (2 * Q) * T
A1 = J / (M * W0) * 100
LIM = A1 / (1 - math.exp(-GT))
N = np.arange(1, 41)
AN = A1 * (1 - np.exp(-N * GT)) / (1 - math.exp(-GT))
assert round(A1, 2) == 3.82 and round(GT, 5) == 0.10472 and round(LIM, 1) == 38.4
assert int(N[np.argmax(AN >= 0.9 * LIM)]) == 22

ALT = ("Forty dots against the number of the kick, rising from about 4 centimetres at the first kick, fast at first "
       "and then more slowly, towards a dashed line at 38.4 centimetres; by the 40th kick they are close to it.")


@figure("f4-04-exr-swing", size=(WIDE, 1.8), alt=ALT)
def exr_swing(c):
    f = ph.Frame(c, (0, 41), (0, 42), box=(0, 0, 3.6, 1.6))
    f.axes("n", "A_n", yunit="cm", xticks=[0, 10, 20, 30, 40], yticks=[0, 10, 20, 30, 40], grid=False)
    c.path([f(0, LIM), f(41, LIM)], color="ink", width=style.CTRL, dash="dashed")
    for n, a in zip(N, AN, strict=True):
        f.point(float(n), float(a), r=1.6, hollow=False, color="accent")
    c.label(f(10, LIM), "38.4\\ \\mathrm{cm}", pos="above", size="small")
