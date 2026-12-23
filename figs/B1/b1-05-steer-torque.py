"""B1, Chapter 5, fig:bik-steer-torque, Section 3 (the torques on the front wheel). (a) The front wheel from behind,
leaning to the left by phi (drawn at 20 degrees). The vertical force F_N,F of the ground at the contact point has the
part F_N,F sin(phi) at right angles to the plane of the wheel, to the right, and the part F_N,F cos(phi) in the plane
(dashed, not labelled). (b) The front wheel from above, straight ahead, with the front up. The steering axis passes
the normal trail c_n ahead of the contact point, so the push to the right at the contact point turns the front of
the wheel to the left (the curved arrow). The normal trail is drawn larger than to scale."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_05 import rot

PHI = 20.0
F = 0.9
UP = rot((0, 1), PHI)                       # the plane of the wheel, from the contact up
SIDE = rot((1, 0), PHI)                     # at right angles to it, to the right
PERP = F * math.sin(math.radians(PHI)) * SIDE
ALONG = F * math.cos(math.radians(PHI)) * UP
assert np.allclose(PERP + ALONG, (0, F)) and PERP[0] > 0
CN = 0.16

ALT = ("Two frames. a: a wheel seen from behind, leaning to the left from a dashed vertical line by the angle phi, "
       "on a hatched ground. From the contact point an arrow labelled F N F points straight up. A dashed arrow "
       "along the wheel and a dashed arrow at right angles to it, to the right, labelled F N F sine phi, add up to "
       "it. b: the same wheel seen from above, a thick vertical bar with the word front above it. A circle with a "
       "dot, labelled steering axis, is a short distance c n ahead of the contact point. From the contact point an "
       "arrow points to the right, and a curved arrow at the front of the wheel points to the left.")


@figure("b1-05-steer-torque", size=(4.5, 2.4), panels=2, alt=ALT)
def steer_torque(a, b):
    a.caption = "from behind"
    ph.ground(a, -0.55, 0.55, 0.0)
    w = [(-0.025, 0.0), (0.025, 0.0), (0.025, 0.7), (-0.025, 0.7)]
    a.path([rot(p, PHI) for p in w], color="muted", closed=True, fill="white", width=0.8)
    a.path([rot((0, 0.7), PHI), rot((0, 1.0), PHI)], color="muted", width=1.2)
    a.helper((0, 0), (0, 1.15))
    a.angle((0, 0), (0, 1), UP, label=r"\phi", r=40)
    ph.force(a, (0, 0), (0, F), r"F_\mathrm{N,F}", kind="normal", pos="right")
    ph.force(a, (0, 0), ALONG, None, kind="normal", dash="dashed")
    ph.force(a, (0, 0), PERP, r"F_\mathrm{N,F}\sin\phi", kind="normal", dash="dashed", pos="above right")
    a.helper(PERP, (0, F))
    a.helper(ALONG, (0, F))
    a.point((0, 0), r=2.0)
    a.view(-0.6, 0.75, -0.2, 1.25)

    b.caption = "from above"
    b.path([(0, -0.4), (0, 0.4)], color="muted", width=3.0)
    ax = np.array([0.0, CN])
    b.circle(ax, 0.035, color="ink", fill="white", width=0.8)
    b.point(ax, r=1.2)
    b.text(ax + (0.06, 0.0), "steering axis", pos="right")
    b.point((0, 0), r=2.0)
    ph.force(b, (0, 0), (0.32, 0), None, kind="normal")
    ph.dimension(b, (0, 0), ax, r"c_\mathrm{n}", offset=0.12)
    b.arc(ax, 0.22, 60, 120, color="ink", width=0.9, arrow="->")
    b.text((0, 0.45), "front", pos="above")
    b.view(-0.5, 0.95, -0.5, 0.65)
