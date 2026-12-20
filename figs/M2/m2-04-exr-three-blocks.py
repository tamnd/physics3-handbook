"""M2, Chapter 4, fig:cpl-exr-three-blocks. exr:cpl-three-blocks: three blocks of mass m between two walls, joined by
four springs of constant k, at equilibrium (dotted lines); x1, x2 and x3 are the displacements to the right."""

from _m2_04 import equilibrium, track
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Three blocks of mass m on a floor between two walls, joined by four springs, each labelled k: one from the "
       "left wall to block 1, one between blocks 1 and 2, one between blocks 2 and 3, and one from block 3 to the "
       "right wall. Dotted lines through the blocks mark their places at equilibrium, labelled x 1, x 2 and x 3.")


@figure("m2-04-exr-three-blocks", size=(FULL, 1.5), alt=ALT)
def exr_three_blocks(c):
    c.view(0, 10.6, 0, 3.0)
    x0, x1, y, w, h = 0.6, 10.0, 0.4, 0.7, 0.55
    track(c, x0, x1, y, h + 0.35)
    es = [x0 + (x1 - x0) * i / 4 for i in (1, 2, 3)]
    ym = y + h / 2
    ends = [x0] + [e for e in es for _ in (0, 1)] + [x1]
    for i in range(4):
        a = ends[2 * i] + (0 if i == 0 else w / 2)
        b = ends[2 * i + 1] - (0 if i == 3 else w / 2)
        ph.spring(c, (a, ym), (b, ym), coils=7, label="k")
    for i, e in enumerate(es):
        ph.block(c, (e, ym), w, h, label="m")
        equilibrium(c, e, y + h + 0.05, y + h + 0.75)
        c.arrow((e, y + h + 0.6), (e + 0.45, y + h + 0.6), color="ink", width=0.7)
        c.label((e + 0.45, y + h + 0.6), f"x_{i + 1}", pos="right")
