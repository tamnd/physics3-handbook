"""F1, Chapter 9, fig:pwl-slope-band. The 95 % band of the line fitted to the five mammals of fig:pwl-lsq, drawn as the
difference in log10 P from the fitted line, against the mass. The band is narrowest at the mean of the logarithms of
the five masses and grows away from it; the blue whale of Chapter 8, 136 t, is far outside the data.
"""

import math

from phb.figlib import WIDE, figure, tint

from _f1_01 import Frame, log_ticks
from _f1_09 import F_RES, FIVE, WHALE, band, lg

XR, YR = (1e-3, 3e6), (-0.25, 0.25)
assert math.isclose(band(lg(WHALE)), 0.16, abs_tol=5e-3)


ALT = ("A graph of the difference from the fitted line, from minus 0.25 to 0.25 up, against the mass m in kilograms "
       "on a log axis from 0.001 to a million across. A shaded band in the accent is about 0.05 wide on each side of "
       "zero between 0.1 and 10 kg and widens to both sides, like the inside of two curves that open away from the "
       "middle. Five black dots lie inside the band between 0.02 and 350 kg. A dotted vertical line at 136 000 kg is "
       "marked blue whale; there the band reaches about 0.16 on each side.")


@figure("f1-09-slope-band", size=(WIDE, 2.7), alt=ALT)
def slope_band(c):
    f = Frame(c, XR, YR, (0, 0, 3.6, 2.3), logx=True)
    xt, xl = log_ticks(-3, 6)
    f.axes(xlabel=r"$m$ (kg)", ylabel="difference from the line", xticks=xt[::3], yticks=[-0.2, -0.1, 0, 0.1, 0.2],
           xticklabels=xl[::3], yticklabels=["$-0.2$", "$-0.1$", "0", "0.1", "0.2"])
    xs = [-3 + 9.477 * i / 120 for i in range(121)]
    up = [f(10**x, min(band(x), 0.25)) for x in xs]
    dn = [f(10**x, max(-band(x), -0.25)) for x in reversed(xs)]
    c.polygon(up + dn, fill=tint("accent", 0.8), color="accent", width=0.6)
    f.hline(0, color="accent", width=0.8)
    f.vline(WHALE, color="ink", width=0.7, dash="dotted")
    c.text(f(WHALE, -0.2), "blue whale", pos="left", gap=5)
    for (name, m, p), d in zip(FIVE, F_RES):
        f.mark(m, d, r=2.0)
