"""E2, Chapter 7, fig:nse-quadrature. Two independent white noises in 20 Hz to 20 kHz (_e2_07.white, seeds 11 and
12), scaled to 3.0 and 4.0 uV rms over a record of 0.5 s, and their sum, 5.0 uV rms within 1 % (checked below).
(a) The first 2 ms of each. (b) The rms values as the sides of a right triangle. The moving figure nse-quadrature
draws the same with the two rms values and the share of the second noise that copies the first as inputs.
"""

import math

import numpy as np
from _e2_07 import FS, white

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N = FS // 2
V1 = white(N, 11, 20, 20000, 3.0)
V2 = white(N, 12, 20, 20000, 4.0)
VS = V1 + V2
RS = math.sqrt(float(np.mean(VS * VS)))
assert abs(RS - 5.0) < 0.05
N2 = int(0.002 * FS)

ALT = ("Two drawings. The first shows three ragged noise traces over 2 milliseconds, one above the other: v 1 of 3 "
       "microvolts rms, v 2 of 4 microvolts rms, and at the bottom their sum, v 1 plus v 2, of 5 microvolts rms, "
       "which is larger than each but smaller than 7. The second is a right triangle with the short sides 3 and 4 "
       "and the long side 5, in microvolts.")


@figure("e2-07-quadrature", size=(FULL, 2.3), panels=2, ratios=(1.5, 1.0), share=False, alt=ALT)
def quadrature(a, b):
    ts = [k / FS * 1e3 for k in range(N2 + 1)]
    rows = ((V1, r"v_1", r"3\ \mu\mathrm{V}"), (V2, r"v_2", r"4\ \mu\mathrm{V}"),
            (VS, r"v_1 + v_2", r"5\ \mu\mathrm{V}"))
    for k, (v, name, rms) in enumerate(rows):
        y0 = 2 * 0.72 - k * 0.72
        f = ph.Frame(a, (0, 2), (-15, 15), box=(0, y0, 2.6, y0 + 0.6))
        a.path([f(0, 0), f(2, 0)], color="muted", width=style.CONSTR)
        f.curve((ts, list(v[:N2 + 1])), color="accent" if k == 2 else "ink", width=style.VECTOR)
        a.label(f(0, 0), name, pos="left", size="footnotesize", gap=4)
        a.label(f(2, 0), rms, pos="right", size="footnotesize", gap=4)
    a.path([(0, -0.12), (2.6, -0.12)], color="ink", width=style.AXIS)
    for t in (0, 1, 2):
        a.tick((1.3 * t, -0.12), (0, 1))
        a.label((1.3 * t, -0.12), f"{t}", pos="below", size="footnotesize", gap=2.6, tick=True)
    a.label((2.6, -0.12), r"t\;(\mathrm{ms})", pos="right", gap=3)
    a.caption = "two noises and their sum"
    s = 0.36
    p0, p1, p2 = (0, 0), (4 * s, 0), (4 * s, 3 * s)
    b.path([p0, p1, p2], color="ink", width=style.CURVE, closed=False)
    b.path([p0, p2], color="accent", width=style.CURVE)
    b.right_angle(p1, p0, p2)
    b.label(((p0[0] + p1[0]) / 2, 0), r"4", pos="below", size="footnotesize")
    b.label((p1[0], p2[1] / 2), r"3", pos="right", size="footnotesize")
    b.label(((p0[0] + p2[0]) / 2, p2[1] / 2), r"5", pos="above left", size="footnotesize", color="accent")
    b.text((2 * s, -0.42), "rms values in microvolts", pos="center", size="scriptsize")
    b.caption = "in quadrature"
