"""F2, Chapter 3, fig:rep-exr-desk. Twelve readings of the width of one desk, in millimetres, as a dot plot
(exr:rep-desk): eleven between 598 mm and 604 mm and one at 615 mm."""

from _f2_03 import dotplot

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

DESK = [602, 600, 603, 601, 598, 602, 604, 601, 600, 602, 615, 601]
assert len(DESK) == 12 and sum(598 <= x <= 604 for x in DESK) == 11 and max(DESK) == 615

ALT = ("A dot plot on a horizontal scale of width from 596 mm to 616 mm, with one dot for each of twelve readings, "
       "stacked where readings are equal. Eleven dots lie between 598 mm and 604 mm, up to three high at 601 mm and "
       "602 mm; one dot lies alone at 615 mm.")


@figure("f2-03-exr-desk", size=(WIDE, 1.0), alt=ALT)
def desk(c):
    f = ph.Frame(c, (596, 616), (0, 4), box=(0, 0, 3.6, 0.6))
    f.axes("w", "", "mm", "", xticks=(596, 600, 604, 608, 612, 616), yticks=[], grid=False, over=0.1)
    dotplot(c, f, DESK, 0.6, 1.0, 0.5, r=2.2)
