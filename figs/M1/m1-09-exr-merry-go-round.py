"""M1, Chapter 9, fig:exr-merry-go-round (exr:merry-go-round-child). A child of 30 kg runs at 4.0 m/s along the
tangent to the edge of a merry-go-round (a disc of 150 kg and radius 2.0 m, at rest) and jumps on."""

import math

from phb.figlib import WIDE, figure, style

from _m1_09 import disc_top, person_top

ALT = ("A merry-go-round seen from above, a disc of radius 2.0 metres with spokes, at rest. A child, drawn from "
       "above, runs to the left along a line that touches the edge of the disc at the top, with an arrow of 4.0 "
       "metres per second.")


@figure("m1-09-exr-merry-go-round", size=(WIDE, 2.4), alt=ALT)
def mgr(c):
    disc_top(c, (0, 0), 2.0, color="muted", k=0.8, spokes=6)
    c.circle((0, 0), 0.1, color="ink", width=style.CTRL, fill="white")
    c.segment((-2.5, 2.0), (3.6, 2.0), color="muted", width=style.CONSTR, dash="dashed")
    person_top(c, (2.6, 2.0), 180, arms=0.3, body=0.18)
    c.arrow((2.2, 2.35), (1.2, 2.35), color="accent", width=style.CURVE, label=r"4.0\ \mathrm{m/s}", pos="above")
    c.arrow((0, 0), (2.0 * math.cos(math.radians(-30)), 2.0 * math.sin(math.radians(-30))), color="ink",
            width=style.CTRL, label=r"R", pos="above", at=0.5)
