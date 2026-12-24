"""F5, Chapter 1, fig:gop-drop-setup. The set-up of the lab of a phone in free fall (lab:gop-phone-drop).

Drawn to scale in metres: a bed 0.50 m high with a cushion 0.15 m thick on it, a wall beside it with a strip of tape
0.80 m above the top of the cushion, the phone held flat with its bottom edge at the mark, and its path straight down
to the middle of the cushion. The height h is a dimension line from the top of the cushion to the mark.
"""

from _f5_01_drop import H

from phb.figlib import figure, style
from phb.figlib import physics as ph

BED, CUSHION = 0.50, 0.15              # m
TOP = BED + CUSHION                    # the top of the cushion
MARK = TOP + H
WALL = 2.3
X0 = 1.25                              # the middle of the cushion
assert f"{MARK:.2f}" == "1.45"

ALT = ("A side view. A bed stands on the floor with a thick cushion on it. A wall rises at the right, with a short "
       "strip of tape on it, labelled tape mark. A flat phone is held over the middle of the cushion, level with the "
       "mark, and a dashed arrow runs from it straight down to the cushion. A dimension line beside the wall runs from "
       "the top of the cushion to the mark and is labelled h = 0.80 m. Labels name the bed, the cushion, the phone "
       "and the wall.")


@figure("f5-01-drop-setup", size=(4.2, 2.6), alt=ALT)
def drop_setup(c):
    ph.ground(c, -0.1, WALL + 0.25)
    c.polygon([(0.2, 0), (2.1, 0), (2.1, BED), (0.2, BED)], color="ink", width=style.VECTOR, fill="light")
    c.polygon([(0.7, BED), (1.8, BED), (1.75, TOP), (0.75, TOP)], color="ink", width=style.VECTOR, fill="muted")
    c.segment((WALL, 0), (WALL, 1.9), color="ink", width=style.VECTOR)
    c.segment((WALL - 0.02, MARK), (WALL - 0.02, MARK + 0.05), color="accent", width=style.VECTOR * 3)
    c.polygon([(X0 - 0.075, MARK), (X0 + 0.075, MARK), (X0 + 0.075, MARK + 0.02), (X0 - 0.075, MARK + 0.02)],
              color="ink", width=style.VECTOR, fill="ink")
    c.segment((X0, MARK - 0.05), (X0, TOP + 0.04), color="accent", width=style.CTRL, dash="dashed", arrow="->")
    c.segment((X0 + 0.12, MARK), (WALL - 0.04, MARK), color="muted", width=style.CONSTR, dash="dotted")
    c.segment((1.8, TOP), (WALL - 0.04, TOP), color="muted", width=style.CONSTR, dash="dotted")
    ph.dimension(c, (WALL - 0.3, TOP), (WALL - 0.3, MARK), "h = 0.80\\ \\mathrm{m}", offset=0)
    c.text((X0, MARK + 0.02), "phone", pos="above")
    c.text((1.15, BED / 2), "bed", pos="center")
    c.text((0.75, TOP), "cushion", pos="above left")
    c.text((WALL, MARK + 0.05), "tape mark", pos="above left")
    c.text((WALL, 1.9), "wall", pos="above")
