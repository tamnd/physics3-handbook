"""B1, Chapter 10, fig:col-lab-hose, Section 6 (the lab). The hose part seen from the side, roughly to scale in m.
A stick 1.00 m tall casts a shadow 2.14 m long, so the Sun stands at h = arctan(1.00/2.14) = 25.0 degrees. The eye
of the observer, 1.6 m up, looks at the top of the bow in the mist at 17.2 degrees above the horizontal (simulated).
The line from the Sun through the eye goes on 25.0 degrees below the horizontal toward the antisolar point. The
angle between the two lines is 17.2 + 25.0 = 42.2 degrees."""

import math

from phb.figlib import figure

ALT = ("A side view of flat ground. On the right a stick stands upright, and parallel arrows labelled sunlight come "
       "down from the upper right, one past its top to the ground, where its shadow is marked; the angle between the "
       "shadow and the line to the top of the stick is labelled h. In the middle an observer's eye looks left. A "
       "dashed horizontal line through the eye is labelled horizontal. A line from the eye rises to the left to "
       "the top of the bow in a shaded band labelled mist, at an angle labelled 17.2° above the horizontal. A line "
       "from the eye goes down to the left at the angle h below the horizontal, labelled toward the antisolar "
       "point. The angle between the two lines is labelled 42.2°.")

STICK, SHADOW = 1.00, 2.14
H = math.degrees(math.atan(STICK / SHADOW))
TOP = 17.2
assert round(STICK / SHADOW, 3) == 0.467 and round(H, 1) == 25.0 and round(TOP + H, 1) == 42.2
EYE = (0.0, 1.6)
XS = 3.6


def ray(a_deg, length):
    a = math.radians(a_deg)
    return (EYE[0] + length * math.cos(a), EYE[1] + length * math.sin(a))


@figure("b1-10-lab-hose", size=(5.2, 2.7), alt=ALT)
def lab_hose(c):
    c.region([(-6.4, 0), (-5.0, 0), (-5.0, 3.6), (-6.4, 3.6)], color="muted", k=0.85)
    c.text((-5.7, 3.6), "mist", pos="below", halo=True)
    c.segment((-6.6, 0), (4.6, 0), color="ink", width=1.0)
    c.segment((0, 0), EYE, color="ink", width=1.2)
    c.point(EYE, r=2.4)
    c.segment((XS, 0), (XS, STICK), color="ink", width=1.6)
    c.text((XS, 0.5 * STICK), "stick", pos="right")
    c.segment((XS - SHADOW, 0), (XS, 0), color="ink", width=3.0)
    c.text((XS - SHADOW / 2, 0), "shadow", pos="below")
    t = math.tan(math.radians(H))
    for x0 in (XS - SHADOW, XS - SHADOW - 0.9):  # the second ray passes over the stick
        c.arrow((x0 + 3.0, 3.0 * t), (x0 + 0.05, 0.05 * t), color="accent", width=0.8)
    c.text((XS - SHADOW + 3.9, 3.9 * t), "sunlight", pos="above left")
    c.angle((XS - SHADOW, 0), (XS, 0), (XS, STICK), label="h", r=28)
    c.segment(EYE, (-5.0, EYE[1]), color="muted", width=0.6, dash="dashed")
    c.text((-4.1, EYE[1]), "horizontal", pos="below")
    top = (-5.0, EYE[1] + 5.0 * math.tan(math.radians(TOP)))
    c.segment(EYE, top, color="accent", width=1.2)
    c.point(top, r=2.4, color="accent")
    c.text(top, "top of the bow", pos="above right", halo=True)
    g = EYE[1] / math.tan(math.radians(H))
    c.segment(EYE, (-g, 0), color="ink", width=0.8)
    c.segment((-g, 0), ray(180 + H, 5.5), color="ink", width=0.8, dash="dashed")
    c.text(ray(180 + H, 5.5), "toward the antisolar point", pos="below right")
    c.angle(EYE, top, (-1, EYE[1]), r=110)  # far out, where the wedge is wide
    c.text(ray(171.4, 4.0), "17.2°", pos="center")
    c.angle(EYE, top, ray(180 + H, 1), r=58)
    c.text(ray(192, 2.6), "42.2°", pos="center")  # outside the arc, clear of the horizontal
    c.angle(EYE, (-1, EYE[1]), ray(180 + H, 1), label="h", r=24)
    c.view(-6.7, 4.7, -1.2, 4.0)
