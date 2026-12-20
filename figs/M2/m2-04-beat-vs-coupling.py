"""M2, Chapter 4, fig:cpl-beat-vs-coupling. The exact beat period T_b = 2 pi/(omega1 (sqrt(1 + 2 eps) - 1)) of two
equal pendulums, omega1 = sqrt(g/L), against the coupling ratio eps from 0.003 to 0.3, for L = 0.5, 1 and 2 m, on
logarithmic scales. For small eps the lines have the slope -1 of T_b = T0/eps. The point is ex:cpl-pendulums:
L = 1.00 m, eps = 0.010, T_b = 202 s."""

import math

import numpy as np

from _m2_04 import pendulum_modes
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph with logarithmic scales of the beat period in seconds, from 2 to 2000, against the coupling ratio, "
       "from 0.003 to 0.3. Three nearly straight lines fall from upper left to lower right with slope minus one, "
       "for pendulum lengths of 0.5, 1 and 2 metres; the longer pendulum has the longer beat period. A dot on the "
       "1 metre line marks a coupling of 0.01 and a beat period of about 200 seconds.")


def tb(L, eps):
    w1, w2 = pendulum_modes(L, eps)
    return 2 * math.pi / (w2 - w1)


@figure("m2-04-beat-vs-coupling", size=(FULL, 2.7), alt=ALT)
def beat_vs_coupling(c):
    c.view(0, 10.6, 0, 5.4)
    lx, ly = (math.log10(0.003), math.log10(0.3)), (math.log10(2), math.log10(2000))
    f = ph.Frame(c, lx, ly, box=(1.3, 0.5, 8.4, 4.8))
    xt = [math.log10(v) for v in (0.003, 0.01, 0.03, 0.1, 0.3)]
    yt = [math.log10(v) for v in (10, 100, 1000)]
    f.axes(r"\varepsilon", r"T_\mathrm{b}", "", "s", xticks=xt, yticks=yt,
           xticklabels=["0.003", "0.01", "0.03", "0.1", "0.3"], yticklabels=["10", "100", "1000"])
    es = np.logspace(lx[0], lx[1], 200)
    for i, L in enumerate((0.5, 1.0, 2.0)):
        ys = [math.log10(tb(L, e)) for e in es]
        col = f"series{i + 1}"
        f.curve((np.log10(es), ys), color=col, dash=style.SERIES_DASH[i], width=1.0)
        lab = {0.5: "0.5", 1.0: "1", 2.0: "2"}[L]
        e0 = {0.5: 0.06, 1.0: 0.3, 2.0: 0.06}[L]
        pos = {0.5: "below left", 1.0: "right", 2.0: "above right"}[L]
        c.label(f(math.log10(e0), math.log10(tb(L, e0))), rf"L = {lab}\ \mathrm{{m}}", pos=pos, color=col)
    f.point(math.log10(0.010), math.log10(tb(1.0, 0.010)), r=2.4, color="series2")
