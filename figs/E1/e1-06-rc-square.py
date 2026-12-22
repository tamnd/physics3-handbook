"""E1, Chapter 6, fig:cur-rc-square. A capacitor driven by a square wave, from the simulation sims/E1/rc.

The source switches between 5 V and 0 every half period; RC = 1 s. (a) T_p = 10 RC: V_C follows the source, from
0.03 V to 4.97 V. (b) T_p = 2 RC: from 1.34 V to 3.66 V. (c) T_p = 0.5 RC: from 2.19 V to 2.81 V, near the mean 2.5 V.
The dashed lines are V_max = V0/(1 + x) and V_min = V0 x/(1 + x), x = exp(-T_p/2RC) (eq:cur-rc-square).
"""

import json
import math
import os

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sims", "E1", "rc", "out")
with open(os.path.join(OUT, "summary.json"), encoding="utf-8") as fh:
    RUN = json.load(fh)
V0, TAU = RUN["v0"], RUN["tau"]
D = ph.read_table(os.path.join(OUT, "square.csv"))
WINDOW = {10: (20.0, [0, 5, 10, 15, 20]), 2: (8.0, [0, 2, 4, 6, 8]), 0.5: (6.0, [0, 2, 4, 6])}
LIMITS = {}
for s in RUN["square"]:
    x = math.exp(-s["period_over_tau"] / 2)
    vmax, vmin = V0 / (1 + x), V0 * x / (1 + x)
    assert abs(vmax - s["vmax_exact"]) < 1e-9 and abs(vmin - s["vmin_exact"]) < 1e-9
    assert abs(s["vmax"] - vmax) < 1e-6 and abs(s["vmin"] - vmin) < 1e-6
    LIMITS[s["period_over_tau"]] = (vmin, vmax)
assert [round(v, 2) for p in (10, 2, 0.5) for v in LIMITS[p]] == [0.03, 4.97, 1.34, 3.66, 2.19, 2.81]

ALT = ("Three graphs side by side of the voltage against the time, with RC equal to 1 second: from 0 to 20 seconds, "
       "0 to 8 seconds and 0 to 6 seconds. In each a thin grey line is the source, a square wave that jumps between "
       "5 volts and 0, and a solid line is the voltage of the capacitor. In the first the period is 10 RC: the "
       "capacitor charges almost to 5 volts and discharges almost to 0 in each half period. In the second the period"
       " is 2 RC: the voltage rises and falls in a saw-tooth between dashed lines at 1.34 and 3.66 volts. In the "
       "third the period is 0.5 RC: the voltage rises from 0 over a few seconds and then stays near 2.5 volts, with "
       "a small ripple between dashed lines at 2.19 and 2.81 volts.")


@figure("e1-06-rc-square", size=(FULL, 2.0), panels=3, alt=ALT)
def rc_square(a, b, c):
    for cv, p in ((a, 10), (b, 2), (c, 0.5)):
        T_END, xt = WINDOW[p]
        sel = (D["period_over_tau"] == p) & (D["t"] <= T_END + 1e-9)
        t = D["t"][sel]
        f = ph.Frame(cv, (0, T_END), (0, 5.5), box=(0, 0, 1.9, 1.5))
        f.axes("t", "V", "s", "V", xticks=xt, yticks=[0, 1, 2, 3, 4, 5], grid=False)
        # the source: a square wave, drawn with vertical jumps at each half period
        xs, ys, k = [], [], 0
        while k * p / 2 < T_END - 1e-9:
            level = V0 if k % 2 == 0 else 0
            xs += [k * p / 2, min((k + 1) * p / 2, T_END)]
            ys += [level, level]
            k += 1
        f.curve((xs, ys), color="muted", width=style.CONSTR)
        vmin, vmax = LIMITS[p]
        for v in (vmin, vmax):
            cv.path([f(0, v), f(T_END, v)], color="accent", width=style.CONSTR, dash="dashed")
        f.curve((t, D["vc"][sel]), color="accent")
        cv.caption = rf"$T_\mathrm{{p}} = {p:g}\,RC$"
