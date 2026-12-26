"""R1, Chapter 3, fig:tdl-opening. A cosmic-ray shower, drawn to scale in height.

A proton hits a nucleus of the air 15 km above the ground. Four charged pions leave the collision and decay after a
short way into muons, which fly on down to the ground and a detector. The short bar beside the collision is 660 m on
the same scale: the distance c tau_mu that light covers in the mean life of a muon at rest, 2.197 us (_r1_03).
"""

import math

from _r1_03 import C, H_AIR, TAU_MU

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

S = 0.17                          # inches of drawing per km
TOP = S * H_AIR / 1e3             # the height of the collision in the drawing
CT = S * C * TAU_MU / 1e3         # the bar c tau_mu in the drawing
X0 = 1.6                          # the collision across
ANGLES = (-13.0, -5.0, 4.0, 11.0) # degrees from the vertical, the directions of the pions
PION = 0.32                       # the length of a pion track in the drawing
assert round(TOP, 2) == 2.55 and round(C * TAU_MU) == 659

ALT = ("A side view of the air above the ground, with heights to scale. Near the top, 15 kilometres up, a proton "
       "coming in from the upper left hits a nucleus of the air. Four short tracks of charged pions spread down from "
       "the collision, and each ends where its pion decays into a muon. Four long muon tracks continue down, spreading "
       "a little, to the ground, where some of them pass through a detector. A dimension line on the left marks the "
       "15 kilometres. Beside the collision a short thick bar, about a twentieth of that height, marks 660 metres, "
       "the distance light covers in the mean life of a muon at rest, 2.2 microseconds.")


@figure("r1-03-opening", size=(FULL, 3.1), alt=ALT)
def opening(c):
    ph.ground(c, -0.2, 3.6, 0.0)
    c.rounded_rect(X0 - 0.3, 0.0, X0 + 0.3, 0.14, 0.03, color="ink", width=ph.PART, fill="white")
    c.text((X0 + 0.3, 0.07), "detector", pos="right", gap=4)
    # the proton and the collision
    c.arrow((X0 - 0.75, TOP + 0.45), (X0 - 0.05, TOP + 0.03), color="ink", width=style.VECTOR)
    c.text((X0 - 0.75, TOP + 0.45), "proton", pos="left", gap=3)
    c.point((X0, TOP), color="ink", r=3.0)
    c.text((X0, TOP), "nucleus of the air", pos="above right", gap=5)
    # the pions and the muons
    for k, a in enumerate(ANGLES):
        u = (math.sin(math.radians(a)), -math.cos(math.radians(a)))
        d = (X0 + PION * u[0], TOP + PION * u[1])
        c.segment((X0, TOP), d, color="ink", width=style.CONSTR)
        c.point(d, color="ink", r=1.6)
        t = d[1] / -u[1]
        c.arrow(d, (d[0] + t * u[0], 0.03), color="accent", width=style.VECTOR)
        if k == 0:
            c.label((X0 + 0.6 * PION * u[0], TOP + 0.6 * PION * u[1]), r"\pi", pos="left", gap=3)
            c.label((d[0] + 0.45 * t * u[0], d[1] + 0.45 * t * u[1]), r"\mu", pos="left", color="accent", gap=3)
    # the height and the distance light covers in one mean life
    ph.dimension(c, (0.25, 0.0), (0.25, TOP), r"15\ \mathrm{km}")
    xb = X0 + 1.5
    c.segment((xb, TOP), (xb, TOP - CT), color="accent", width=3.0)
    c.label((xb + 0.05, TOP - CT / 2), r"c\tau_\mu = 660\ \mathrm{m}", pos="right", color="accent")
