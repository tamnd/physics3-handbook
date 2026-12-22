"""A1, Chapter 2, fig:ems-mis-far-side. The near side (the half toward the Earth, marked by a thick line on its limb)
and the far side of the Moon at new Moon, at first quarter and at full Moon, seen from the north with the Sun on the
right. The lit half of the Moon always faces the Sun: at new Moon the near side is dark and the far side fully lit;
at first quarter half of each is lit; at full Moon the near side is fully lit. Not to scale.
"""

import math

import numpy as np

import _a1_02 as k
from phb.figlib import WIDE, figure, style

RO, RE, RM = 1.45, 0.22, 0.3
MOONS = [(0, "new Moon", "below"), (90, "first quarter", "above left"), (180, "full Moon", "below")]

ALT = ("A view from the north, not to scale, with sunlight from the right. The Earth is in the middle and the Moon "
       "is drawn at three places: on the right at new Moon, at the top at first quarter, and on the left at full "
       "Moon. Each Moon has its right half, toward the Sun, lit and its left half dark. A thick line marks the half "
       "of each Moon that faces the Earth, the near side; the other half is the far side. At new Moon the near side "
       "is dark and the far side fully lit. At first quarter half of each is lit. At full Moon the near side is "
       "fully lit and the far side dark.")


@figure("a1-02-mis-far-side", size=(WIDE, 2.6), alt=ALT)
def mis_far_side(c):
    c.circle((0.0, 0.0), RO, color="muted", width=style.CONSTR, dash="dotted")
    k.moon_face(c, (0.0, 0.0), RE, 90.0, waxing=True)
    c.text((0.0, -RE), "Earth", pos="below", gap=3)
    for th, name, pos in MOONS:
        u = np.array([math.cos(math.radians(th)), math.sin(math.radians(th))])
        p = RO * u
        k.moon_face(c, p, RM, 90.0, waxing=True)
        a = th + 180                                         # the direction from the Moon to the Earth
        c.arc(p, RM, a - 90, a + 90, color="ink", width=2.6)
        w = np.array([-u[1], u[0]])
        c.segment(p - RM * w, p + RM * w, color="ink", width=style.CONSTR, dash="dashed")
        off = (0.0, -RM) if pos == "below" else (-0.7 * RM, 0.7 * RM)
        c.text(p + off, name, pos=pos, gap=4)
    q = RO * np.array([0.0, 1.0])
    c.text(q + (RM, -0.12), "near side", pos="right", gap=4, halo=True)
    c.text(q + (RM, 0.12), "far side", pos="right", gap=4, halo=True)
    for y in (1.35, 0.75, 0.15, -0.45, -1.05):
        c.arrow((3.0, y), (2.45, y), color="accent", width=0.7)
    c.text((3.0, 1.35), "sunlight", pos="above left", gap=4, color="accent")
    k.not_to_scale(c, (-2.2, -1.45), pos="right")
