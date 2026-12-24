"""B1, Chapter 10, fig:col-exr-shell, exr:col-air-mass. The geometry of eq:col-air-mass: the Earth of radius R = 3
and a shell of air of height H = 1 (units of the drawing, far thicker than to scale), the observer A on top, and a
ray at z = 60 degrees from the vertical that enters the shell at B after the path s. The triangle OAB gives
(R + H)^2 = R^2 + s^2 + 2 R s cos z."""

import math

from phb.figlib import figure

ALT = ("Two arcs of circles about a centre O at the bottom: the inner arc is the ground and the outer arc the top "
       "of the air. A point A sits on top of the inner arc. A line from O to A is labelled R and continues up as a "
       "dashed line. A line from A goes up to the right and meets the outer arc at B; it is labelled s, and the "
       "angle between it and the dashed line is labelled z. A line from O to B is labelled R + H.")

R, H, Z = 3.0, 1.0, 60.0
cz = math.cos(math.radians(Z))
S = -R * cz + math.sqrt((R * cz) ** 2 + 2 * R * H + H * H)
A = (0.0, R)
B = (S * math.sin(math.radians(Z)), R + S * cz)
assert abs(math.hypot(*B) - (R + H)) < 1e-12


def arc(r):
    return [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in range(25, 156, 2)]


@figure("b1-10-exr-shell", size=(3.6, 2.9), alt=ALT)
def shell(c):
    c.region(arc(R + H) + arc(R)[::-1], color="accent", k=0.85)
    c.curve(arc(R), color="ink", width=1.2)
    c.curve(arc(R + H), color="muted", width=0.8)
    c.point((0, 0), "O", pos="below")
    c.segment((0, 0), A, color="ink", width=0.8)
    c.label((0, R / 2), "R", pos="left")
    c.segment(A, (0, R + 1.5), color="muted", width=0.6, dash="dashed")
    c.segment((0, 0), B, color="ink", width=0.8)
    c.label((B[0] / 2, B[1] / 2), "R + H", pos="right")
    c.segment(A, B, color="accent", width=1.3)
    c.label(((A[0] + B[0]) / 2, (A[1] + B[1]) / 2), "s", pos="below right")
    c.point(A, "A", pos="below left")
    c.point(B, "B", pos="right")
    c.angle(A, B, (0, R + 1.5), label="z", r=16)
    c.view(-3.9, 3.9, -0.4, R + 1.6)
