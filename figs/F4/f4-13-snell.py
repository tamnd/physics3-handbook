"""F4, Chapter 13, fig:var-snell. Snell's law from the quickest path of light, from a lamp to a pebble in a pond.

(a) To scale in metres: the lamp 1.20 m above the water, the pebble 0.80 m deep and 1.50 m along. The ray enters at
x = 1.047 m, 41.1 degrees from the upright line in the air and 29.5 degrees in the water; the straight line from the
lamp to the pebble (dashed) enters at 0.90 m.
(b) The time T(x) in ns of the path that enters at x, for x from 0.80 to 1.30 m: 9.400 ns at the best point, where
the curve is flat, and 9.450 ns, 50 ps more, on the straight line.
"""

import math

import numpy as np
from _f4_13b import A_LAMP, B_PEB, D_PEB, TH_AIR, TH_WATER, X_ENTRY, X_STRAIGHT, pond_time

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T_BEST, T_LINE = float(pond_time(X_ENTRY)), float(pond_time(X_STRAIGHT))
assert round((T_LINE - T_BEST) * 1e3) == 50
assert round(float(pond_time(0.80)), 3) == 9.537 and round(float(pond_time(1.30)), 3) == 9.568

ALT = ("(a) A lamp above a pond and a pebble on its bottom, farther along. A ray goes from the lamp in a straight "
       "line to a point on the surface and bends there toward the upright line on its way down to the pebble. The "
       "angle from the upright line is 41.1 degrees in the air and 29.5 degrees in the water. A dashed straight "
       "line from the lamp to the pebble meets the surface a little nearer the lamp. (b) A graph of the time of "
       "the path against the point where it enters the water: a curve like a shallow bowl, lowest, 9.40 "
       "nanoseconds, at 1.047 metres, and 50 picoseconds higher at 0.90 metres, the point of the straight line.")


@figure("f4-13-snell", size=(FULL, 2.5), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def snell(a, b):
    lamp, peb, entry = np.array([0.0, A_LAMP]), np.array([D_PEB, -B_PEB]), np.array([X_ENTRY, 0.0])
    a.region([(-0.25, 0), (1.85, 0), (1.85, -1.0), (-0.25, -1.0)], color="accent", k=0.9)
    a.path([(-0.25, 0), (1.85, 0)], color="muted", width=style.CTRL)
    a.path([(-0.25, -1.0), (1.85, -1.0)], color="ink", width=style.CTRL)
    a.path([lamp, peb], color="muted", width=style.CTRL, dash="dashed")
    a.path([lamp, entry, peb], color="accent", width=style.CURVE)
    a.path([(X_ENTRY, 0.75), (X_ENTRY, -0.65)], color="muted", width=style.CONSTR, dash="dashed")
    a.angle(entry, entry + (0, 1), lamp, label="\\theta_1", r=22)
    a.angle(entry, entry - (0, 1), peb, label="\\theta_2", r=22)
    a.point(lamp, r=2.6)
    a.label(lamp, "lamp", math=False, pos="left", gap=4)
    a.point(peb, r=2.4)
    a.label(peb, "pebble", math=False, pos="above right", gap=3)
    a.point((X_STRAIGHT, 0), hollow=True, r=2.0)
    a.label((0.15, 0.06), "air", math=False, pos="above", size="small")
    a.label((0.15, -0.06), "water", math=False, pos="below", size="small")
    ph.dimension(a, (-0.12, 0), (-0.12, A_LAMP), "1.20\\,\\mathrm{m}", offset=0.0)
    ph.dimension(a, (1.72, -B_PEB), (1.72, 0), "0.80\\,\\mathrm{m}", offset=0.0)
    ph.dimension(a, (0, 1.38), (D_PEB, 1.38), "1.50\\,\\mathrm{m}", offset=0.0)
    a.caption = f"$\\theta_1 = {TH_AIR:.1f}^\\circ,\\ \\theta_2 = {TH_WATER:.1f}^\\circ$"

    f = ph.Frame(b, (0.8, 1.3), (9.38, 9.58), box=(0, 0, 2.6, 2.2))
    f.axes("x", "T", "m", "ns", xticks=(0.8, X_STRAIGHT, X_ENTRY, 1.3), yticks=(9.40, 9.45, 9.50, 9.55),
           xticklabels=("0.80", "0.90", "1.047", "1.30"))
    xs = np.linspace(0.8, 1.3, 200)
    f.curve((xs, pond_time(xs)), color="accent")
    b.path(f.pts([X_STRAIGHT, X_STRAIGHT], [9.38, T_LINE]), color="muted", width=style.CTRL, dash="dashed")
    b.path(f.pts([X_ENTRY, X_ENTRY], [9.38, T_BEST]), color="muted", width=style.CTRL, dash="dashed")
    f.point(X_ENTRY, T_BEST, r=2.2)
    f.point(X_STRAIGHT, T_LINE, hollow=True, r=2.2)
    b.label(f(X_STRAIGHT + 0.03, T_LINE + 0.02), "straight line", math=False, pos="above right", gap=2, size="small")
    b.label(f(X_ENTRY, T_BEST), "Snell", math=False, pos="above", gap=4, size="small")
    b.caption = "time of the path"
    assert math.isclose(TH_AIR, math.degrees(math.atan(X_ENTRY / A_LAMP)))
