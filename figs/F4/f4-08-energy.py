"""F4, Chapter 8, fig:stl-energy. How the tilt of the chain shares out among its modes.

SHARE_TILT of _f4_08: z_n c_n^2 N_n over the energy of the tilt, 95.68, 3.45, 0.57, 0.17, 0.06 % (asserted there).
(a) The shares of modes 1 to 5 as bars on a log scale from 0.01 % to 100 %. (b) The mean-square error left after N
modes, ERR_TILT, as a share of E_0, the mean square of f (accent, dots): 0.7342, 0.0556, 0.0098 %, down to 0.001 % at
N = 5 (asserted).
"""

import math

from _f4_08 import ERR_TILT, SHARE_TILT

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SH = [100 * s for s in SHARE_TILT]
ER = [100 * e for e in ERR_TILT]
assert round(ER[4], 3) == 0.001 and round(ER[0], 2) == 0.73
LG = math.log10
TICKS = [0.001, 0.01, 0.1, 1, 10, 100]
LABELS = ["0.001", "0.01", "0.1", "1", "10", "100"]

ALT = ("(a) Bars for the share of the energy in modes 1 to 5 of the tilted chain, on a logarithmic scale in per "
       "cent: 95.7, 3.45, 0.57, 0.17 and 0.06, each bar a few times shorter than the one before. (b) Dots joined "
       "by a highlighted line for the mean-square error left after N modes, in per cent of the mean square of the "
       "shape, on a logarithmic scale: 0.73 for one mode, 0.056 for two, 0.0098 for three, and about 0.001 for "
       "five.")


@figure("f4-08-energy", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def energy(a, b):
    f = ph.Frame(a, (0.3, 5.7), (LG(0.01), LG(100)), box=(0, 0, 1.8, 1.4))
    f.axes("n", "E_n/E", "", "\\%", xticks=range(1, 6), yticks=[LG(t) for t in TICKS[1:]],
           yticklabels=LABELS[1:], grid=False)
    for n, v in enumerate(SH, 1):
        a.polygon([f(n - 0.3, LG(0.01)), f(n + 0.3, LG(0.01)), f(n + 0.3, LG(v)), f(n - 0.3, LG(v))],
                  fill="accent", color="accent", width=style.CTRL)
    a.caption = "the energy"

    g = ph.Frame(b, (0.5, 5.5), (LG(0.0005), LG(2)), box=(0, 0, 1.8, 1.4))
    g.axes("N", "E_N/E_0", "", "\\%", xticks=range(1, 6), yticks=[LG(t) for t in TICKS[:4]], yticklabels=LABELS[:4],
           grid=False)
    g.curve((list(range(1, 6)), [LG(e) for e in ER]), color="accent", width=style.CURVE)
    for n, e in enumerate(ER, 1):
        g.point(n, LG(e), r=2.0)
    b.caption = "the error"
