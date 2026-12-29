"""B2, Chapter 5, fig:bld-ex-wall, exr:bld-hollow-wall. The two walls of the exercise in section, to scale (one unit
of the drawing is 100 mm): hollow clay brick of 220 mm and blocks of autoclaved aerated concrete of 200 mm, each with
15 mm of cement plaster on both sides, the street on the left and the room on the right. The holes and the pores are
drawn to suggest the material, not to scale. The asserts check the U-values of the solution, 1.60 and 0.66
W/(m^2 K) (ELEMENTS of _b2_05.py)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _b2_05 import ELEMENTS  # noqa: E402

from phb.figlib import figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

U = {name: 1 / r for name, _, r in ELEMENTS}
assert round(U["hollow brick 220"], 2) == 1.60 and round(U["aerated concrete 200"], 2) == 0.66
H = 2.4
P = 0.15

ALT = ("Two vertical wall sections side by side, drawn to scale. The left one, hollow brick 220 mm, shows a core "
       "with rows of rectangular holes between two thin layers of plaster, 250 mm in all. The right one, aerated "
       "concrete 200 mm, shows a core dotted with small pores between two layers of plaster, 230 mm in all. Each "
       "wall has the word street on its left and room on its right.")


def section(c, x, core, name, total, kind):
    for x0, x1 in ((x, x + P), (x + P + core, x + 2 * P + core)):
        c.region([(x0, 0), (x1, 0), (x1, H), (x0, H)], color="muted", k=0.6, edge="ink", width=0.4)
    c.region([(x + P, 0), (x + P + core, 0), (x + P + core, H), (x + P, H)],
             color="series2" if kind == "hollow" else "series3", k=0.7, edge="ink", width=0.4)
    if kind == "hollow":
        for i in range(4):
            for j in range(6):
                x0, y0 = x + P + 0.18 + i * 0.5, 0.12 + j * 0.38
                c.path([(x0, y0), (x0 + 0.32, y0), (x0 + 0.32, y0 + 0.26), (x0, y0 + 0.26)], closed=True,
                       fill="white", color="ink", width=0.3)
    else:
        for i in range(9):
            for j in range(11):
                cx = x + P + 0.12 + i * 0.22 + (0.11 if j % 2 else 0)
                if cx < x + P + core - 0.08:
                    c.circle((cx, 0.12 + j * 0.215), 0.035, color="muted", width=0.3)
    c.text((x + P + core / 2, H), name, pos="above", gap=4)
    c.text((x, H / 2), "street", pos="left")
    c.text((x + 2 * P + core, H / 2), "room", pos="right")
    ph.dimension(c, (x, 0), (x + 2 * P + core, 0), total, offset=-0.35)


@figure("b2-05-ex-wall", size=(4.39, 2.3), aspect="equal", alt=ALT)
def ex_wall(c):
    section(c, 0.0, 2.2, "hollow brick 220", r"250\,\mathrm{mm}", "hollow")
    section(c, 4.6, 2.0, "aerated concrete 200", r"230\,\mathrm{mm}", "aac")
    c.arrow((2.95, 2.95), (2.4, 2.2), color="ink", width=style.CTRL)
    c.text((2.95, 2.95), "plaster 15", pos="above right", gap=2)
