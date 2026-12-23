"""B1, Chapter 8, fig:srf-exr-bend, exr:srf-river-bend. A river bend seen from above: a quarter ring round the
centre O, between the inner bank and the outer bank, with straight reaches at both ends. Marked: the radius R from
O to the middle of the river, the width w across it, and the speed v of the water along it. A sketch, not to
scale."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A river seen from above turns through a quarter circle round a centre marked O. A double arrow from O to "
       "the middle of the river is labelled R, and a double arrow across the river is labelled w. An arrow along "
       "the river is labelled v. The bank nearer O is labelled inner bank and the far bank outer bank.")

RI, RO, LEG = 1.6, 2.6, 0.7
RM = (RI + RO) / 2


def pol(r, a):
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))


@figure("b1-08-exr-bend", size=(3.4, 2.6), alt=ALT)
def exr_bend(c):
    arc_o = [pol(RO, 180 - 90 * k / 40) for k in range(41)]
    arc_i = [pol(RI, 180 - 90 * k / 40) for k in range(41)]
    outer = [(-RO, -LEG)] + arc_o + [(LEG, RO)]
    inner = [(-RI, -LEG)] + arc_i + [(LEG, RI)]
    c.region(outer + inner[::-1], color="accent", k=0.8)
    c.curve(outer, color="ink", width=1.2)
    c.curve(inner, color="ink", width=1.2)
    c.point((0, 0), "O", pos="below right", color="ink")
    ph.dimension(c, (0, 0), pol(RM, 135), None)
    c.label(pol(RM * 0.5, 135), "R", pos="above right")
    ph.dimension(c, pol(RI, 160), pol(RO, 160), None)
    c.label(pol(RO, 160), "w", pos=160)
    c.path([pol(RM, 120 - 25 * k / 20) for k in range(21)], color="ink", width=1.2, arrow="->")
    c.label(pol(RM, 100), "v", pos="above")
    c.text(pol(RI, 110), "inner bank", pos="below right")
    c.text(pol(RO, 122), "outer bank", pos=122)
    c.view(-RO - 0.7, LEG + 0.5, -LEG - 0.1, RO + 0.6)
