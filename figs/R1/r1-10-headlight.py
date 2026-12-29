"""R1, Chapter 10, fig:dop-headlight. Twelve rays that a source sends 30 degrees apart in its own frame S', drawn in
two frames (eq:dop-aberration, eq:dop-aberration-sin, eq:dop-headlight).

(a) The frame of the source: the rays at theta' = 0, 30, ..., 330 degrees. The two at 90 and 270 degrees, in the
accent colour, split the light into a front half and a back half.
(b) The frame S in which the source moves along +x at 0.8c (gamma = 5/3). Each ray turns to
cos(theta) = (cos(theta') + beta)/(1 + beta cos(theta')), with sin(theta) of the sign of sin(theta'): the rays of
0, 30, 60, 90, 120, 150 and 180 degrees go to 0, 10.2, 21.8, 36.9, 60.0, 102.4 and 180 degrees, and the lower half
by symmetry. The rays from 90 degrees lie at 36.9 degrees, where sin(theta_h) = 1/gamma = 0.6, and the shaded cone
between them holds the front half of the light.
"""

import math

from phb.figlib import FULL, figure, style

B = 0.8
G = 1 / math.sqrt(1 - B * B)
PRIME = [30.0 * k for k in range(12)]


def turned(deg):
    """The angle in S, in degrees from -180 to 180, of a ray at deg in S'."""
    t = math.radians(deg)
    c = (math.cos(t) + B) / (1 + B * math.cos(t))
    s = math.sin(t) / (G * (1 + B * math.cos(t)))
    assert abs(c * c + s * s - 1) < 1e-12
    return math.degrees(math.atan2(s, c))


LAB = [turned(d) for d in PRIME]
assert [round(v, 1) for v in LAB[:7]] == [0.0, 10.2, 21.8, 36.9, 60.0, 102.4, 180.0]
assert all(abs(LAB[12 - k] + LAB[k]) < 1e-9 for k in range(1, 6))
TH = math.degrees(math.asin(1 / G))
assert abs(TH - LAB[3]) < 1e-9 and round(TH, 1) == 36.9

ALT = ("Two drawings side by side. In the first, the frame of the source, twelve arrows of equal length leave a dot "
       "in directions 30 degrees apart, like the spokes of a wheel. The two arrows straight up and straight down are "
       "in the accent colour, and the one straight up is labelled 90 degrees. In the second, the frame in which the "
       "source moves to the right at 0.8 c, as an arrow below it shows, the arrows crowd toward the right. The two "
       "accent arrows now point up and down at 36.9 degrees from the direction of motion, labelled 36.9 degrees, and "
       "the shaded cone between them holds five more arrows. Behind the source the arrows are far apart.")


def rays(c, angles):
    for k, d in enumerate(angles):
        t = math.radians(d)
        col = "accent" if k in (3, 9) else "ink"
        c.path([(0.0, 0.0), (math.cos(t), math.sin(t))], color=col, width=style.VECTOR, arrow="->")
    c.point((0.0, 0.0), color="ink", r=2.2)


@figure("r1-10-headlight", size=(FULL, 2.5), panels=2, alt=ALT)
def headlight(a, b):
    for c in (a, b):
        c.view(-1.35, 1.35, -1.45, 1.3)
    rays(a, PRIME)
    a.text((0.0, 1.0), "90°", pos="above", gap=3, color="accent")
    t = math.radians(TH)
    n = 40
    cone = [(0.0, 0.0)] + [(math.cos(-t + 2 * t * i / n), math.sin(-t + 2 * t * i / n)) for i in range(n + 1)]
    b.region(cone, color="accent", k=0.8)
    rays(b, LAB)
    b.text((math.cos(t), math.sin(t)), "36.9°", pos="above right", gap=3, color="accent")
    b.path([(-0.35, -1.2), (0.35, -1.2)], color="ink", width=style.VECTOR, arrow="->")
    b.label((0.35, -1.2), "0.8c", pos="right", gap=3)
    a.caption = "the frame of the source"
    b.caption = "the source moves at $0.8c$"
