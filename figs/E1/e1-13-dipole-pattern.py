"""E1, Chapter 13, fig:emw-dipole-pattern. The far-field intensity of a short dipole against the direction.

In the plane of the rod the intensity goes as sin^2(theta), theta from the rod, drawn as the distance from the
centre: two round lobes, left and right, that touch at the centre. In space it is a ring with no hole. The arrows
show E, at a right angle to the line of sight and in the plane of the rod, with lengths proportional to sin(theta),
the amplitude.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style

TH = np.linspace(0, 2 * math.pi, 361)
PAT = np.stack([np.sin(TH) ** 2 * np.sin(TH), np.sin(TH) ** 2 * np.cos(TH)], axis=1)   # theta from the vertical
assert abs(max(np.hypot(PAT[:, 0], PAT[:, 1])) - 1) < 1e-6
assert abs(math.sin(math.radians(45)) ** 2 - 0.5) < 1e-12          # half the intensity at 45 degrees

R_ARROWS = 1.35
ANGLES = (30, 60, 90, 120, 150)

ALT = ("A short vertical rod at the centre. Around it, a curve made of two round lobes, one to the left and one to "
       "the right, that touch at the rod and reach farthest straight out to the sides; the curve has zero size "
       "straight above and below the rod. Outside the curve, on the right, arrows at angles of 30, 60, 90, 120 and "
       "150 degrees from the top show E at right angles to the line from the rod, longest at 90 degrees. An angle "
       "theta is marked from the rod's axis.")


@figure("e1-13-dipole-pattern", size=(WIDE * 0.9, 2.5), aspect="equal", alt=ALT)
def dipole_pattern(c):
    c.view(-1.75, 1.95, -1.6, 1.6)
    c.region(PAT, color="series1", k=0.82)
    c.curve(PAT, color="series1")
    c.segment((0, -1.55), (0, 1.55), color="muted", width=style.CONSTR, dash="dashed")
    c.segment((0, -0.18), (0, 0.18), color="ink", width=style.CURVE)
    for a in ANGLES:
        t = math.radians(a)
        p = np.array([R_ARROWS * math.sin(t), R_ARROWS * math.cos(t)])
        e = np.array([math.cos(t), -math.sin(t)]) * 0.32 * math.sin(t)       # along theta-hat
        c.arrow(p - e, p + e, color="ink", width=style.VECTOR)
    c.label((R_ARROWS * math.sin(math.radians(90)), 0) + np.array([0, -0.32]), "\\mathbf{E}", pos="right")
    t = math.radians(60)
    c.segment((0, 0), (1.15 * math.sin(t), 1.15 * math.cos(t)), color="muted", width=style.CONSTR)
    c.angle((0, 0), (math.sin(t), math.cos(t)), (0, 1), label="\\theta", r=16)
