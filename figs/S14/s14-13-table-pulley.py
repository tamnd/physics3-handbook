"""S14, Chapter 13, fig:nla-table-pulley (04-nla-table-pulley, ex:nla-table; the still of the moving figure
nla-table-pulley). A block of 2.0 kg slides on a level table, mu_k = 0.20, pulled by a hanging mass of 1.0 kg through a
light string over a light smooth pulley at the edge (TP_* of _s14_13b.py). (a) The set-up, with open arrows for the two
accelerations. (b) The free-body diagram of the block: its weight 19.62 N, the normal force 19.62 N, the pull of the
string 7.848 N toward the pulley, the friction 3.924 N back. (c) The free-body diagram of the hanging mass: its weight
9.81 N down, the pull of the string 7.848 N up. (b) and (c) are drawn to one scale, K units for each newton.
"""

from _s14_02a import open_arrow
from _s14_13b import TP_FK, TP_FN, TP_M1, TP_M2, TP_MUK, TP_T, TP_W2, edge_pulley, table, weight_block

from phb.figlib import figure
from phb.figlib import physics as ph

assert (TP_M1, TP_M2, TP_MUK) == (2.0, 1.0, 0.20)

ALT = ("Three panels. (a) A block, marked m 1, lies on a level table. A string runs level from its right side to a "
       "pulley clamped to the edge of the table, goes over the pulley and hangs straight down to a smaller, darker "
       "block, marked m 2, in the air beside the table. An open arrow above the first block points right, and one "
       "beside the hanging block points down, each marked a. (b) The block alone. A long arrow from its middle points "
       "down, m 1 g. An arrow of the same length from its bottom face points up, F N. A shorter arrow from its right "
       "side points right, F T, and a short arrow along its bottom face points left, F f. (c) The hanging block "
       "alone. An arrow from its middle points down, m 2 g, and a slightly shorter arrow from its top face points "
       "up, F T.")

K = 0.045                # units of the drawing for each newton


@figure("s14-13-table-pulley", size=(5.15, 2.5), panels=3, ratios=(1.45, 1.0, 0.8), alt=ALT)
def table_pulley(a, b, c):
    a.caption = "the set-up"
    top, x1 = 0.75, 0.45
    table(a, -0.85, x1, top)
    bw, bh = 0.42, 0.28
    blk = ph.block(a, (-0.35, top + bh / 2), bw, bh, label="m_1")
    y_rope = top + bh / 2
    pul = edge_pulley(a, x1, top, y_rope)
    hx = pul.center[0] + pul.r
    hang_top = (hx, 0.48)
    ph.rope_over(a, pul, tuple(blk.side("right")), hang_top)
    weight_block(a, hang_top, 0.2, 0.2)
    a.label((hx, 0.38), "m_2", pos="center")
    open_arrow(a, (-0.55, top + bh + 0.13), (-0.15, top + bh + 0.13), color="ink", w=0.03, head=0.1)
    a.label((-0.15, top + bh + 0.13), "a", pos="right", gap=3)
    open_arrow(a, (hx + 0.22, 0.52), (hx + 0.22, 0.2), color="ink", w=0.03, head=0.1)
    a.label((hx + 0.22, 0.3), "a", pos="right", gap=5)
    a.view(-0.95, 1.0, -0.15, 2.05)

    b.caption = "on the block"
    bx = ph.block(b, (0.0, 0.95), bw, bh)
    mid = bx.center
    tip = ph.force(b, mid, (0.0, -K * TP_FN), kind="weight")
    b.point(tuple(mid), r=1.6)
    b.label(tuple(tip), "m_1 g", pos="right", gap=3, color="series1")
    nb = bx.side("bottom") + (-0.09, 0.0)
    tip = ph.force(b, nb, (0.0, K * TP_FN), kind="normal")
    b.label(tuple(tip), "F_N", pos="left", gap=3, color="series3")
    tip = ph.force(b, bx.side("right"), (K * TP_T, 0.0), kind="tension")
    b.label(tuple(tip), "F_T", pos="right", gap=3, color="series4")
    fb = bx.corner("bottom left") + (0.0, -0.025)
    tip = ph.force(b, fb, (-K * TP_FK, 0.0), kind="friction")
    b.label(tuple(tip), "F_f", pos="left", gap=3, color="series2")
    b.view(-0.75, 0.75, -0.15, 2.05)

    c.caption = "on the hanging mass"
    hb = weight_block(c, (0.0, 1.45), 0.2, 0.2)
    mid = hb.center
    tip = ph.force(c, mid, (0.0, -K * TP_W2), kind="weight")
    c.point(tuple(mid), r=1.6)
    c.label(tuple(tip), "m_2 g", pos="right", gap=3, color="series1")
    tip = ph.force(c, hb.side("top"), (0.0, K * TP_T), kind="tension")
    c.label(tuple(tip), "F_T", pos="right", gap=3, color="series4")
    c.view(-0.5, 0.5, -0.15, 2.05)
