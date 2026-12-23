"""S14, Chapter 13, fig:nla-exr-two-hang (exr:nla-three-formulas). A block m on a smooth level table with a pulley
clamped to each edge (TH_* of _s14_13c.py). A string runs from each side of the block over its pulley: the smaller
mass m_1 hangs on the left, the larger mass m_2 on the right. The size of each hanging block grows with its mass. A
drawing with no forces: the reader draws those.
"""

from _s14_13b import edge_pulley, weight_block
from _s14_13c import TH_M1, TH_M2, table_legs

from phb.figlib import figure
from phb.figlib import physics as ph

assert TH_M1 < TH_M2

ALT = ("A block, marked m, lies in the middle of a level table. A pulley is clamped to each edge of the table. A string "
       "runs level from the left side of the block over the left pulley and hangs down to a small dark block, marked "
       "m 1. A second string runs level from the right side of the block over the right pulley and hangs down to a "
       "larger dark block, marked m 2. Both hanging blocks are in the air beside the table.")

X0, X1, TOP = -1.0, 1.0, 0.85
R, DX, SLAB = 0.07, 0.11, 0.05


@figure("s14-13-exr-two-hang", size=(4.6, 1.75), alt=ALT)
def two_hang(c):
    table_legs(c, X0, X1, TOP, floor=(0.5, 0.5))
    bw, bh = 0.5, 0.28
    blk = ph.block(c, (0.0, TOP + bh / 2), bw, bh, label="m")
    y_rope = TOP + bh / 2
    right = edge_pulley(c, X1, TOP, y_rope, r=R, dx=DX, slab=SLAB)
    o = (X0 - DX, y_rope - R)
    c.path([(X0, TOP - SLAB / 2), o], color="ink", width=ph.PART)
    left = ph.pulley(c, o, r=R)
    s1, s2 = 0.15 + 0.1 * TH_M1, 0.15 + 0.1 * TH_M2
    lx, rx = left.center[0] - R, right.center[0] + R
    ltop, rtop = (lx, 0.5), (rx, 0.4)
    ph.rope_over(c, left, tuple(blk.side("left")), ltop)
    ph.rope_over(c, right, tuple(blk.side("right")), rtop)
    weight_block(c, ltop, s1, s1)
    weight_block(c, rtop, s2, s2)
    c.label((lx - s1 / 2, ltop[1] - s1 / 2), "m_1", pos="left", gap=4)
    c.label((rx + s2 / 2, rtop[1] - s2 / 2), "m_2", pos="right", gap=4)
    c.view(-1.6, 1.6, -0.15, 1.2)
