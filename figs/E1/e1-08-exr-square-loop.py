"""E1, Chapter 8, fig:bsv-exr-square-loop. A square loop of side a with the current I, the circle of radius a/2 that
just fits inside it and the circle of radius a/sqrt(2) that just goes round it (dashed)."""

import math

from _e1_08 import current_arrow

from phb.figlib import WIDE, figure, style

ALT = ("A square loop of wire with an arrow for the current I counterclockwise. A dashed circle just fits inside the "
       "square and touches the middle of each side; a second dashed circle passes through the four corners. The "
       "centre O is marked, and the side is marked a.")


@figure("e1-08-exr-square-loop", size=(WIDE * 0.6, 2.0), alt=ALT)
def squareloop(c):
    c.circle((0, 0), 1.0, color="muted", width=style.CTRL, dash="dashed")
    c.circle((0, 0), math.sqrt(2), color="muted", width=style.CTRL, dash="dashed")
    sq = [(-1, -1), (1, -1), (1, 1), (-1, 1)]
    for k in range(4):
        current_arrow(c, sq[k], sq[(k + 1) % 4], label="I" if k == 0 else None, pos="below", at=0.55)
    c.point((0, 0), "O", pos="below right")
    c.brace((1.0, 1.0), (-1.0, 1.0), "a")
