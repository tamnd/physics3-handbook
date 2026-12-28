"""F4, Chapter 12, fig:tns-exr-scarf. The scarf joint of exr:tns-scarf.

Two boards 20 mm thick, glued along a cut that rises 1 mm in 8 mm, so that the cut runs 160 mm along the boards.
Lengths along the boards are drawn to 10 units per metre and the thickness to 20 units per metre, twice as large:
the boards are 0.4 units thick and the cut runs over 1.6 units. The joint is pulled with 12 kN at both ends.
"""

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

SX, SY, T, RISE = 10.0, 20.0, 0.020, 8.0
H, LC = SY * T, SX * T * RISE
assert (round(H, 6), round(LC, 6), round(SY / SX, 6)) == (0.4, 1.6, 2.0)

ALT = ("Two boards end to end, drawn thicker than they are, joined along a long slanted glue line that rises from "
       "the bottom of the left board to the top of the right one over 160 millimetres. Arrows of 12 kilonewtons "
       "pull the left end to the left and the right end to the right.")


@figure("f4-12-exr-scarf", size=(WIDE, 1.3), alt=ALT)
def scarf(c):
    x0, x1, y0, y1 = -1.7, 1.7, -H / 2, H / 2
    p, q = (-LC / 2, y0), (LC / 2, y1)
    c.path([(x0, y0), p, q, (x0, y1)], color="ink", width=style.CTRL, closed=True, fill=tint("ink", 0.85))
    c.path([p, (x1, y0), (x1, y1), q], color="ink", width=style.CTRL, closed=True, fill=tint("ink", 0.7))
    c.path([p, q], color="accent", width=style.CURVE)
    c.arrow((x0, 0), (x0 - 0.5, 0), color="ink", width=style.VECTOR)
    c.label((x0 - 0.5, 0), "12\\,\\mathrm{kN}", pos="above", gap=3)
    c.arrow((x1, 0), (x1 + 0.5, 0), color="ink", width=style.VECTOR)
    c.label((x1 + 0.5, 0), "12\\,\\mathrm{kN}", pos="above", gap=3)
    ph.dimension(c, p, (q[0], y0), "160\\,\\mathrm{mm}", offset=-0.2)
