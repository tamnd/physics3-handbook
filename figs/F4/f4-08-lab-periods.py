"""F4, Chapter 8, fig:stl-lab-periods. The period of the hanging chain against its length, from the sample data.

The sample periods T = frames/(30 x 20) at L = 0.30 ... 1.00 m (dots; _f4_08b, sample frame counts, not a measurement),
the fit T = C sqrt(L) with C = 1.6685 s/m^(1/2) (accent; asserted in _f4_08b), and a pendulum of the same length,
T = 2 pi sqrt(L/g) = 2.006 sqrt(L) (dashed), slower by the factor sqrt(1.4458) = 1.202 (asserted).
"""

import math

import numpy as np
from _f4_08 import G
from _f4_08b import C_FIT, LAM1, LS, T_LAB

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

C_PEND = 2 * math.pi / math.sqrt(G)
assert round(C_PEND, 3) == 2.006 and round(C_PEND / C_FIT, 3) == round(math.sqrt(LAM1), 3) == 1.202
XL = np.linspace(0.0, 1.05, 211)

ALT = ("The period in seconds against the length of the chain in metres, from 0 to 1. Five dots at 0.3, 0.45, 0.6, "
       "0.8 and 1 metre lie on a highlighted curve that rises like a square root, to 1.67 seconds at 1 metre. A "
       "dashed curve above it, for a pendulum of the same length, reaches 2.0 seconds at 1 metre.")


@figure("f4-08-lab-periods", size=(WIDE, 1.9), alt=ALT)
def lab_periods(c):
    f = ph.Frame(c, (0, 1.05), (0, 2.2), box=(0, 0, 3.4, 1.6))
    f.axes("L", "T", "\\mathrm{m}", "\\mathrm{s}", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], yticks=[0, 0.5, 1, 1.5, 2],
           grid=True)
    f.curve((XL, C_PEND * np.sqrt(XL)), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((XL, C_FIT * np.sqrt(XL)), color="accent", width=style.CURVE)
    for x, t in zip(LS, T_LAB):
        f.point(x, t, r=1.8)
    c.label(f(0.62, C_PEND * math.sqrt(0.62)), "2\\pi\\sqrt{L/g}", pos="above left", size="small", gap=3)
    c.label(f(0.9, C_FIT * math.sqrt(0.9)), "C\\sqrt{L}", pos="below right", size="small", gap=3)
