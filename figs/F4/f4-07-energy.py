"""F4, Chapter 7, fig:sep-energy (still of interactive/sep-pluck). The share of the energy in each mode of a pluck.

share(n, d/L) of _f4_07: sin^2(n pi d/L)/n^2 over pi^2 (d/L)(1 - d/L)/2. (a) The pluck shape at d = L/5, 2 mm high. (b)
The shares of the modes 1 to 12 in per cent: bars (accent) for d = L/5, 43.76, 28.64, 12.73, 2.73 and 0 for n = 5 and
10; dots for d = L/2, 81.06 for n = 1, 0 for even n (asserted). The moving figure starts at d = 0.2 L.
"""

import math

import numpy as np
from _f4_07 import share

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

S5 = [100 * share(n, 0.2) for n in range(1, 13)]
S2 = [100 * share(n, 0.5) for n in range(1, 13)]
assert [round(v, 2) for v in S5[:5]] == [43.76, 28.64, 12.73, 2.73, 0.0] and S5[9] < 1e-20
assert round(S2[0], 2) == 81.06 and max(S2[1::2]) < 1e-20
assert round(800 / math.pi ** 2, 2) == 81.06

ALT = ("(a) A string drawn as two straight pieces meeting at a corner 2 millimetres high, a fifth of the way along, "
       "with the place of the pluck marked d. (b) The share of the energy in per cent for the modes 1 to 12. "
       "Highlighted bars for the pluck at a fifth: 43.8 for mode 1, 28.6, 12.7 and 2.7 for modes 2 to 4, none for "
       "modes 5 and 10, and small bars for the others. Dots for a pluck at the middle: 81.1 for mode 1, 9.0 for "
       "mode 3, 3.2 for mode 5, and zero for all even modes.")


@figure("f4-07-energy", size=(FULL, 1.8), panels=2, ratios=(1.3, 2.7), share=False, alt=ALT)
def energy(a, b):
    f = ph.Frame(a, (0, 1), (-0.3, 2.6), box=(0, 0, 1.3, 1.0))
    a.path([f(0, 0), f(1, 0)], color="muted", width=style.CTRL, dash="dotted")
    a.path([f(0, 0), f(0.2, 2.0), f(1, 0)], color="accent", width=style.CURVE)
    a.point(f(0, 0), r=1.8)
    a.point(f(1, 0), r=1.8)
    a.path([f(0.2, 0), f(0.2, 2.0)], color="ink", width=style.CTRL, dash="dashed")
    a.label(f(0.2, 0), "d", pos="below", size="small", gap=2)
    a.label(f(1, 0), "L", pos="below", size="small", gap=2)
    a.label(f(0.2, 2.0), "2\\,\\mathrm{mm}", pos="right", size="small", gap=4)
    a.caption = "the pluck"

    g = ph.Frame(b, (0.3, 12.7), (0, 90), box=(0, 0, 2.7, 1.45))
    g.axes("n", "E_n/E", "", "\\%", xticks=[1, 2, 4, 6, 8, 10, 12], yticks=[0, 20, 40, 60, 80], grid=False)
    for n, v in enumerate(S5, 1):
        if v > 1e-9:
            b.polygon([g(n - 0.3, 0), g(n + 0.3, 0), g(n + 0.3, v), g(n - 0.3, v)], fill="accent", color="accent",
                      width=style.CTRL)
    for n, v in enumerate(S2, 1):
        g.point(n, v, r=2.0)
    b.label(g(1, S2[0]), "d = L/2", pos="right", size="small", gap=5)
    b.label(g(2, S5[1]), "d = L/5", pos="above right", size="small", color="accent", gap=2)
    b.caption = "the shares"
