"""E3, Chapter 2, fig:rfr-diamond. A section of a cut stone with a flat top and back faces at 40 degrees to the
horizontal. (a) Diamond, n = 2.42 (critical angle 24.4 degrees): a ray straight down meets the back faces at 40 and
60 degrees, is totally reflected twice and goes up at 20 degrees from the vertical; it leaves the top at 55.9 degrees.
(b) Glass, n = 1.52 (41.1 degrees): the ray meets the first back face at 40 degrees and leaves at 77.7 degrees from
the normal; a weak part (dashed) is reflected. All angles asserted.
"""

import math

import numpy as np

from _e3_02 import N_GLASS, W, glass, ray, snell
from phb.figlib import figure, style

N_DIAMOND = 2.42
BACK = 40.0
HW = 1.6
TB = math.tan(math.radians(BACK))
DEPTH = HW * TB
X0 = -0.5
STONE = [(-HW, 0.0), (HW, 0.0), (0.0, -DEPTH)]
NL = np.array([-math.sin(math.radians(BACK)), -math.cos(math.radians(BACK))])
NR = np.array([math.sin(math.radians(BACK)), -math.cos(math.radians(BACK))])
assert round(math.degrees(math.asin(1 / N_DIAMOND)), 1) == 24.4
assert round(math.degrees(math.asin(1 / N_GLASS)), 1) == 41.1


def reflect(d, n):
    return d - 2 * np.dot(d, n) * n


def refract(d, n, n1, n2):
    """The direction of the ray d that crosses the face with the outward normal n from n1 into n2."""
    ci = np.dot(d, n)
    r = n1 / n2
    k = 1 - r * r * (1 - ci * ci)
    return r * d + (math.sqrt(k) - r * ci) * n


def incidence(d, n):
    return math.degrees(math.acos(np.dot(d, n)))


P1 = np.array([X0, -TB * (X0 + HW)])
D0 = np.array([0.0, -1.0])
D1 = reflect(D0, NL)
t = (-TB * HW - P1[1] + TB * P1[0]) / (D1[1] - TB * D1[0])
P2 = P1 + t * D1
D2 = reflect(D1, NR)
P3 = P2 + (-P2[1] / D2[1]) * D2
D3 = refract(D2, np.array([0.0, 1.0]), N_DIAMOND, 1.0)
assert round(incidence(D0, NL)) == 40 and round(incidence(D1, NR)) == 60
assert round(math.degrees(math.atan2(D2[0], D2[1]))) == 20 and abs(P3[0]) < HW
assert round(math.degrees(math.atan2(D3[0], D3[1])), 1) == 55.9 == round(snell(20.0, N_DIAMOND, 1.0), 1)
DG = refract(D0, NL, N_GLASS, 1.0)
assert round(incidence(DG, NL), 1) == 77.7

ALT = ("Two drawings of the same section of a cut stone: a flat top and two back faces that meet in a point below, "
       "each at 40 degrees to the horizontal. (a) Diamond. A ray goes straight down through the top, is totally "
       "reflected at the left back face across to the right back face, is totally reflected there, and goes up to "
       "leave through the top, bent away from the vertical. (b) Glass. The same ray goes straight down, but at the "
       "left back face most of its light leaves the stone, bent away from the normal; a weak dashed ray is reflected "
       "inside.")


def stone(c):
    glass(c, STONE)
    c.polygon(STONE, color="ink", width=style.VECTOR)


@figure("e3-02-diamond", size=(W(0.9), 1.9), panels=2, alt=ALT)
def diamond(a, b):
    for c in (a, b):
        c.view(-2.2, 2.2, -2.15, 1.35)
        stone(c)
        ray(c, (X0, 1.1), (X0, 0.0), width=style.VECTOR)
        ray(c, (X0, 0.0), P1, width=style.VECTOR)
    ray(a, P1, P2, width=style.VECTOR)
    ray(a, P2, P3, width=style.VECTOR)
    ray(a, P3, P3 + 1.2 * D3, width=style.VECTOR)
    a.caption = r"diamond, $n = 2.42$"

    ray(b, P1, P1 + 1.1 * DG, width=style.VECTOR)
    ray(b, P1, P1 + 1.1 * D1, width=style.CTRL, dash="dashed")
    b.caption = r"glass, $n = 1.52$"
