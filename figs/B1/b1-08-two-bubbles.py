"""B1, Chapter 8, fig:srf-two-bubbles, Section 2 (two bubbles joined). Two soap bubbles on the two ends of one tube
with a tap in the middle, in cm. Before: radii 1 cm and 2 cm, with the pressure steps 4 gamma / R of eq:srf-bubble,
14.8 Pa and 7.4 Pa for soap water with gamma = 0.0370 N/m. After the tap opens the small bubble empties into the
large one, until it is a cap on the end of its tube, curved with the radius of the large bubble. The volume of the
air is kept; the asserts check the two steps."""

import math

from phb.figlib import figure

ALT = ("Two drawings of a straight tube with a tap in its middle and a soap bubble on each end. Before: the bubble "
       "on the left has a radius of 1 cm and the label 14.8 Pa; the bubble on the right has a radius of 2 cm and "
       "the label 7.4 Pa. An arrow labelled air points along the tube from the small bubble to the large one. "
       "After: the left end of the tube has only a thin, nearly flat cap, and the bubble on the right is a little "
       "larger than before.")

GAMMA = 0.0370
R1, R2 = 1.0, 2.0                       # cm
DP1, DP2 = 4 * GAMMA / (R1 / 100), 4 * GAMMA / (R2 / 100)
assert round(DP1, 1) == 14.8 and round(DP2, 1) == 7.4
A = 0.22                                # cm, the outer radius of the tube
L = 1.1                                 # cm, half the length of the tube
R2B = ((R1 ** 3 + R2 ** 3)) ** (1 / 3)  # the large bubble after, with all the air (the cap holds almost none)


def bubble(c, end, r, side):
    """A bubble of radius r on the end x = end of the tube, on the side -1 (left) or +1 (right)."""
    d = math.sqrt(r * r - A * A)
    cx = end + side * d
    c.circle((cx, 0.0), r, color="accent", width=1.0, fill="accent!12")
    return cx


def tube(c):
    c.region([(-L, -A), (L, -A), (L, A), (-L, A)], color="muted", k=0.85)
    c.segment((-L, A), (L, A), color="ink", width=0.9)
    c.segment((-L, -A), (L, -A), color="ink", width=0.9)
    c.circle((0.0, 0.0), 0.32, color="ink", width=0.9, fill="white")
    c.segment((0.0, 0.32), (0.0, 0.75), color="ink", width=1.2)
    c.segment((-0.25, 0.75), (0.25, 0.75), color="ink", width=1.2)


@figure("b1-08-two-bubbles", size=(4.4, 1.9), panels=2, alt=ALT)
def two_bubbles(a, b):
    c1 = bubble(a, -L, R1, -1)
    c2 = bubble(a, L, R2, 1)
    tube(a)
    a.text((c1, R1), "14.8 Pa", pos="above")
    a.text((c2, R2), "7.4 Pa", pos="above")
    a.text((c1, -R1), "1 cm", pos="below")
    a.text((c2, -R2), "2 cm", pos="below")
    a.arrow((-0.9, -0.55), (0.9, -0.55), color="ink", width=1.0)
    a.text((-0.1, -0.6), "air", pos="below")
    a.text((0.0, 0.75), "tap", pos="above")
    a.text((-2.6, 2.3), "before", pos="right")
    a.view(-3.3, 5.5, -2.6, 2.7)

    rc = R2B
    h = rc - math.sqrt(rc * rc - A * A)
    b.path([(-L - h * (1 - (y / A) ** 2), y) for y in [A * (k / 20 - 1) for k in range(41)]], color="accent",
           width=1.0)
    c2 = bubble(b, L, rc, 1)
    tube(b)
    b.text((0.0, 0.75), "tap", pos="above")
    b.text((-2.6, 2.3), "after", pos="right")
    b.view(-3.3, 5.5, -2.6, 2.7)
