"""Q1, Chapter 3, fig:bbr-radiance. The definition of the spectral radiance: the power that leaves the area dA of
a surface into a narrow cone of solid angle dOmega at the angle theta from the normal. Seen along the cone, the
area looks smaller by cos theta.

The program checks the geometry: the segment of the projected area is perpendicular to the direction of the cone
and its length is the length of dA times cos theta.
"""

import math

from phb.figlib import WIDE, figure, style

TH = 40.0
L_A = 2.0
U = (math.sin(math.radians(TH)), math.cos(math.radians(TH)))
P = (-U[1], U[0])
assert abs(U[0] * P[0] + U[1] * P[1]) < 1e-12
PROJ = L_A * math.cos(math.radians(TH))
assert abs(PROJ - L_A * U[1]) < 1e-12

ALT = ("A short thick horizontal segment labelled d A lies on a grey band, the surface. A vertical arrow from its "
       "middle is the normal n. A thin cone, two red lines, leaves the middle of the segment toward the upper right,"
       " labelled d Omega; an arc labelled theta marks the angle between the normal and the cone. A dashed segment "
       "crosses the cone at a right angle to it, labelled d A cos theta: the area seen along the cone.")


@figure("q1-03-radiance", size=(WIDE, 2.4), alt=ALT)
def radiance(c):
    c.region([(-2.2, -0.35), (2.2, -0.35), (2.2, 0), (-2.2, 0)], color="muted", k=0.7)
    c.segment((-L_A / 2, 0), (L_A / 2, 0), color="ink", width=2.0)
    c.label((-L_A / 2, 0), r"\mathrm{d}A", pos="above left", size="small")
    c.arrow((0, 0), (0, 2.6), color="ink", width=style.VECTOR, label=r"\boldsymbol{n}", pos="left")
    d = 3.2
    half = 4.0
    for s in (-1, 1):
        a = math.radians(TH + s * half)
        c.segment((0, 0), (d * math.sin(a), d * math.cos(a)), color="accent", width=style.VECTOR)
    tip = (d * U[0], d * U[1])
    c.label(tip, r"\mathrm{d}\Omega", pos="above right", size="small")
    c.angle((0, 0), U, (0, 1), label=r"\theta", r=24.0)
    m = (1.15 * U[0], 1.15 * U[1])
    q0 = (m[0] - PROJ / 2 * P[0], m[1] - PROJ / 2 * P[1])
    q1 = (m[0] + PROJ / 2 * P[0], m[1] + PROJ / 2 * P[1])
    c.segment(q0, q1, color="ink", width=style.VECTOR, dash="dashed")
    c.label(q1 if q1[0] > q0[0] else q0, r"\mathrm{d}A\cos\theta", pos="right", size="small")
