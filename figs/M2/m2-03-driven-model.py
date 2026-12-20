"""M2, Chapter 3, fig:rsn-driven-model. The driven oscillator: the damped oscillator of Chapter 2 with a force that
swings at the angular frequency omega.

(a) A block of mass m on a table with no friction, joined to a wall by a spring k and a dashpot b side by side, and
pushed and pulled by a rod from a motor with the force F0 cos(omega t). (b) Its free-body diagram along the table at
a moment when x > 0, v > 0 and the drive pushes to the right: the spring force -kx, the drag -bv and the drive.
"""

from _m2_02 import dashpot

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two drawings. The first shows a block on a table, joined to a wall on the left by a spring and a dashpot "
       "side by side. On the right a rod joins it to a motor with a turning wheel, which pushes and pulls it with a "
       "force F zero cos omega t. A dashed line marks equilibrium and an arrow the displacement x. The second shows "
       "the block by itself with its velocity v to the right, two forces to the left, minus k x and minus b v, and "
       "the drive to the right.")


@figure("m2-03-driven-model", size=(FULL, 1.9), panels=2, share=True, ratios=(1.7, 1.0), alt=ALT)
def driven_model(a, b):
    ph.wall(a, 0, -0.35, 0.85, side="left")
    ph.ground(a, 0, 4.6, -0.35)
    x_eq, x_blk = 1.75, 2.15
    ph.block(a, (x_blk + 0.4, 0.05), 0.8, 0.8, label="m")
    ph.spring(a, (0, 0.27), (x_blk, 0.27), coils=7, width=0.18, label="k")
    dashpot(a, (x_blk, -0.13), (0, -0.13), width=0.2)
    a.label((1.5, -0.13), "b", pos="above")
    a.segment((x_eq, -0.35), (x_eq, 0.9), color="muted", width=style.CTRL, dash="dashed")
    a.arrow((x_eq, 0.72), (x_blk, 0.72), color="ink", width=style.VECTOR, label="x", pos="above")
    # the motor: a wheel with a crank pin and a rod to the block
    wc, r = (4.05, 0.05), 0.3
    a.circle(wc, r, color="ink", width=style.VECTOR)
    pin = (wc[0] - 0.2, wc[1] + 0.22)
    a.point(wc, r=1.6)
    a.point(pin, r=1.6)
    a.segment(wc, pin, color="ink", width=style.VECTOR)
    a.segment((x_blk + 0.8, 0.05), pin, color="ink", width=1.4)
    a.arc(wc, r + 0.12, 40, 140, color="muted", width=style.CTRL, arrow="->")
    a.label((wc[0], wc[1] + r + 0.12), r"\omega", pos="above")
    a.caption = "the model"
    ph.block(b, (0, 0.05), 0.8, 0.8, label="m")
    ph.force(b, (-0.4, 0.22), (-0.85, 0), r"-kx", color="accent")
    ph.force(b, (-0.4, -0.12), (-0.6, 0), r"-bv", color="accent")
    ph.force(b, (0.4, -0.12), (0.75, 0), r"F_0\cos\omega t", color="accent")
    b.arrow((0.4, 0.35), (1.0, 0.35), color="ink", width=style.VECTOR, label="v", pos="above")
    b.view(-1.6, 2.4, -0.5, 0.9)
    b.caption = "the forces along the table"
