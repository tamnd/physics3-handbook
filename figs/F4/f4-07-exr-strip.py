"""F4, Chapter 7, fig:sep-exr-strip (exr:sep-strip-closed). The centre line of a long strip 20 cm wide with its end
at 70 C and its sides at 20 C, on a log scale against the depth y from 0 to 20 cm.

The closed form u = (2 u0/pi) arctan(sin(pi x/a)/sinh(pi y/a)) with u0 = 50 K (accent), which equals the odd sine
series with e^(-n pi y/a) (asserted at y = a: 2.7494 K), and the first mode (4 u0/pi) e^(-pi y/a) (dashed), which
gives 54.41 K at y = 1 cm, above u0, and comes within 1 % of the closed form from y = 11.14 cm (asserted).
"""

import math

import numpy as np
from _f4_07b import A_PL, U0_PL

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph


def closed(y):
    return 2 * U0_PL / math.pi * np.arctan(1 / np.sinh(math.pi * y / A_PL))


def first(y):
    return 4 * U0_PL / math.pi * np.exp(-math.pi * y / A_PL)


_SER = sum(4 * U0_PL / (n * math.pi) * math.sin(n * math.pi / 2) * math.exp(-n * math.pi) for n in range(1, 400, 2))
assert abs(_SER - float(closed(A_PL))) < 1e-9 and round(float(closed(A_PL)), 4) == 2.7494
assert round(float(first(0.01)), 2) == 54.41
_lo, _hi = 0.001, 0.3
for _ in range(60):
    _mid = (_lo + _hi) / 2
    if float(first(_mid) / closed(_mid)) - 1 > 0.01:
        _lo = _mid
    else:
        _hi = _mid
assert round(100 * _mid, 2) == 11.14
LO, HI = math.log(1.0), math.log(100)
Y = np.linspace(0.0005, 0.20, 600)

ALT = ("The excess temperature on the centre line of a long strip in kelvin, on a logarithmic scale from 1 to 100, "
       "against the depth from 0 to 20 centimetres. The exact curve (highlighted) starts at 50 "
       "at the hot end and bends into a straight falling line. The dashed first mode is a straight line from 64 at "
       "the end; it lies well above the exact curve for the first few centimetres and on it beyond about 11.")


@figure("f4-07-exr-strip", size=(WIDE, 1.9), alt=ALT)
def exr_strip(c):
    f = ph.Frame(c, (0, 20), (LO, HI), box=(0, 0, 3.0, 1.6))
    f.axes("y", "u", "cm", "K", xticks=[0, 5, 10, 15, 20],
           yticks=[math.log(v) for v in (1, 10, 50)], yticklabels=["1", "10", "50"], grid=False)
    f.curve((100 * Y, np.log(first(Y))), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((100 * Y, np.log(closed(Y))), color="accent", width=style.CURVE)
    c.text(f(2.5, math.log(72.0)), "first mode", pos="right", size="small", gap=0)
    c.text(f(4, math.log(float(closed(0.04)))), "exact", pos="below left", size="small", color="accent", gap=3)
