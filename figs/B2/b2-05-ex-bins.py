"""B2, Chapter 5, fig:bld-ex-bins, exr:bld-three-bins. A model season of three bins, 600 hours at 25 °C, 400 at
30 °C and 100 at 35 °C (left), and at the same temperatures the load of eq:bld-load and the full capacity of the
Daikin FTKF12A, 3.85, 3.68 and 3.52 kW (right; refs/daikin2024, p. 19, through _b2_05.py). The asserts check the
answer of the exercise, 1995 kWh of heat, 527 kWh of electricity and a CSPF of 3.78."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_05 import COOL, cspf, load  # noqa: E402

from phb.figlib import figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

BINS = {25: 600, 30: 400, 35: 100}
CAP = {r[0]: r[1] for r in COOL}
_h, _e, _c = cspf(BINS)
assert (round(_h), round(_e), round(_c, 2)) == (1995, 527, 3.78)

ALT = ("Two small graphs. Left: bars of hours against the outdoor temperature, 600 hours at 25 °C, 400 at 30 °C "
       "and 100 at 35 °C. Right: power in kilowatts against the same temperatures. A dashed straight line, the "
       "load, rises from zero at 20 °C to 3.52 kW at 35 °C. Three dots joined by a line, the full capacity, lie "
       "above it, falling from 3.85 kW at 25 °C to 3.52 kW at 35 °C, where they meet the load.")


@figure("b2-05-ex-bins", size=(4.17, 2.2), aspect="auto", alt=ALT)
def ex_bins(c):
    f = ph.Frame(c, (22, 38), (0, 700), box=(0, 0, 3.5, 3))
    f.axes("t", "n", "°C", "h", xticks=[25, 30, 35], yticks=[0, 200, 400, 600], grid=False, over=0.25)
    for t, n in BINS.items():
        c.region([f(t - 1.2, 0), f(t + 1.2, 0), f(t + 1.2, n), f(t - 1.2, n)], color="series1", k=0.55,
                 edge="series1", width=0.4)
    g = ph.Frame(c, (20, 38), (0, 4.5), box=(5.6, 0, 9.6, 3))
    g.axes("t", "P", "°C", "kW", xticks=[20, 25, 30, 35], yticks=[0, 1, 2, 3, 4], grid=False, over=0.25)
    c.path([g(20, 0), g(37, load(37))], color="ink", width=style.VECTOR, dash="dashed")
    c.path([g(t, CAP[t]) for t in BINS], color="series1", width=style.CURVE)
    for t in BINS:
        g.point(t, CAP[t], color="series1", r=2.0)
    c.text(g(29, 1.95), "load", pos="below right")
    c.text(g(24.5, 3.9), "capacity", pos="above right")
