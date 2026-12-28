"""S15, Chapter 9, fig:trq-exr-diving-board (exr:trq-diving-board). A uniform diving board 3.0 m long, seen from the
side with its front end on the right: a bolt holds its back end A to a concrete block, it rests on a support B 1.0 m
from A, and a diver of 60 kg stands at the front end (DB_* of _s15_09c.py). No forces are drawn: the reader draws the
free-body diagram. In the drawing 1 unit is 1 m.
"""

from _s15_09b import bar, wedge
from _s15_09c import DB_AB, DB_L, DB_MD

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (DB_L, DB_AB, DB_MD) == (3.0, 1.0, 60.0)

ALT = ("A diving board seen from the side. Its back end, marked A, is bolted to a block of concrete on the ground. A "
       "triangle support, marked B, holds it up further along. The board reaches out to the right over the water, and "
       "a stick person marked 60 kg stands at its front end. Below, a double arrow marked 1.0 m runs from A to B, and "
       "a double arrow marked 3.0 m runs from A to the front end.")

YB = 0.55          # the top of the board
T = 0.08           # its thickness
YD = (-0.28, -0.6)  # the rows of the distances


@figure("s15-09-exr-diving-board", size=(4.1, 2.75), alt=ALT)
def diving_board(c):
    ph.ground(c, -0.45, DB_AB + 0.35, 0.0)
    c.polygon([(-0.3, 0.0), (0.18, 0.0), (0.18, YB - T), (-0.3, YB - T)], fill="muted!40", color="ink",
              width=style.VECTOR)
    wedge(c, (DB_AB, YB - T), w=0.3, h=YB - T)
    bar(c, -0.12, DB_L, YB, t=T)
    c.circle((0.0, YB - T / 2), 0.03, color="ink", width=style.CTRL, fill="white")
    c.label((0.0, YB), "A", pos="above", math=False, gap=3)
    c.label((DB_AB, YB), "B", pos="above", math=False, gap=3)
    for k in range(5):
        x0 = DB_AB + 0.55 + 0.45 * k
        c.path([(x0, -0.08), (x0 + 0.12, -0.03), (x0 + 0.24, -0.08), (x0 + 0.36, -0.03)], color="muted",
               width=style.CTRL)
    ph.person(c, (DB_L - 0.12, YB), h=1.45, arm=-60)
    c.label((DB_L - 0.45, YB + 1.2), r"60\,\mathrm{kg}", pos="left", gap=3)
    for x, y0 in ((0.0, -0.02), (DB_AB, -0.02), (DB_L, YB - T - 0.03)):
        c.segment((x, y0), (x, YD[1] - 0.06 if x != DB_AB else YD[0] - 0.06), dash="dashed", color="muted",
                  width=style.CONSTR)
    ph.dimension(c, (0.0, YD[0]), (DB_AB, YD[0]), r"1.0\,\mathrm{m}", offset=-0.001, ext=False)
    ph.dimension(c, (0.0, YD[1]), (DB_L, YD[1]), r"3.0\,\mathrm{m}", offset=-0.001, ext=False)
    c.view(-0.55, 3.45, -0.95, 2.1)
