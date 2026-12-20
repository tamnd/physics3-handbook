"""M2, Chapter 2, fig:dmp-dashpot-fbd. The model of a damped oscillator: a block, a spring and a dashpot.

(a) A block of mass m on a table with no friction, joined to a wall by a spring k and a dashpot b side by side. The
dashed line is the position of equilibrium, and x is the displacement from it. (b) The free-body diagram along the
table when the block is to the right of equilibrium and moves to the right: the spring force -kx and the drag force
-bv both point to the left. The weight and the normal force cancel and are not drawn.
"""

from _m2_02 import dashpot

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two drawings. The first shows a block on a table, joined to a wall on the left by a spring above and a "
       "dashpot below, a piston in a cylinder of oil. A dashed line marks the position of equilibrium, and an arrow "
       "marks the displacement x of the block to the right of it. The second shows the block alone with its "
       "velocity v to the right and two forces to the left: the spring force minus k x and the drag force minus b "
       "v.")


@figure("m2-02-dashpot-fbd", size=(FULL, 1.9), panels=2, share=True, ratios=(1.45, 1.0), alt=ALT)
def dashpot_fbd(a, b):
    ph.wall(a, 0, -0.35, 0.85, side="left")
    ph.ground(a, 0, 3.6, -0.35)
    x_eq, x_blk = 1.75, 2.15
    ph.block(a, (x_blk + 0.4, 0.05), 0.8, 0.8, label="m")
    ph.spring(a, (0, 0.27), (x_blk, 0.27), coils=7, width=0.18, label="k")
    dashpot(a, (x_blk, -0.13), (0, -0.13), width=0.2)
    a.label((1.98, -0.13), "b", pos="above")
    a.segment((x_eq, -0.35), (x_eq, 0.9), color="muted", width=style.CTRL, dash="dashed")
    a.arrow((x_eq, 0.72), (x_blk, 0.72), color="ink", width=style.VECTOR, label="x", pos="above")
    a.caption = "the model"
    ph.block(b, (0, 0.05), 0.8, 0.8, label="m")
    ph.force(b, (-0.4, 0.22), (-0.85, 0), r"-kx", color="accent")
    ph.force(b, (-0.4, -0.12), (-0.6, 0), r"-bv", color="accent")
    b.arrow((0.4, 0.3), (1.0, 0.3), color="ink", width=style.VECTOR, label="v", pos="above")
    b.view(-1.6, 1.3, -0.5, 0.9)
    b.caption = "the forces along the table"
