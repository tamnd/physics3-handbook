"""S14, Chapter 13, fig:nla-two-blocks (02-nla-connected). Blocks of 3.0 kg and 1.0 kg on a smooth level table,
linked by a light string, pulled with 6.0 N (BLOCK_* of _s14_13a.py): a = 1.5 m/s^2 either way. (a) Pulled at the
3.0 kg block, the string speeds up the 1.0 kg block and pulls with 1.5 N. (b) Pulled at the 1.0 kg block, the
string speeds up the 3.0 kg block and pulls with 4.5 N. The pulls on the blocks are drawn at K units for each newton.
"""

from _s14_03a import acc_arrow
from _s14_13a import BLOCK_P, BLOCK_T_BIG, BLOCK_T_SMALL

from phb.figlib import figure
from phb.figlib import physics as ph

assert (BLOCK_P, BLOCK_T_BIG, BLOCK_T_SMALL) == (6.0, 1.5, 4.5)

ALT = ("Two rows, each with a small block marked 1.0 kg on the left and a large block marked 3.0 kg on the right, "
       "on a level table, linked by a string. (a) An arrow pulls the large block to the right, marked 6.0 N. On "
       "the string a short arrow pulls each block toward the other, marked 1.5 N. A thin arrow above points to "
       "the right, marked a. (b) An arrow pulls the small block to the left, marked 6.0 N. On the string a longer "
       "arrow pulls each block toward the other, marked 4.5 N. A thin arrow above points to the left, marked a.")

K = 0.12                 # drawing units for each newton
YS = 0.2                 # the height of the string


def row(c, tension, at_big):
    ph.ground(c, -1.0, 4.15, 0.0)
    small = ph.block(c, (0.6, 0.225), w=0.6, h=0.45, label=r"1.0\,\mathrm{kg}")
    big = ph.block(c, (2.8, 0.35), w=1.0, h=0.7, label=r"3.0\,\mathrm{kg}")
    p, q = (small.side("right")[0], YS), (big.side("left")[0], YS)
    c.path([p, q], color="ink")
    ph.force(c, p, (K * tension, 0.0), kind="tension")
    ph.force(c, q, (-K * tension, 0.0), kind="tension")
    c.label(((p[0] + q[0]) / 2, YS), rf"{tension:.1f}\,\mathrm{{N}}", pos="above", gap=4, color="series4")
    if at_big:
        s = big.side("right")
        ph.force(c, s, (K * BLOCK_P, 0.0), kind="push")
        c.label(tuple(s + (K * BLOCK_P, 0.0)), r"6.0\,\mathrm{N}", pos="right", gap=3)
        acc_arrow(c, (1.3, 0.95), (1.9, 0.95))
        c.label((1.9, 0.95), "a", pos="right", gap=3)
    else:
        s = small.side("left")
        ph.force(c, s, (-K * BLOCK_P, 0.0), kind="push")
        c.label(tuple(s - (K * BLOCK_P, 0.0)), r"6.0\,\mathrm{N}", pos="left", gap=3)
        acc_arrow(c, (1.9, 0.95), (1.3, 0.95))
        c.label((1.3, 0.95), "a", pos="left", gap=3)
    c.view(-1.1, 4.4, -0.1, 1.1)


@figure("s14-13-two-blocks", size=(4.6, 2.6), panels=2, cols=1, alt=ALT)
def two_blocks(a, b):
    row(a, BLOCK_T_BIG, True)
    a.caption = "pulled at the large block"
    row(b, BLOCK_T_SMALL, False)
    b.caption = "pulled at the small block"
