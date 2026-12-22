"""S14, Chapter 10, fig:frc-exr-van (exr:frc-van, made up). A plank of 2.0 m leads from the street up to the floor of
a van, 0.80 m higher (VAN_* of _s14_10c), drawn to scale in metres. The van is seen from the side with its back open:
the floor, the roof, the front wall and a wheel. A wooden box of 50 kg sits on the plank, and a hand presses on its
lower face to push it up along the plank. A dimension line under the van floor gives the height 0.80 m. No forces:
the problem asks for them.
"""

from _s14_10a import board, hand_along
from _s14_10c import VAN_D, VAN_H, VAN_L, VAN_M

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (VAN_L, VAN_H, VAN_M) == (2.0, 0.80, 50.0)

T = 0.05                       # the thickness of the plank
BOX = 0.42                     # the side of the box
VW, VH = 1.9, 1.35             # the length and the height of the space in the van

ALT = ("A side view of a plank that rises to the right from the street to the floor of a van, marked plank, 2.0 m. "
       "The van is open at the back, on the left, and a wheel stands under it. A box sits on the plank near its "
       "middle, marked box, 50 kg, and a hand presses on its lower face, up along the plank. A double arrow under the "
       "floor of the van, from the street to the floor, is marked 0.80 m.")


@figure("s14-10-exr-van", size=(4.6, 2.1), alt=ALT)
def van(c):
    s = board(c, 0.0, VAN_L, VAN_H, thick=T, prop=False, ground=(0.9, VW + 0.25))
    fy = VAN_H
    x0, x1 = VAN_D, VAN_D + VW
    c.path([(x0, fy), (x1, fy), (x1, fy + VH), (x0, fy + VH)], color="ink", width=style.VECTOR, fill="muted!10")
    c.circle((x0 + 1.4, 0.38), 0.38, color="ink", width=style.VECTOR, fill="ink!70")
    c.text(((x0 + x1) / 2 + 0.2, fy + VH / 2), "van", pos="center")
    b = ph.Body(s.at(0.95, BOX / 2), BOX, BOX, s.tilt)
    c.path([tuple(p) for p in b.outline()], color="ink", width=style.VECTOR, closed=True, fill="muted!30")
    c.text(tuple(b.corner("top right")), "box, 50 kg", pos="above", gap=4)
    hand_along(c, b.side("left") + 0.06 * s.n - 0.005 * s.u, s, size=0.32)
    c.text(tuple(s.at(1.25, 0.0)), "plank, 2.0 m", pos="below right", gap=3)
    xd = x0 + 0.35
    ph.dimension(c, (xd, 0.0), (xd, fy), None, ext=False)
    c.text((xd, fy / 2), "0.80 m", pos="right", gap=4)
