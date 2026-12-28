"""S15, Chapter 9, fig:trq-shelf (sec:trq-beams). A light bracket, a flat triangle screwed to a wall, holds a shelf;
a box on the shelf has its weight 0.15 m from the wall, and the top screw is 0.10 m above the lower end of the
bracket (_s15_09b.SH_X, SH_H; in the drawing 1 unit is 0.1 m). The screw pulls the bracket toward the wall (F_T), the
wall pushes out on the lower end (F_N), and the load pushes down (F_g). The axis mark sits at the lower end.
"""

from _s15_09b import SH_H, SH_X, axis_mark

from phb.figlib import figure
from phb.figlib import physics as ph
from phb.figlib import style

S = 10.0                       # units of the drawing per metre
XL, YS = S * SH_X, S * SH_H     # the line of the load, the height of the screw
YT = YS + 0.15                 # the top of the bracket
XB = 1.9                       # the end of the bracket arm

ALT = ("A wall seen from the side, with a shelf on a bracket. The bracket is a flat triangle: one side along the wall, "
       "one under the shelf, and a sloping side between them. A box sits on the shelf. From the box an arrow marked "
       "F sub g points down. Near the top of the bracket, at a screw in the wall, an arrow marked F sub T points "
       "toward the wall. At the lower end of the bracket, marked by a small circle with a dot, an arrow marked F sub N "
       "points away from the wall. Above the box a double arrow marked 0.15 m runs from the wall to the line of the "
       "box, and on the left of the wall a double arrow marked 0.10 m runs from the lower end up to the screw.")


@figure("s15-09-shelf", size=(3.0, 2.6), alt=ALT)
def shelf(c):
    ph.wall(c, 0.0, -0.45, YT + 1.0, side="left")
    c.polygon([(0.0, 0.0), (0.0, YT), (XB, YT)], fill="light", color="ink", width=style.VECTOR)
    c.polygon([(0.0, YT), (XB + 0.3, YT), (XB + 0.3, YT + 0.1), (0.0, YT + 0.1)], fill="white", color="ink",
              width=style.VECTOR)
    c.polygon([(XL - 0.32, YT + 0.1), (XL + 0.32, YT + 0.1), (XL + 0.32, YT + 0.55), (XL - 0.32, YT + 0.55)],
              fill="white", color="ink", width=style.VECTOR)
    c.point((0.0, YS), r=1.4)
    ph.force(c, (XL, YT + 0.32), (0.0, -1.05), r"F_g", kind="weight", pos="right")
    ph.force(c, (0.75, YS), (-0.72, 0.0), r"F_T", kind="tension", at=0.0, pos="right")
    ph.force(c, (0.0, 0.0), (0.75, 0.0), r"F_N", kind="normal", pos="right")
    axis_mark(c, (0.0, 0.0), r=0.05)
    c.segment((XL, YT + 0.6), (XL, YT + 0.92), dash="dashed", color="muted", width=style.CONSTR)
    ph.dimension(c, (0.0, YT + 0.85), (XL, YT + 0.85), r"0.15\,\mathrm{m}", offset=0.001, ext=False)
    for y in (0.0, YS):
        c.segment((-0.2, y), (-0.6, y), dash="dashed", color="muted", width=style.CONSTR)
    ph.dimension(c, (-0.5, YS), (-0.5, 0.0), r"0.10\,\mathrm{m}", offset=-0.001, ext=False)
