"""E3, Chapter 3, fig:lns-exr-spoon (exr:lns-spoon). A spoon bowl of radius |R| = 3.0 cm, so |f| = 1.5 cm, and a face
30 cm away; lengths in cm near the mirror, the vertex at x = 0. Not to scale: the face is drawn nearer (with a break in
the axis), and the images are drawn 10 times taller than to scale beside the drawn face. F is left out: each
image lies close to it.
(a) The inside of the bowl is a concave mirror, f = +1.5 cm, C and F in front: s_i = 1.58 cm, m = -0.053 (asserted), a
small real image upside down, just beyond F. (b) The back of the bowl is a convex mirror, f = -1.5 cm, F and C behind:
s_i = -1.43 cm, m = +0.048 (asserted), a small virtual image, upright, between the mirror and F.
"""

import math

import numpy as np

from _e3_03 import W, axis, magnification, obj, thin_image
from phb.figlib import figure, style

RS, SO = 3.0, 30.0
FS = RS / 2
SI_A, SI_B = thin_image(SO, FS), thin_image(SO, -FS)
M_A, M_B = magnification(SO, SI_A), magnification(SO, SI_B)
assert round(SI_A, 2) == 1.58 and round(SI_B, 2) == -1.43
assert round(M_A, 3) == -0.053 and round(M_B, 3) == 0.048
XO, HO, GROW = -7.0, 1.4, 10.0

ALT = ("Two drawings of a spoon bowl, not to scale, with a face drawn as an arrow O far to the left. (a) The inside of "
       "the bowl is a concave mirror with its centre C in front. It gives a small real image I, upside down, in front "
       "of the mirror. (b) The back of the bowl is a convex mirror with its centre C behind it. It gives a small "
       "virtual image I, upright, behind the mirror.")


def mirror(c, centre, half, back):
    """An arc of the circle of radius RS about centre, up to the height `half`, facing the light from the left, with a
    thin tint on its back (back = +1 outside the circle, -1 inside)."""
    a = math.degrees(math.asin(half / RS))
    mid = 0.0 if centre[0] < 0 else 180.0
    t = np.radians(np.linspace(mid - a, mid + a, 61))
    r2 = RS + back * 0.1
    front = np.stack([centre[0] + RS * np.cos(t), RS * np.sin(t)], axis=1)
    rear = np.stack([centre[0] + r2 * np.cos(t), r2 * np.sin(t)], axis=1)
    c.region(list(front) + list(rear[::-1]), color="muted", k=0.6)
    c.path(front, color="ink", width=style.CURVE)


def broken_axis(c, x0, x1, xb):
    axis(c, x0, xb - 0.12)
    axis(c, xb + 0.12, x1)
    for x in (xb - 0.12, xb + 0.12):
        c.segment((x - 0.07, -0.18), (x + 0.07, 0.18), color="ink", width=style.VECTOR)


@figure("e3-03-exr-spoon", size=(W(0.85), 1.5), panels=2, ratios=(8.1, 11.0), alt=ALT)
def spoon(a, b):
    broken_axis(a, -7.6, 0.5, -4.6)
    mirror(a, (-RS, 0.0), 1.3, +1)
    obj(a, XO, HO)
    a.label((XO, 0.0), "O", pos="below")
    obj(a, SI_A * -1, GROW * M_A * HO)
    a.label((-SI_A, 0.0), "I", pos="above")
    a.point((-RS, 0.0), "C", pos="below")
    a.caption = "inside"

    broken_axis(b, -7.6, 3.4, -4.6)
    mirror(b, (RS, 0.0), 1.3, -1)
    obj(b, XO, HO)
    b.label((XO, 0.0), "O", pos="below")
    obj(b, -SI_B, GROW * M_B * HO, virtual=True)
    b.label((-SI_B, GROW * M_B * HO), "I", pos="above")
    b.point((RS, 0.0), "C", pos="below")
    b.caption = "back"
