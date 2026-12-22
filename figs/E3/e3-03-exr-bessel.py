"""E3, Chapter 3, fig:lns-exr-bessel (exr:lns-bessel). An object O and a screen L = 500 mm apart, a converging lens with
f = 100 mm between them; lengths in mm, O at x = 0, the object 30 mm tall. The lens makes a sharp image on the screen
at s_o = L/2 -+ sqrt(L^2/4 - L f), that is at 138.2 mm (place 1) and 361.8 mm (place 2) from O (asserted), the distance
d = 223.6 mm apart. The two object distances are each other's image distances (asserted). The upper row shows the lens
at place 1 (m = -2.618, a large image), the lower row at place 2 (m = -0.382, a small image); in each row the other
place is drawn dashed. Two principal rays from the top of O meet at the top of each image.
"""

import math

import numpy as np

from _e3_03 import W, glass, magnification, ray, thin_image
from phb.figlib import figure, style
from phb.figlib import physics as ph

L, F, H = 500.0, 100.0, 30.0
ROOT = math.sqrt(L * L / 4 - L * F)
X1, X2 = L / 2 - ROOT, L / 2 + ROOT
assert round(X1, 1) == 138.2 and round(X2, 1) == 361.8
assert abs(thin_image(X1, F) - (L - X1)) < 1e-9 and abs(thin_image(X2, F) - (L - X2)) < 1e-9
assert abs(X1 - (L - X2)) < 1e-9
M1, M2 = magnification(X1, L - X1), magnification(X2, L - X2)
assert round(M1, 3) == -2.618 and round(M2, 3) == -0.382 and abs(M1 * M2 - 1) < 1e-9
D = X2 - X1
HALF = 45.0
Y2 = -140.0

ALT = ("An object arrow O on the left and a screen on the right, the distance L apart. In the upper drawing a lens "
       "stands at place 1, near the object, and makes a large image upside down on the screen. In the lower drawing "
       "the lens stands at place 2, near the screen, and makes a small image upside down. The two places are the "
       "distance d apart.")


def ghost(c, x, y, half):
    """The outline of the lens at the other place, dashed and grey."""
    b = 0.12 * half
    ys = np.linspace(-half, half, 41)
    right = [(x + b * (1 - (v / half) ** 2) + 0.02 * half, y + v) for v in ys]
    left = [(x - b * (1 - (v / half) ** 2) - 0.02 * half, y + v) for v in ys[::-1]]
    c.polygon(right + left, color="muted", width=style.CTRL, dash="dashed")


def row(c, y, x, xo, m, name):
    """One set-up, with its axis at the height y: the lens at x, the other place dashed at xo, the image on the
    screen with the magnification m."""
    c.segment((-15.0, y), (L + 15.0, y), color="muted", width=style.CTRL, dash="dash dot")
    c.region([(L, y - 85.0), (L + 7.0, y - 85.0), (L + 7.0, y + 38.0), (L, y + 38.0)], color="muted", k=0.6)
    pts = []
    b = 0.12 * HALF
    for v in np.linspace(-HALF, HALF, 41):
        pts.append((x + b * (1 - (v / HALF) ** 2) + 0.02 * HALF, y + v))
    for v in np.linspace(HALF, -HALF, 41):
        pts.append((x - b * (1 - (v / HALF) ** 2) - 0.02 * HALF, y + v))
    glass(c, pts)
    c.polygon(pts, color="ink", width=style.VECTOR)
    ghost(c, xo, y, HALF)
    p = np.array([0.0, y + H])
    top = np.array([L, y + m * H])
    q1 = np.array([x, y + H])
    d1 = np.array([x + F, y]) - q1
    assert abs((top - q1)[0] * d1[1] - (top - q1)[1] * d1[0]) < 1e-6 * np.hypot(*d1) * np.hypot(*(top - q1))
    ray(c, p, q1, width=style.VECTOR)
    ray(c, q1, top, width=style.VECTOR, at=0.4)
    q2 = np.array([x, y])
    ray(c, p, q2, width=style.VECTOR, at=0.6)
    ray(c, q2, top, width=style.VECTOR, at=0.4)
    c.arrow((0.0, y), p, color="ink", width=style.VECTOR)
    c.arrow((L, y), top, color="ink", width=style.VECTOR)
    c.label((0.0, y), "O", pos="below")
    c.label((x, y + HALF), name, pos="above")


@figure("e3-03-exr-bessel", size=(W(0.85), 2.6), alt=ALT)
def bessel(c):
    row(c, 0.0, X1, X2, M1, "1")
    row(c, Y2, X2, X1, M2, "2")
    c.text((L + 3.5, Y2 - 85.0), "screen", pos="below")
    ph.dimension(c, (0.0, 40.0), (L, 40.0), "L", offset=24.0)
    ph.dimension(c, (X1, Y2 - HALF - 3.0), (X2, Y2 - HALF - 3.0), "d", offset=-14.0)
