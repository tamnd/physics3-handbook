"""F3, Chapter 3, fig:itg-maxwell. The speed distribution of nitrogen at 300 K.

m = 28.0134 m_u, k_B = 1.380649e-23 J/K, T = 300 K. The speeds of ex:itg-nitrogen are v_p = 422.0, the mean 476.2 and
v_rms = 516.8 m/s (asserted). The area under f from 0 to 2000 m/s is 1 to 1e-6 (asserted). f is drawn in units of
1e-3 s/m.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

KB, MU, T = 1.380649e-23, 1.66053906892e-27, 300.0
M = 28.0134 * MU
A = M / (2 * KB * T)
VP = 1 / math.sqrt(A)
VM = 2 / math.sqrt(math.pi) * VP
VR = math.sqrt(1.5) * VP
assert abs(VP - 422.0) < 0.05 and abs(VM - 476.2) < 0.05 and abs(VR - 516.8) < 0.05


def f(v):
    return 4 * math.pi * v * v * (A / math.pi) ** 1.5 * np.exp(-A * v * v)


v = np.linspace(0, 2000, 200001)
assert abs(np.trapezoid(f(v), v) - 1) < 1e-6

ALT = ("A graph of the speed distribution f, in units of 0.001 seconds per metre, against the speed v in metres per "
       "second, from 0 to 1500. The curve starts at zero, rises to a peak of about 2 at 422 metres per second, and "
       "falls with a long tail to the right, near zero by 1200. Three dashed lines mark the most likely speed v p at "
       "the peak, the mean speed v bar a little to the right of it, and the root mean square speed v rms further "
       "right.")


@figure("f3-03-maxwell", size=(WIDE, 2.3), alt=ALT)
def maxwell(c):
    g = ph.Frame(c, (0, 1500), (0, 2.4), box=(0, 0, 3.0, 1.6))
    g.axes("v", "f", "m/s", "10^{-3}\\,s/m", xticks=[0, 500, 1000, 1500], yticks=[0, 1, 2], grid=False)
    g.curve(lambda s: 1e3 * f(s), 0, 1500)
    for s, name, pos in ((VP, "v_\\mathrm{p}", "above left"), (VM, "\\bar{v}", "above"),
                         (VR, "v_\\mathrm{rms}", "above right")):
        y = 1e3 * f(s)
        c.segment(g(s, 0), g(s, y), color="ink", width=style.CTRL, dash="dashed")
        c.label(g(s, y) + (0, 0.02), name, pos=pos)
