"""F4, Chapter 7, fig:sep-opening. An aluminium rod heated from one end, with four sensors.

(a) A sketch: a pan of water at 70 C on a hob, the rod standing in it, wrapped in foam, with four sensors at 7.5, 15,
22.5 and 30 cm above the water. (b) The four readings over 30 min from quarter() of _f4_07: the lower end held at
70 C, the top insulated, the start 20 C, D = 9.79e-5 m^2/s, 400 modes. The top sensor rises by 0.5 K after 58.5 s
and comes within 1 K of 70 C after 25.8 min (asserted).
"""

import math

import numpy as np
from _f4_07 import TAUQ, T_WATER, X_SENS, quarter

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TM = np.linspace(0, 30, 721)
READ = [np.array([float(quarter(x, 60 * t)) if t > 0 else 20.0 for t in TM]) for x in X_SENS]
assert float(quarter(0.30, 58.0)) < 20.5 < float(quarter(0.30, 59.0))
assert round(TAUQ * math.log(200 / math.pi) / 60, 1) == 25.8
assert all(np.all(np.diff(r[1:]) >= -1e-9) for r in READ)
assert all(float(r[TM >= 10].min()) > 50 for r in READ)
STYLES = [("ink", "solid"), ("ink", "dashed"), ("ink", "dotted"), ("accent", "solid")]
NAMES = ["7.5", "15", "22.5", "30"]

ALT = ("(a) A sketch. A pan of water on a hob, with an upright rod standing in it. The rod is wrapped in foam above "
       "the water, and four sensors sit on it at 7.5, 15 and 22.5 centimetres above the water and at its top, 30 "
       "centimetres up. (b) Temperature in degrees Celsius against time in minutes from 0 to 30. Four curves start "
       "at 20 degrees and rise towards a thin line at 70 degrees, with a legend for the four heights. The curve for 7.5"
       " centimetres rises at once and steeply; the others rise later and more slowly, and the curve for the top "
       "(highlighted) stays flat for about a minute. After about 20 minutes all four are within a few degrees of 70.")


@figure("f4-07-opening", size=(FULL, 2.3), panels=2, ratios=(0.85, 2.0), share=False, alt=ALT)
def opening(a, b):
    a.path([(-0.2, -0.12), (2.2, -0.12)], color="ink", width=style.CURVE)
    a.region([(0.15, 0.0), (1.85, 0.0), (1.85, 0.6), (0.15, 0.6)], color="muted", k=0.7)
    a.path([(0.15, 0.85), (0.15, 0.0), (1.85, 0.0), (1.85, 0.85)], color="ink", width=style.CURVE)
    a.label((0.5, 0.3), "70\\,^\\circ\\mathrm{C}", pos="center", size="small")
    a.region([(0.82, 0.7), (1.18, 0.7), (1.18, 3.45), (0.82, 3.45)], color="muted", k=0.85)
    a.polygon([(0.95, 0.15), (1.05, 0.15), (1.05, 3.4), (0.95, 3.4)], fill="white", color="ink", width=style.VECTOR)
    for k, x in enumerate(X_SENS):
        y = 0.6 + x / 0.30 * 2.8
        a.point((1.0, y), r=1.8, color="accent" if k == 3 else "ink")
        a.path([(1.05, y), (1.45, y)], color="ink", width=style.CTRL)
        a.label((1.45, y), f"{100 * x:g}\\,\\mathrm{{cm}}", pos="right", size="small", gap=2)
    a.text((0.82, 2.3), "foam", pos="left", size="small", gap=3)
    a.caption = "the rod"

    f = ph.Frame(b, (0, 30), (15, 75), box=(0, 0, 3.0, 1.85))
    f.axes("t", "T", "min", "^\\circ C", xticks=[0, 10, 20, 30], yticks=[20, 40, 60], grid=False)
    b.path([f(0, T_WATER), f(30, T_WATER)], color="muted", width=style.CTRL)
    b.label(f(30, T_WATER), "70\\,^\\circ\\mathrm{C}", pos="below left", size="small", gap=3)
    for k, r in enumerate(READ):
        col, dash = STYLES[k]
        f.curve((TM, r), color=col, width=style.CURVE if k == 3 else style.VECTOR, dash=dash)
        y = 46 - 7 * k
        b.path([f(15, y), f(18, y)], color=col, width=style.CURVE if k == 3 else style.VECTOR, dash=dash)
        b.label(f(18, y), NAMES[k] + "\\,\\mathrm{cm}", pos="right", size="small", color=col, gap=3)
    b.caption = "the four readings"
