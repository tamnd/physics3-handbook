"""M3, Chapter 2, fig:lag-exr-double-atwood. A double Atwood machine: a fixed light pulley carries m_1 on one side and
a light movable pulley on the other, over which m_2 and m_3 hang. The coordinate x is the depth of m_1 below the
fixed pulley, and y the depth of m_2 below the movable pulley."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A pulley hangs from a ceiling. On its left a block m 1 hangs at the depth x below the pulley. On its right "
       "the string holds a second pulley, and over that second pulley hang two blocks, m 2 on the left at the "
       "depth y below it, marked on the right, and m 3 on the right.")


@figure("m3-02-exr-double-atwood", size=(0.45 * FULL, 2.8), alt=ALT)
def double_atwood(c):
    c.view(-1.15, 1.45, -2.75, 0.5)
    ph.ceiling(c, -0.5, 0.5, 0.4)
    top = ph.pulley(c, (0.0, 0.0), 0.3, support=(0.0, 0.4))
    low = ph.pulley(c, (0.3, -1.1), 0.22)
    m1 = ph.block(c, (-0.3, -1.45), 0.36, 0.36, label="m_1")
    m2 = ph.block(c, (0.08, -2.05), 0.3, 0.3, label="m_2")
    m3 = ph.block(c, (0.52, -2.4), 0.34, 0.34, label="m_3")
    c.segment((-0.3, 0.0), m1.side("top"), color="ink", width=ph.PART)
    c.segment((0.3, 0.0), (0.3, -1.1), color="ink", width=ph.PART)
    c.segment((0.08, -1.1), m2.side("top"), color="ink", width=ph.PART)
    c.segment((0.52, -1.1), m3.side("top"), color="ink", width=ph.PART)
    ph.dimension(c, (-0.3, 0.0), m1.side("top"), "x", offset=-0.45)
    ph.dimension(c, (0.3, -1.1), (0.3, m2.side("top")[1]), "y", offset=0.75)
