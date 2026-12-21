"""E1, Chapter 6, fig:cur-onnes. The resistance of mercury vanishes near 4.2 K (Kamerlingh Onnes, 1911 and 1912).

(a) The six points of the figure of Communication 124c [kamerlinghonnes1912], read from the scan
(data/E1/onnes1911/extract/comm124c.csv): about 0.11 to 0.13 ohm above 4.22 K, and below 1e-5 ohm (drawn at 0) under
4.21 K. The line between the two groups is only a guide, as in the original. (b) The values in the text of
Communication 122b [kamerlinghonnes1911] for another thread, as a fraction of its resistance at 0 degrees C (solid
mercury, extrapolated, 39.7 ohm), on a log scale. At 3 K and 1.5 K the text gives only an upper limit, 3e-6 ohm,
drawn as a bar with a downward arrow.
"""

import math

import numpy as np

from _e1_06 import log_axis, rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

P124 = rows("onnes1911", "comm124c")
P122 = rows("onnes1911", "comm122b")
R0 = float(P122[1]["R_ohm"])
assert abs(R0 - 39.7) < 1e-9
LOW = [(float(r["T_K"]), float(r["R_ohm"]) / R0, r["kind"]) for r in P122 if float(r["T_K"]) < 10]
assert abs(LOW[0][1] - 0.0021) < 0.0001 and abs(math.log10(LOW[2][1]) + 7.12) < 0.01

ALT = ("Two graphs. The first shows the resistance of a mercury thread in ohms, from 0 to 0.15, against the "
       "temperature from 4.15 to 4.40 kelvin. Three points above 4.22 kelvin lie between 0.11 and 0.13 ohms and "
       "rise slowly with temperature. Three points below 4.21 kelvin lie at zero, with a note that they are below "
       "10 to the minus 5 ohms. A steep dashed line joins the two groups near 4.21 kelvin. The second graph shows "
       "the resistance of another thread as a fraction of its value at 0 degrees Celsius, on a log scale from 1 "
       "down to 10 to the minus 8, against the temperature from 0 to 5 kelvin: 0.002 at 4.3 kelvin, about 6 times "
       "10 to the minus 6 just above 4.2 kelvin, and below 10 to the minus 7 at 3 and 1.5 kelvin.")


@figure("e1-06-onnes", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def onnes(a, b):
    f = ph.Frame(a, (4.15, 4.40), (0, 0.15), box=(0, 0, 3.0, 2.4))
    f.axes("T", "R", "K", r"\text{Ω}", xticks=[4.2, 4.3, 4.4], yticks=[0, 0.05, 0.10, 0.15])
    pts = [(float(r["T_K"]), float(r["R_ohm"])) for r in P124]
    hi = [p for p in pts if p[1] > 0]
    lo = [p for p in pts if p[1] == 0]
    f.curve(([lo[-1][0], 4.215, hi[0][0]], [0, 0.0, hi[0][1]]), color="muted", width=style.CTRL, dash="dashed")
    f.curve(([p[0] for p in hi], [p[1] for p in hi]), color="muted", width=style.CTRL, dash="dashed")
    f.errorbars([p[0] for p in pts], [p[1] for p in pts], 0.001, xerr=0.003, color="accent", r=1.8)
    a.label(f(4.235, 0.012), r"R < 10^{-5}\ \Omega", pos="right", size="footnotesize")
    a.caption = "1912, Comm. 124c"

    g = ph.Frame(b, (0, 5), (-8, 0), box=(0, 0, 3.0, 2.4))
    for t in (1, 2, 3, 4, 5):
        b.path([g(t, -8), g(t, 0)], color="light", width=style.GRID)
    for k in range(-8, 1, 2):
        b.path([g(0, k), g(5, k)], color="light", width=style.GRID)
    b.path([g(0, -8), g(5, -8) + (0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    b.path([g(0, -8), g(0, 0) + (0, 0.25)], color="ink", width=style.AXIS, arrow="->")
    for t in range(0, 6):
        b.tick(g(t, -8), (0, 1))
        b.label(g(t, -8), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
    log_axis(b, g, "y", -8, 0, 0, every=2, minor=False)
    b.label(g(5, -8) + (0.25, 0), r"T\ (\mathrm{K})", pos="right", gap=3)
    b.label(g(0, 0) + (0, 0.25), r"R/R_{0\,^\circ\mathrm{C}}", pos="right", gap=4)
    for t, frac, kind in LOW:
        y = math.log10(frac)
        b.point(g(t, y), color="accent", r=2.0)
        if kind == "upper":
            b.path([g(t - 0.12, y), g(t + 0.12, y)], color="accent", width=style.VECTOR)
            b.arrow(g(t, y), g(t, y - 0.8), color="accent", width=style.CTRL)
    b.caption = "1911, Comm. 122b"
