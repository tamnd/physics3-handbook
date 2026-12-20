"""M1, Chapter 12, fig:pendulum-force. The model of the home lab lab:spherical-pendulum: why the force is central.

(a) The pendulum from the side: the string of length l from the support S to the bob, at the angle phi to the
vertical, the bob at the horizontal distance r from the vertical through the rest point O, and the height h = l cos phi
of the support above the bob. (b) The forces on the bob tip to tail: the weight m g and the tension F_T add up to a
horizontal force F toward the vertical through O. The vertical parts balance, F_T cos phi = m g, so
F = m g tan phi = m g r / h, and the triangle of the forces is similar to the triangle S, bob, foot of h. For a small
swing h is close to l, and F = (m g / l) r. The drawing uses phi = 25 degrees, larger than in the lab, so that the
triangle is easy to see. The program checks the sum of the forces and the size of the error of h = l for the lab:
at r = 10 cm with l = 70 cm, the force m g r / h is 1.0 percent larger than m g r / l.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PHI = math.radians(25)          # the angle of the drawing
ELL = 2.0                       # the length of the string in the units of the drawing
MG = 1.4                        # the weight in the units of the drawing
B = np.array([ELL * math.sin(PHI), -ELL * math.cos(PHI)])
H = ELL * math.cos(PHI)
FT = MG / math.cos(PHI) * np.array([-math.sin(PHI), math.cos(PHI)])     # the tension, along the string toward S
F = np.array([0.0, -MG]) + FT
assert abs(F[1]) < 1e-12 and abs(-F[0] - MG * B[0] / H) < 1e-12         # F = m g r / h, horizontal, toward the axis

# The lab: l = 70 cm, the bob at r = 10 cm from O.
L_LAB, R_LAB = 0.70, 0.10
ERR = L_LAB / math.sqrt(L_LAB ** 2 - R_LAB ** 2) - 1
assert abs(ERR - 0.0104) < 5e-4

ALT = ("Two panels. Left: a pendulum from the side. A string of length l hangs from a support S at an angle phi to "
       "the dotted vertical line through the rest point O. The bob is a distance r to the side of that line and a "
       "height h below S. Right: the forces on the bob drawn tip to tail. The weight m g points down, the tension "
       "F_T goes from its tip back along the string, and their sum F is a horizontal arrow toward the vertical "
       "line. The angle phi appears again in this triangle.")


@figure("m1-12-pendulum-force", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def pendulum_force(pa, pb):
    pa.view(-0.75, 1.35, -2.35, 0.35)
    ph.ceiling(pa, -0.45, 0.45, 0.0)
    pa.segment((0, 0), (0, -2.2), color="muted", width=style.CONSTR, dash="dotted")
    t = np.radians(np.linspace(-90, -90 + math.degrees(PHI), 30))
    pa.path(np.column_stack([ELL * np.cos(t), ELL * np.sin(t)]), color="muted", width=style.CONSTR, dash="dashed")
    pa.segment((0, 0), B, color="ink", width=style.VECTOR)
    pa.segment((0, B[1]), B, color="ink", width=style.CONSTR, dash="dashed")
    pa.right_angle((0, B[1]), (0, 0), B)
    pa.angle((0, 0), (0, -1), B, r"\varphi", r=22)
    ph.ball(pa, B, 0.1)
    pa.point((0, 0), "S", pos="below left", r=1.2)
    pa.point((0, -ELL), "O", pos="left", r=1.7)
    pa.label(B / 2, r"\ell", pos="below right")
    pa.label((B[0] / 2, B[1]), "r", pos="above")
    ph.dimension(pa, (0, 0), (0, B[1]), "h", offset=-0.35)
    pa.caption = "the pendulum"

    pb.view(-1.2, 1.0, -2.0, 0.35)
    p0 = np.zeros(2)
    q = ph.force(pb, p0, (0, -MG), "m g", kind="weight", pos="right")
    r = ph.force(pb, q, FT, "F_T", kind="tension", at=0.55, pos="below left")
    pb.arrow(p0, r, color="ink", width=ph.FORCE, label=r"\mathbf{F}", at=0.5, pos="above")
    pb.right_angle(p0, q, r, s=7)
    pb.angle(q, p0, r, r"\varphi", r=22)
    pb.point(p0, r=2.4)
    pb.label((-0.25, -1.62), r"F = m g\,r/h \approx m g\,r/\ell", pos="below")
    pb.caption = "the forces on the bob"
