"""F4, Chapter 7, fig:sep-mix (still of interactive/sep-modes). A profile as a sum of three modes on the aluminium rod.

The weights 20, 0, 8, 0 and 5 K for the modes 1 to 5, tau1 = 93.145 s. (a) The start (dashed) and the profile after
5 s (accent), 20 s and 60 s, against x in cm. (b) The weights after 5 s: 18.955 (shown 18.95), 4.935 and 1.307 K
(asserted), as bars, with the start weights as dashed outlines. After 60 s mode 3 keeps 0.30 % (below a half per cent)
and mode 1 keeps 52.5 % (asserted). The moving figure starts at the same weights and t = 5 s.
"""

import math

import numpy as np
from _f4_07 import L_AL, TAU1, fixed

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W = [20.0, 0.0, 8.0, 0.0, 5.0]
X = np.linspace(0, L_AL, 1201)
AT5 = [w * math.exp(-n * n * 5 / TAU1) for n, w in enumerate(W, 1)]
assert [round(v, 3) for v in AT5] == [18.955, 0.0, 4.935, 0.0, 1.307]
assert math.exp(-9 * 60 / TAU1) < 0.005 and math.exp(-60 / TAU1) > 0.5
assert math.exp(-25 * 5 / TAU1) > 0.25 > math.exp(-25 * 5.6 / TAU1)
PROF = {t: fixed(X, t, W) for t in (0, 5, 20, 60)}
assert 20 < float(PROF[0].max()) < 21.5

ALT = ("(a) Temperature along a rod 30 centimetres long, zero at both ends. The start (dashed) is a bumpy arch with "
       "a highest point near 21 degrees. After 5 seconds (highlighted) the bumps are smaller, after 20 seconds the "
       "profile is a smooth arch with a slight flat top, and after 60 seconds it is a lower smooth arch. (b) Bars for "
       "the modes 1 to 5 after 5 seconds: 18.95, 0, 4.93, 0 and 1.31 kelvin, each inside a dashed outline of the start "
       "weight, 20, 8 and 5 kelvin.")


@figure("f4-07-mix", size=(FULL, 1.9), panels=2, ratios=(2.2, 1.6), share=False, alt=ALT)
def mix(a, b):
    f = ph.Frame(a, (0, 30), (0, 25), box=(0, 0, 2.2, 1.45))
    f.axes("x", "T", "cm", "^\\circ C", xticks=[0, 10, 20, 30], yticks=[0, 10, 20], grid=False)
    xc = 100 * X
    f.curve((xc, PROF[0]), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((xc, PROF[5]), color="accent", width=style.CURVE)
    f.curve((xc, PROF[20]), color="ink", width=style.VECTOR)
    f.curve((xc, PROF[60]), color="ink", width=style.VECTOR)
    a.label(f(11, float(PROF[20][440])), "20\\,\\mathrm{s}", pos="below", size="small", gap=5)
    a.label(f(15, float(PROF[60][600])), "60\\,\\mathrm{s}", pos="below", size="small", gap=2)
    a.caption = "the profile"

    g = ph.Frame(b, (0.4, 5.6), (0, 24), box=(0, 0, 1.6, 1.45))
    g.axes("n", "b_n", "", "K", xticks=[1, 2, 3, 4, 5], yticks=[0, 10, 20], grid=False)
    for n, (w, v) in enumerate(zip(W, AT5), 1):
        if w == 0:
            continue
        b.polygon([g(n - 0.3, 0), g(n + 0.3, 0), g(n + 0.3, v), g(n - 0.3, v)], fill="accent", color="accent",
                  width=style.CTRL)
        b.path([g(n - 0.3, 0), g(n - 0.3, w), g(n + 0.3, w), g(n + 0.3, 0)], color="ink", width=style.CTRL,
               dash="dashed")
        b.label(g(n, w), f"{v:.2f}", pos="above", size="small", gap=3)
    b.caption = "the weights after 5 s"
