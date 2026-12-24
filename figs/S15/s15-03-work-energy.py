"""S15, Chapter 3, fig:kpe-work-energy (sec:kpe-kinetic-energy, der:kpe-work-energy). A box pushed along a smooth level
floor by a steady net force. The box (0.6 m by 0.5 m, drawn in metres) moves the distance d = 3.0 m of the drawing
from its first place, drawn dashed, to its last place. The net force is a solid arrow from the middle of the box
at its last place; the velocity is an open arrow above each place, short (v_0) at the first and longer (v) at the
last. The length of d is marked between the left faces. No numbers: the figure names F_net, v_0, v and d of
der:kpe-work-energy.
"""

from _s15_03a import open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

BW, BH, D = 0.6, 0.5, 3.0      # the box and the distance drawn (m)
V0, V1 = 0.45, 1.0             # the lengths of the velocity arrows drawn

ALT = ("A box stands on a level floor at the right, and a dashed outline of the same box stands further left, where "
       "it started. A solid arrow points to the right from the middle of the box, marked F net. Above the dashed "
       "box a short open arrow points to the right, marked v zero. Above the box a longer open arrow points to the "
       "right, marked v. A double arrow under the floor, from the left side of the dashed box to the left side of "
       "the box, is marked d.")


@figure("s15-03-work-energy", size=(5.0, 1.5), alt=ALT)
def work_energy(c):
    ph.ground(c, -0.4, D + BW + 1.2, 0.0)
    c.path([(0.0, 0.0), (BW, 0.0), (BW, BH), (0.0, BH)], color="muted", width=style.CTRL, dash="dashed", closed=True)
    ph.block(c, (D + BW / 2, BH / 2), BW, BH)
    tip = ph.force(c, (D + BW / 2, BH / 2), (0.85, 0.0), kind="push")
    c.label(tuple(tip), r"F_\text{net}", pos="right", gap=3)
    y = BH + 0.25
    open_arrow(c, (BW / 2 - V0 / 2, y), (BW / 2 + V0 / 2, y), w=0.04, head=0.16)
    c.label((BW / 2 + V0 / 2, y), "v_0", pos="right", gap=3)
    open_arrow(c, (D + BW / 2 - V1 / 2, y), (D + BW / 2 + V1 / 2, y), w=0.04, head=0.16)
    c.label((D + BW / 2 + V1 / 2, y), "v", pos="right", gap=3)
    ph.dimension(c, (D, -0.36), (0.0, -0.36), "d")
