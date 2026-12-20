"""F3, Chapter 1, fig:vec-exr-door. A door 0.90 m wide seen from above, with three pushes of 30 N (@exr:vec-door).

The hinges are at the left. (a) A push at the free edge at a right angle to the door, (b) at the middle at a right
angle, (c) at the free edge at 60 degrees to the door. The door is drawn 0.90 m long at 3 units per metre, and each
push 30 N long at 0.03 units per newton; the figure shows the set-up, not the torques.
"""

import math

import numpy as np
from _f3_01 import pol, slab

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

S = 3.0                                    # units of the drawing per metre
W = 0.90 * S                               # the width of the door
P = 30 * 0.03                              # a push of 30 N
CASES = ((W, 90.0), (W / 2, 90.0), (W, 60.0))   # (distance from the hinges, angle between the door and the push)
assert abs(CASES[1][0] / S - 0.45) < 1e-9

ALT = ("Three drawings of a door seen from above: a thin slab from hinges at a wall on the left. (a) An arrow of 30 N "
       "pushes on the free end of the door at a right angle. (b) The same push at the middle of the door, 0.45 m "
       "from the hinges. (c) A push of 30 N at the free end at 60 degrees to the door. The width of the door, 0.90 "
       "m, is marked in the first drawing.")


@figure("f3-01-exr-door", size=(FULL, 1.45), panels=3, share=True, alt=ALT)
def door(*cs):
    for k, (c, (r, th)) in enumerate(zip(cs, CASES, strict=True)):
        ph.wall(c, 0, -0.95, 0.35)
        slab(c, (0, 0), (1, 0), W, 0.09)
        c.point((0, 0), r=2.2)
        tip = np.array([r, -0.045])
        tail = tip - pol(P, th)
        c.arrow(tail, tip, color="accent", width=style.CURVE, label="30\\ \\mathrm{N}", at=0.0,
                pos="below" if th == 90 else "below left")
        if th == 90:
            c.right_angle(tip, tip + (-1, 0), tail, s=5)
        else:
            c.angle(tip, tip + (-1, 0), tail, label="60^\\circ", r=16)
        if k == 0:
            ph.dimension(c, (0, 0.045), (W, 0.045), "0.90\\ \\mathrm{m}", offset=0.25)
        if k == 1:
            ph.dimension(c, (0, 0.045), (r, 0.045), "0.45\\ \\mathrm{m}", offset=0.25)
        c.view(-0.25, W + 0.2, -1.05, 0.55)
