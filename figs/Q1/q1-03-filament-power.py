"""Q1, Chapter 3, fig:bbr-filament-power. The electric power of the bulb against the temperature of the filament,
both on logarithmic axes, for the six settings of the simulated record of the lab. The line is the least-squares fit,
slope 4.78; the dashed and dotted lines have slopes 4 and 5 through the middle of the points.
"""

import math

from _q1_03b import LR, SLOPE

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A, B, _ = SLOPE
X = [math.log10(r["T"]) for r in LR]
Y = [math.log10(r["P"]) for r in LR]
MX, MY = sum(X) / 6, sum(Y) / 6
assert f"{B:.2f}" == "4.78"
assert f"{min(r['P'] for r in LR):.3f}" == "0.124" and f"{max(r['P'] for r in LR):.3f}" == "0.847"

TT = [1400, 1600, 1800, 2000, 2200, 2400]
PP = [0.1, 0.2, 0.5, 1.0]

ALT = ("A plot of the power of the bulb in watts, from 0.1 to 1 on a logarithmic axis, against the temperature of the "
       "filament from 1400 to 2400 K on a logarithmic axis. Six dots rise from 0.12 W at 1496 K to 0.85 W at 2232 K "
       "close to a solid line labelled slope 4.78. A dashed line labelled slope 4 and a dotted line labelled slope 5 "
       "cross the solid line in the middle of the dots; the dashed line is less steep and the dotted line is a "
       "little steeper.")


@figure("q1-03-filament-power", size=(FULL, 2.5), alt=ALT)
def filament_power(c):
    lx = (math.log10(1400), math.log10(2400))
    g = ph.Frame(c, lx, (-1.0, 0.0), box=(0, 0, 8.0, 3.4))
    g.axes("T", "P", "K", "W", xticks=[math.log10(t) for t in TT], xticklabels=[str(t) for t in TT],
           yticks=[math.log10(p) for p in PP], yticklabels=[str(p) for p in PP])
    for slope, dash, col in ((4, "dashed", "series2"), (5, "dotted", "series4")):
        g.curve(lambda u, s=slope: MY + s * (u - MX), lx[0] + 0.03, lx[1] - 0.03, color=col,
                width=style.VECTOR, dash=dash)
    g.curve(lambda u: MY + B * (u - MX), lx[0] + 0.03, lx[1] - 0.03, color="series1", width=style.VECTOR)
    for x, y in zip(X, Y):
        g.point(x, y, color="ink", r=1.9)
    c.text(g(math.log10(2300), MY + B * (math.log10(2300) - MX)), "slope 4.78", pos="right", size="footnotesize",
           color="series1")
    c.text(g(math.log10(2330), MY + 4 * (math.log10(2330) - MX)), "slope 4", pos="below right", size="footnotesize",
           color="series2")
    c.text(g(math.log10(1600), MY + 5 * (math.log10(1600) - MX)), "slope 5", pos="below right", size="footnotesize",
           color="series4")
