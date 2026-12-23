"""S14, Chapter 13, fig:nla-exr-bench (exr:nla-bench). A block m_1 of 0.75 kg on a level bench, pulled by a string
over a pulley at the edge (BN_* of _s14_13c.py). The string holds a hanger of 50 g with five slotted masses of 50 g
on it, 0.30 kg in all, the case of part (b). A drawing, not to scale, with no forces.
"""

from _s14_13b import edge_pulley, table
from _s14_13c import BN_REST, BN_SLOT

from phb.figlib import figure, style
from phb.figlib import physics as ph

N = 5                    # slotted masses on the hanger
assert abs((N + 1) * BN_SLOT - BN_REST) < 1e-12

ALT = ("A block, marked m 1, lies on a level bench. A string runs level from its right side to a pulley clamped to "
       "the edge of the bench, goes over the pulley and hangs down to a hook on a thin rod. The rod stands on a flat "
       "base, marked hanger, and five flat slotted discs sit on the base around the rod, one on top of the other.")

TOP, X1 = 0.75, 0.45
DW, DH = 0.2, 0.032      # the base and each disc


def hanger(c, x, y_hook, n):
    """A hanger whose hook is at (x, y_hook): a rod, a flat base and n slotted discs stacked on the base, each with
    its slot. Gives back the middle of the right end of the base."""
    y_base = y_hook - 0.08 - (n + 1) * DH - 0.12
    c.arc((x, y_hook - 0.03), 0.03, 90, 450, color="ink", width=style.CTRL)
    c.path([(x, y_hook - 0.06), (x, y_base + DH)], color="ink", width=ph.PART)
    c.path([(x - DW / 2, y_base), (x + DW / 2, y_base), (x + DW / 2, y_base + DH), (x - DW / 2, y_base + DH)],
           color="ink", width=style.CTRL, closed=True, fill="muted!60")
    for k in range(n):
        y = y_base + DH * (k + 1)
        c.path([(x - DW / 2, y), (x + DW / 2, y), (x + DW / 2, y + DH), (x - DW / 2, y + DH)], color="ink",
               width=style.CTRL, closed=True, fill="muted!30")
        c.path([(x + 0.012, y + DH / 2), (x + DW / 2, y + DH / 2)], color="ink", width=style.CTRL)
    return (x + DW / 2, y_base + DH / 2)


@figure("s14-13-exr-bench", size=(4.4, 1.75), alt=ALT)
def bench(c):
    table(c, -0.95, X1, TOP)
    bw, bh = 0.42, 0.28
    blk = ph.block(c, (-0.35, TOP + bh / 2), bw, bh, label="m_1")
    y_rope = TOP + bh / 2
    pul = edge_pulley(c, X1, TOP, y_rope)
    hx = pul.center[0] + pul.r
    hook = (hx, 0.5)
    ph.rope_over(c, pul, tuple(blk.side("right")), hook)
    base = hanger(c, hx, hook[1], N)
    c.text(base, "hanger", pos="right", gap=4)
    c.view(-1.05, 1.25, -0.15, 1.15)
