"""M1, Chapter 9, fig:bullet-rod. A door seen from above, hinge at O: (a) a bullet of mass m hits at the distance d
from the hinge; (b) after the hit the door and the bullet turn together at omega, and the hinge force F_h has no
torque about O (ex:bullet-door)."""

import math

from phb.figlib import FULL, figure, style, tint

from _m1_09 import wall

W, D, T = 0.90, 0.80, 0.045

ALT = ("Two panels, a door seen from above with its hinge at O on a wall at the left. Left: the door sticks out "
       "to the right from the hinge, at right angles to the wall; a small bullet below it moves up toward it, with "
       "an arrow v, and will hit at the distance d from the hinge. Right: the door has turned up by an angle with "
       "the bullet stuck in it; a curved arrow omega shows the turn, and an arrow F h at the hinge shows the push "
       "of the hinge.")


def door(c, ang):
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    vx, vy = -uy * T / 2, ux * T / 2
    pts = [(vx, vy), (W * ux + vx, W * uy + vy), (W * ux - vx, W * uy - vy), (-vx, -vy)]
    c.polygon(pts, color="ink", width=style.VECTOR, fill=tint("muted", 0.6))
    return ux, uy


@figure("m1-09-bullet-rod", size=(FULL, 1.9), panels=2, alt=ALT)
def bullet(a, b):
    for c in (a, b):
        wall(c, -0.03, -0.35, 0.45, side="left")
        c.point((0, 0), "O", pos="below right", r=2.2)
    door(a, 0)
    a.circle((D, -0.42), 0.022, color="ink", width=style.CTRL, fill=tint("accent", 0.4))
    a.arrow((D, -0.40), (D, -0.12), color="accent", width=style.CURVE, label=r"\mathbf{v}", pos="right")
    a.label((D, -0.42), "m", pos="left")
    a.brace((0, 0.06), (D, 0.06), "d")
    a.caption = "before the hit"
    ux, uy = door(b, 30)
    b.circle((D * ux, D * uy), 0.022, color="ink", width=style.CTRL, fill=tint("accent", 0.4))
    b.arc((0, 0), 0.62, 8, 26, color="accent", width=style.CURVE, arrow="->")
    b.label((0.62 * math.cos(math.radians(14)), 0.62 * math.sin(math.radians(14))), r"\omega", pos="right",
            color="accent")
    b.arrow((0, 0), (0.0, 0.32), color="ink", width=style.CURVE, label=r"\mathbf{F}_{\mathrm{h}}", pos="right")
    b.caption = "after the hit"
