"""E3, Chapter 2, fig:rfr-lab-setup (lab:rfr-water-tank). The set-up of the water tank lab, seen from the front. Not to
scale.

(a) A clear box with water (n = 1.333) up to the centre of a protractor (a half circle with marks every 30 degrees, radius 1.2 units)
on the back wall. The pointer, above the water on the left, sends the beam down at theta_1 = 50 degrees from the
normal to the centre; in the water it goes on at theta_2 = 35.1 degrees (asserted). The surface reflects a weaker beam
up at 50 degrees to a matte card held above the box on the far side.
(b) The pointer at the side of the box, below the surface: the beam enters the side wall (bent from 63.1 to 42.0
degrees from the normal of the wall, asserted) and goes up to the centre at 48.0 degrees from the normal, just inside
the critical angle 48.6 degrees (asserted). The beam that leaves runs at 82.1 degrees from the normal, almost along
the surface, and the reflected beam is strong. The plastic of the walls is not drawn.
"""

import math

import numpy as np

from _e3_02 import N_WATER, W, mark, ray, snell, water
from phb.figlib import figure, style

TH1 = 50.0
TH2 = snell(TH1)
assert round(TH2, 1) == 35.1

TC = math.degrees(math.asin(1 / N_WATER))
TW = 48.0                                       # the beam in the water in (b), just inside the critical angle
T_OUT = snell(TW, N_WATER, 1.0)
T_WALL = snell(90 - TW, N_WATER, 1.0)           # the beam in the air at the side wall, from the normal of the wall
assert round(TC, 1) == 48.6 and TW < TC and round(T_OUT, 1) == 82.1 and round(T_WALL, 1) == 63.1

X0, X1, Y0, Y1 = -1.6, 1.6, -1.75, 1.3          # the box; the water surface and the centre are at y = 0
RP = 1.2                                       # the radius of the protractor
O = np.array([0.0, 0.0])


def d(deg):
    return np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])


ALT = ("Two front views of a clear box half full of water, with a half-circle protractor on its back wall, its "
       "centre on the water surface, and a dashed vertical normal through the centre. (a) A laser pointer at the "
       "upper left sends its beam down to the centre at the angle theta 1 from the normal. In the water the beam goes "
       "on at the smaller angle theta 2. A weaker reflected beam goes up to the right to a card held above the box. "
       "(b) The pointer is outside the left wall, below the surface. Its beam enters the side wall, bends, and goes "
       "up through the water to the centre at about the critical angle theta c. A faint beam leaves almost along the "
       "surface, and a strong beam is reflected down to the right.")


def tank(c):
    water(c, X0, X1, Y0, 0.0)
    c.polyline([(X0, Y1), (X0, Y0), (X1, Y0), (X1, Y1)], color="ink", width=style.VECTOR)
    c.segment((X0, 0.0), (X1, 0.0), color="ink", width=style.CTRL)
    c.arc(O, RP, 180, 360, color="muted", width=style.CTRL)
    for k in range(7):
        t = math.radians(180 + 30 * k)
        c.segment(O + (RP - 0.1) * np.array([math.cos(t), math.sin(t)]),
                  O + RP * np.array([math.cos(t), math.sin(t)]), color="muted", width=style.CTRL)
    c.segment((0.0, -1.45), (0.0, 1.15), color="muted", width=style.CTRL, dash="dashed")


def pointer(c, p, u, length=0.55, half=0.08):
    """A pointer whose front end is at p, aimed along the unit vector u."""
    n = np.array([-u[1], u[0]])
    q = p - length * u
    c.polygon([p + half * n, p - half * n, q - half * n, q + half * n], fill="white", color="ink",
              width=style.VECTOR)
    return q


@figure("e3-02-lab-setup", size=(W(1.0), 2.5), panels=2, alt=ALT)
def lab_setup(a, b):
    for c in (a, b):
        c.view(-2.45, 2.75, -2.4, 2.15)

    # (a) the angles of refraction
    tank(a)
    up = d(90 + TH1)                            # from the centre towards the pointer
    front = O + 1.75 * up
    back = pointer(a, front, -up)
    ray(a, front, O, width=style.VECTOR)
    ray(a, O, O + 1.55 * d(-90 + TH2), width=style.VECTOR, at=0.88)
    t_card = 1.85 / math.cos(math.radians(TH1))
    hit = O + t_card * d(90 - TH1)
    ray(a, O, hit, width=style.CTRL)
    a.polygon([(hit[0] - 0.45, 1.85), (hit[0] + 0.4, 1.85), (hit[0] + 0.4, 1.93), (hit[0] - 0.45, 1.93)],
              fill="white", color="ink", width=style.VECTOR)
    mark(a, O, (0, 1), front, r"\theta_1", r=20)
    mark(a, O, (0, -1), O + d(-90 + TH2), r"\theta_2", r=26)
    a.text(back, "pointer", pos="above")
    a.text((hit[0] - 0.02, 1.93), "card", pos="above")
    a.text((X0 + 0.08, Y0 + 0.08), "water", pos="above right")
    a.caption = "angles of refraction"

    # (b) the critical angle
    tank(b)
    s = np.array([X0, X0 / math.tan(math.radians(TW))])
    assert s[1] > Y0 + 0.2
    u_air = d(T_WALL)                           # the beam in the air goes up and to the right into the wall
    front = s - 0.15 * u_air
    back = pointer(b, front, u_air)
    ray(b, front, s, width=style.VECTOR, arrow=False)
    ray(b, s, O, width=style.VECTOR, at=0.25)
    ray(b, O, O + 1.35 * d(90 - T_OUT), width=style.CTRL)
    ray(b, O, np.array([X1, X0 / math.tan(math.radians(TW))]), width=style.CURVE, at=0.72)
    mark(b, O, (0, -1), s, r"\theta_\mathrm{c}", r=21)
    b.text(back, "pointer", pos="below")
    b.caption = "the critical angle"
