"""Q1, Chapter 10, fig:stg-precession. Precession of an orbital moment about a field B along z (eq:stg-torque-l,
eq:stg-larmor). L has the length 2.0 and makes the angle theta = 35 degrees with B; mu points the opposite way (drawn
with the length 1.2). The tip of L moves on the circle of radius 2.0 sin(theta) at the height 2.0 cos(theta), drawn as a
dashed ellipse seen from slightly above. For an electron, dL/dt = gamma B x L with gamma = e/(2 m_e) > 0, so the tip
moves counterclockwise as seen from above: at the right end of the ellipse it goes away from the viewer, onto the far
(upper) half of the ellipse.
"""

import math

from phb.figlib import figure, style

ALT = ("A vertical arrow labelled B points up. From a point at its foot an arrow labelled L leans up and to the right "
       "at about 35 degrees from the vertical, and a shorter arrow labelled mu points the opposite way, down and to "
       "the left. A dashed ellipse around the vertical axis passes through the tip of L, with a small arrow on it "
       "showing the direction of the precession and the label omega L. A small arrow at the tip of L, tangent to the "
       "ellipse, is labelled dL/dt. An arc between B and L is labelled theta.")

LL, TH = 2.0, math.radians(35)
R, H, FLAT = LL * math.sin(TH), LL * math.cos(TH), 0.28


def on(t):
    return (R * math.cos(t), H + FLAT * R * math.sin(t))


@figure("q1-10-precession", size=(3.4, 3.2), alt=ALT)
def precession(c):
    c.arrow((0, 0), (0, 2.75), color="ink", width=style.VECTOR, label=r"\mathbf{B}", pos="left")
    c.path([on(2 * math.pi * i / 120) for i in range(120)], closed=True, color="muted", width=style.CTRL,
           dash="dashed")
    tip = on(0.0)
    c.arrow((0, 0), tip, color="ink", width=style.CURVE, label=r"\mathbf{L}", pos="right", at=0.6)
    c.arrow((0, 0), (-0.6 * tip[0], -0.6 * tip[1]), color="accent", width=style.CURVE,
            label=r"\boldsymbol{\mu}", pos="left")
    c.path([on(0.05 + 0.6 * i / 12) for i in range(13)], color="ink", width=style.VECTOR, arrow="->")
    c.label(on(0.65), r"\mathrm{d}\mathbf{L}/\mathrm{d}t", pos="above right", gap=2)
    c.path([on(math.pi + 0.3 + 0.7 * i / 12) for i in range(13)], color="muted", width=style.VECTOR, arrow="->")
    c.label(on(math.pi + 0.65), r"\omega_\mathrm{L}", pos="below", color="ink", gap=3)
    c.arc((0, 0), 0.75, 90 - math.degrees(TH), 90, color="ink", width=style.CTRL)
    a = math.radians(90 - math.degrees(TH) / 2)
    c.label((0.75 * math.cos(a), 0.75 * math.sin(a)), r"\theta", pos="above right", gap=1)
    c.point((0, 0), color="ink", r=1.4)
