"""A1, Chapter 2, fig:ems-phases-orbit. The Earth and eight places of the Moon on its orbit, seen from above the north
pole, with sunlight from the right, and outside the orbit the Moon at each place as it looks from the Earth (from
Vietnam, in the north: the waxing Moon lit on the right).

The Moon at the angle E anticlockwise from the direction of the Sun (the elongation) has the phase angle 180 - E
(the Sun is far, so its rays are parallel), and moon_face of _a1_02 draws it with the lit fraction (1 + cos psi)/2.
Each Moon on the orbit has its right half lit. Not to scale.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import FULL, figure, style

RO = 1.0          # the radius of the orbit, in the units of the drawing
RF = 1.62         # the radius of the ring of the faces seen from the Earth
R_EARTH, R_ORB, R_FACE = 0.2, 0.085, 0.165
PHASES = [(0, "new Moon"), (45, "waxing crescent"), (90, "first quarter"), (135, "waxing gibbous"),
          (180, "full Moon"), (225, "waning gibbous"), (270, "last quarter"), (315, "waning crescent")]


def phase_angle(theta: float) -> tuple[float, bool]:
    """The phase angle and the waxing flag of the Moon at the angle theta (degrees, anticlockwise from the Sun)."""
    e = theta if theta <= 180 else 360 - theta
    return 180.0 - e, theta < 180


for th, _ in PHASES:
    psi, _w = phase_angle(th)
    lit = k.lit_fraction(psi)
    assert abs(lit - {0: 0, 45: 0.146, 90: 0.5, 135: 0.854, 180: 1}[min(th, 360 - th)]) < 0.001

ALT = ("A view from far above the north pole of the Earth, not to scale, with sunlight coming from the right. The "
       "Earth is in the middle, its right half lit, and the Moon is drawn at eight places on a circle around it, "
       "each with its right half lit. Arrows show that the Moon moves anticlockwise. Outside the circle, the Moon at "
       "each place is drawn as it looks from the Earth, from Vietnam: dark at new Moon, on the side of the Sun; "
       "a waxing crescent lit on the right; a half Moon lit on the right at first quarter, at the top; a waxing "
       "gibbous Moon; the whole disc lit at full Moon, on the side away from the Sun; a waning gibbous Moon; a half "
       "Moon lit on the left at last quarter, at the bottom; and a waning crescent lit on the left.")


@figure("a1-02-phases-orbit", size=(FULL, 3.45), alt=ALT)
def phases_orbit(c):
    c.circle((0, 0), RO, color="muted", width=style.CONSTR)
    for a0 in (20, 110, 200, 290):
        c.arc((0, 0), RO, a0, a0 + 14, color="ink", width=style.VECTOR, arrow="->")
    k.moon_face(c, (0, 0), R_EARTH, 90.0, waxing=True)
    c.text((0, -R_EARTH), "Earth", pos="below", gap=3, halo=True)
    for th, name in PHASES:
        u = np.array([math.cos(math.radians(th)), math.sin(math.radians(th))])
        k.moon_face(c, RO * u, R_ORB, 90.0, waxing=True)              # seen from above: the right half lit
        psi, waxing = phase_angle(th)
        p = RF * u
        k.moon_face(c, p, R_FACE, psi, waxing=waxing)
        c.segment((RO + R_ORB + 0.05) * u, (RF - R_FACE - 0.05) * u, color="muted", width=style.CONSTR,
                  dash="dotted")
        c.text(p + (R_FACE + 0.02) * u, name, pos=float(th), gap=3)
    for y in (1.5, 0.9, 0.3, -0.3, -0.9, -1.5):
        c.arrow((3.35, y), (2.75, y), color="accent", width=0.7)
    c.text((3.05, 1.5), "sunlight", pos="above", gap=4, color="accent")
    c.text((-3.1, 1.95), "seen from above the north pole", pos="right", color="mutedtext")
    k.not_to_scale(c, (-3.1, -1.95), pos="right")
