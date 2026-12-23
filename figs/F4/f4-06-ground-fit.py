"""F4, Chapter 6, fig:pde-ground-fit. The two tests of the thermal wave on the five depths of Lincoln 11 SW.

From the fits of _f4_06 to the 8778 hours of data/F4/uscrn-soil. (a) The swing A on a log scale against the depth
z from 0 to 1.1 m, with the least-squares line ln A = ln A0 - z/d, d = 4.1778 m and A0 = 11.335 K (asserted); the
points miss the line by at most 0.035 in ln A (asserted). (b) The peak day against z, with the line of slope
13.629 d/m from day 207.22, so d = P/(2 pi slope) = 4.2653 m (asserted); the points miss it by at most 2.3 d.
"""

import math

import numpy as np
from _f4_06 import D_AMP, D_LAG, DAY0, FITS, LNA0, SLOPE_A, SLOPE_P, Z_SOIL

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Z = np.array(Z_SOIL)
LNA = np.log([f[1] for f in FITS])
PEAK = np.array([f[2] for f in FITS])
assert round(math.exp(LNA0), 3) == 11.335 and round(DAY0, 2) == 207.22
assert round(float(np.abs(LNA - (LNA0 + SLOPE_A * Z)).max()), 3) == 0.035
assert round(float(np.abs(PEAK - (DAY0 + SLOPE_P * Z)).max()), 1) == 2.3
assert round(D_AMP, 2) == 4.18 and round(D_LAG, 2) == 4.27
YT = [8, 9, 10, 11, 12]
ZL = np.array([0.0, 1.1])

ALT = ("(a) The swing in kelvin on a logarithmic scale from 8 to 12 against the depth from 0 to 1.1 metres: five dots "
       "fall from about 11.6 at 5 centimetres to 9.0 at 1 metre, close to a straight falling line. (b) The day of "
       "the peak against the depth: five dots rise from about day 206 at 5 centimetres to day 220 at 1 metre, close "
       "to a straight rising line.")


@figure("f4-06-ground-fit", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def ground_fit(a, b):
    f = ph.Frame(a, (0, 1.1), (math.log(8), math.log(12.5)), box=(0, 0, 2.0, 1.5))
    f.axes("z", "A", "m", "K", xticks=[0, 0.5, 1.0], yticks=[math.log(v) for v in YT],
           yticklabels=[str(v) for v in YT], grid=False)
    f.curve((ZL, LNA0 + SLOPE_A * ZL), color="accent", width=style.VECTOR)
    for z, y in zip(Z, LNA):
        f.point(z, y, r=2.0)
    a.label(f(0.55, LNA0 + SLOPE_A * 0.55), "d = 4.18\\,\\mathrm{m}", pos="above right", size="small", gap=5,
            color="accent")
    a.caption = "the swing"

    g = ph.Frame(b, (0, 1.1), (200, 225), box=(0, 0, 2.0, 1.5))
    g.axes("z", "t_\\mathrm{p}", "m", "d", xticks=[0, 0.5, 1.0], yticks=[200, 210, 220], grid=False)
    g.curve((ZL, DAY0 + SLOPE_P * ZL), color="accent", width=style.VECTOR)
    for z, y in zip(Z, PEAK):
        g.point(z, y, r=2.0)
    b.label(g(0.55, DAY0 + SLOPE_P * 0.55), "d = 4.27\\,\\mathrm{m}", pos="below right", size="small", gap=5,
            color="accent")
    b.caption = "the lag"
