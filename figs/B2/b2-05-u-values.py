"""B2, Chapter 5, fig:bld-u-values, Section 3. The U-values of tbl:bld-u-values as bars (ELEMENTS of _b2_05.py, by
eq:bld-u with the conductivities of QCVN 09:2017, refs/bxd2017, and the surface resistances of refs/iso1996). The
dashed lines are the limits of QCVN 09:2017, 2.1.2, for walls, U <= 1/0.56 = 1.79, and for flat roofs, U <= 1.00
W/(m^2 K) (refs/bxd2017, p. 10)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_05 import ELEMENTS, U_ROOF, U_WALL  # noqa: E402

from phb.figlib import figure, style  # noqa: E402

COLOR = {"wall": "series1", "window": "series2", "roof": "series3"}
N = len(ELEMENTS)
assert N == 9 and [k for _, k, _ in ELEMENTS].count("wall") == 5

ALT = ("A horizontal bar chart of U-values in W per square metre and kelvin, from 0 to 6, for nine elements. Walls: "
       "solid brick 105, 3.01; solid brick 220, 2.11; hollow brick 220, 1.60; aerated concrete 200, 0.66; brick 220 "
       "with foam 50, 0.58. Windows: one pane, 5.63; two panes, 2.86. Roofs: concrete 100, 3.44; with foam 50, "
       "0.65. A dashed line at 1.79 crosses the wall bars and one at 1.00 crosses the roof bars.")


@figure("b2-05-u-values", size=(4.55, 3.0), aspect="auto", alt=ALT)
def u_values(c):
    c.path([(0, -0.6), (6.3, -0.6)], color="ink", width=style.AXIS, arrow="->")
    for x in range(7):
        c.tick((x, -0.6), (0, 1))
        c.label((x, -0.6), str(x), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((6.3, -0.6), r"U\ (\mathrm{W\,m^{-2}\,K^{-1}})", pos="above left", gap=3)
    c.segment((0, -0.6), (0, N - 0.4), color="ink", width=style.AXIS)
    for i, (name, kind, r) in enumerate(ELEMENTS):
        y, u = N - 1 - i, 1 / r
        c.region([(0, y - 0.32), (u, y - 0.32), (u, y + 0.32), (0, y + 0.32)], color=COLOR[kind], k=0.55,
                 edge=COLOR[kind], width=0.4)
        c.text((-0.08, y), name, pos="left")
        # a number that would cross the dashed limit stands just right of it
        lim = {"wall": U_WALL, "roof": U_ROOF}.get(kind)
        c.label((lim if lim and u < lim < u + 0.5 else u, y), f"{u:.2f}", pos="right", gap=2)
    walls = [N - 1 - i for i, e in enumerate(ELEMENTS) if e[1] == "wall"]
    roofs = [N - 1 - i for i, e in enumerate(ELEMENTS) if e[1] == "roof"]
    c.segment((U_WALL, min(walls) - 0.45), (U_WALL, max(walls) + 0.45), color="series5", width=style.VECTOR,
              dash="dashed")
    c.segment((U_ROOF, min(roofs) - 0.45), (U_ROOF, max(roofs) + 0.45), color="series5", width=style.VECTOR,
              dash="dashed")
    c.text((3.7, N - 1.9), "dashed: limits of QCVN 09", pos="right", color="series5")
