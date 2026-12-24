"""T1, Chapter 13, fig:rgs-exr-krypton. The vapour pressure of argon in reduced units, on a logarithmic axis.

coexistence.csv of data/T1/nist-webbook-real-gases [@lemmon2026], up to the critical point (1, 1). Asserted: the two
readings of exr:rgs-krypton, 0.119 at T_r = 0.716 and 0.406 at 0.859, by interpolation in the logarithm.
"""

import math

from _t1_13 import CRIT, NIST, rows

from phb.figlib import figure, style
from phb.figlib import physics as ph

D = [(r["T_K"] / CRIT["Ar"]["Tc_K"], r["p_MPa"] / CRIT["Ar"]["pc_MPa"]) for r in rows(NIST, "coexistence")
     if r["formula"] == "Ar"] + [(1.0, 1.0)]


def at(t):
    for (x, y), (u, v) in zip(D, D[1:], strict=False):
        if x <= t <= u:
            return y * (v / y) ** ((t - x) / (u - x))
    raise ValueError(t)


assert round(at(150 / 209.48), 3) == 0.119 and round(at(180 / 209.48), 3) == 0.406
TICKS = [0.02, 0.05, 0.1, 0.2, 0.5, 1]
FINE = [0.03, 0.04, 0.06, 0.07, 0.08, 0.09, 0.3, 0.4, 0.6, 0.7, 0.8, 0.9]

ALT = ("The reduced vapour pressure of argon on a logarithmic axis from 0.02 to 1 against the reduced temperature "
       "from 0.55 to 1. A smooth, slightly bent line rises from 0.013 at 0.55 through 0.1 at 0.70 and 0.27 at 0.80 "
       "to 1 at 1. A fine grid helps the reading.")


@figure("t1-13-exr-krypton", size=(4.6, 2.8), alt=ALT)
def krypton(c):
    f = ph.Frame(c, (0.55, 1.0), (math.log10(0.01), 0), box=(0, 0, 3.3, 2.2))
    lg = math.log10
    f.axes(r"T_\mathrm{r}", r"p_\mathrm{r}", "", "", xticks=[0.6, 0.7, 0.8, 0.9, 1.0],
           yticks=[lg(0.01)] + [lg(y) for y in TICKS],
           yticklabels=["0.01"] + [f"{y:g}" for y in TICKS], over=0.12)
    for y in FINE:
        c.path([f(0.55, lg(y)), f(1, lg(y))], color="light", width=style.CONSTR)
    for k in range(1, 18):
        c.path([f(0.55 + 0.025 * k, -2), f(0.55 + 0.025 * k, 0)], color="light", width=style.CONSTR)
    d = [(t, lg(p)) for t, p in D if t >= 0.55]
    f.curve(([q[0] for q in d], [q[1] for q in d]))
    f.point(1, 0, color="accent", r=2.0)
