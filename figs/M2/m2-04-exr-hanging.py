"""M2, Chapter 4, fig:cpl-exr-hanging. exr:cpl-hanging: a spring k from the ceiling holds the upper block m, and a
second spring k hangs the lower block m from it. The dotted lines are the places of equilibrium; x1 and x2 are the
displacements from them, positive down."""

from phb.figlib import HALF, figure
from phb.figlib import physics as ph

ALT = ("A ceiling with a spring k hanging from it, a block m on the spring, a second spring k below the block, and "
       "a second block m at the bottom. Short dotted lines beside the blocks mark their places at equilibrium, with "
       "arrows down marked x 1 and x 2.")


@figure("m2-04-exr-hanging", size=(HALF, 2.8), alt=ALT)
def exr_hanging(c):
    c.view(0, 2.6, 0, 5.6)
    x = 1.1
    ph.ceiling(c, 0.4, 1.8, 5.4)
    ph.spring(c, (x, 5.4), (x, 3.85), coils=6, label="k", pos="right")
    ph.block(c, (x, 3.55), 0.7, 0.6, label="m")
    ph.spring(c, (x, 3.25), (x, 1.7), coils=6, label="k", pos="right")
    ph.block(c, (x, 1.4), 0.7, 0.6, label="m")
    for y, lab in ((3.55, "x_1"), (1.4, "x_2")):
        c.path([(x + 0.45, y), (x + 1.0, y)], color="muted", width=0.4, dash="dotted")
        c.arrow((x + 0.85, y), (x + 0.85, y - 0.45), color="ink", width=0.7)
        c.label((x + 0.85, y - 0.25), lab, pos="right")
