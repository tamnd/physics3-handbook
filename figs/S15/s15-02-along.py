"""S15, Chapter 2, fig:wrk-along (sec:wrk-force-and-distance, eq:wrk-along). A hand pushes a box along a level
floor with a steady force F. The box (0.6 m by 0.5 m, drawn in metres) moves the distance d = 2.2 m of the drawing
from its first place, drawn dashed, to its last place. The force is a solid arrow from the middle of the box, the
displacement an open arrow under the floor from the first place to the last; both point to the right. No numbers:
the figure names F and d of eq:wrk-along.
"""

from _s15_02b import hand, open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

BW, BH, D = 0.6, 0.5, 2.2      # the box and the distance drawn (m)

ALT = ("A box stands on a level floor at the right, and a dashed outline of the same box stands further left, where "
       "it started. A hand presses on the left face of the box. A solid arrow points to the right from the middle "
       "of the box, marked F. Under the floor an open arrow points to the right, from below the left side of the "
       "dashed box to below the left side of the box, marked d.")


@figure("s15-02-along", size=(4.6, 1.5), alt=ALT)
def along(c):
    ph.ground(c, -0.3, D + BW + 0.9, 0.0)
    c.path([(0.0, 0.0), (BW, 0.0), (BW, BH), (0.0, BH)], color="muted", width=style.CTRL, dash="dashed", closed=True)
    ph.block(c, (D + BW / 2, BH / 2), BW, BH)
    hand(c, (D, 0.3), s=0.45, turn="right")
    tip = ph.force(c, (D + BW / 2, BH / 2), (0.75, 0.0), kind="push")
    c.label(tuple(tip), "F", pos="right", gap=3)
    open_arrow(c, (0.0, -0.32), (D, -0.32), w=0.04, head=0.16)
    c.label((D / 2, -0.36), "d", pos="below", gap=2)
