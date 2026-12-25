"""E3, Chapter 8, fig:coh-exr-array. Two telescopes of a stellar interferometer such as CHARA (exr:coh-chara), not to
scale.

The telescopes stand on the ground a distance B apart (drawn B = 3.0 units). The light of a star arrives as parallel
rays at the angle theta from overhead (drawn theta = 25 degrees), along d = (sin theta, -cos theta) on the page. The
plane wavefront through the left telescope, P1, reaches the right one, P2, after the extra path d . (P2 - P1) =
B sin theta; the figure draws the wavefront dashed from P1 to its foot F = P2 - B sin theta d on the ray to P2, at a
right angle to the rays, and marks F to P2 as B sin theta (asserted: F - P1 is at a right angle to d). The beam of
each telescope runs along the ground to the combiner between them; the beam of the left telescope, which arrives
first, passes a delay line on the way: two fixed mirrors at 45 degrees send it down to a pair of mirrors on a cart
that moves (the double arrow) and back up, which adds twice the move of the cart to its path.
"""

import math

import numpy as np

from _e3_07 import W, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

B = 3.0
TH = 25.0
D = np.array([math.sin(math.radians(TH)), -math.cos(math.radians(TH))])
P1 = np.array([0.0, 0.42])             # the centre of the left telescope
P2 = P1 + (B, 0.0)
EXTRA = float(D @ (P2 - P1))
F = P2 - EXTRA * D
YB = 0.12                              # the drawn height of the beams along the ground
XDL = (0.55, 0.85)                     # the drawn x of the two arms of the delay line
YCART = -0.75                          # the drawn y of the cart
XC = 2.0                               # the drawn x of the combiner

assert abs(EXTRA - B * math.sin(math.radians(TH))) < 1e-12
assert abs(float((F - P1) @ D)) < 1e-12

ALT = ("A sketch, not to scale, of two telescopes on the ground a distance B apart. Parallel rays of a star come down "
       "from the upper left at the angle theta from overhead. A dashed wavefront, at a right angle to the rays, runs "
       "from the left telescope up to the ray of the right telescope, and the last part of that ray, of length B sin "
       "theta, is marked: the light reaches the right telescope later by this path. The beam of each telescope runs "
       "along the ground to a combiner between them. On the way the beam of the left telescope passes a delay line: "
       "it goes down to a pair of mirrors on a moving cart and back up, which adds path to it.")


def scope(c, p, d):
    """A telescope: a tube centred at p pointing along -d (towards the star), on a small stand."""
    u = -np.asarray(d, float)
    n = np.array([-u[1], u[0]])
    h, r = 0.24, 0.08
    c.path([p - h * u - r * n, p + h * u - r * n, p + h * u + r * n, p - h * u + r * n], color="ink",
           width=style.VECTOR, fill="muted!45", closed=True)
    c.path([p + (-0.1, -0.42), p + (0.1, -0.42), p + (0.0, -0.12)], color="ink", width=style.CTRL,
           fill="muted!25", closed=True)
    return p + h * u


def m45(c, p, along):
    """A small mirror at p, its face along `along`."""
    u = np.asarray(along, float) / np.linalg.norm(along)
    c.segment(p - 0.09 * u, p + 0.09 * u, color="ink", width=1.6)


@figure("e3-08-exr-array", size=(W(0.75), 2.5), alt=ALT)
def exr_array(c):
    # the ground
    c.segment((-0.45, 0.0), (B + 0.45, 0.0), color="ink", width=style.VECTOR)
    # the rays of the star, from a common wavefront far away, to the mouths of the telescopes
    for p in (P1, P2):
        mouth = scope(c, p, D)
        s = float(D @ (p - P1)) + 0.8
        ray(c, p - s * D, mouth, width=style.VECTOR, at=0.45)
    # the angle theta from overhead at the left telescope
    top = P1 + (0.0, 1.0)
    c.segment(P1 + (0.0, 0.3), top, color="muted", width=style.CONSTR, dash="dashed")
    c.angle(P1, top, P1 - 1.0 * D, r=26, label=r"\theta")
    # the wavefront from P1 and the extra path B sin theta
    c.segment(P1, F, color="muted", width=style.CTRL, dash="dashed")
    c.right_angle(F, P1, P2)
    ph.dimension(c, F, P2, r"B\sin\theta", offset=0.18)
    # B between the telescopes, under the ground
    ph.dimension(c, (P1[0], -1.4), (P2[0], -1.4), "B")
    for x in (P1[0], P2[0]):
        c.segment((x, -0.05), (x, -1.5), color="muted", width=style.CONSTR, dash="dotted")
    # the beams: the right one straight to the combiner, the left one through the delay line
    ray(c, (P2[0], YB), (XC + 0.1, YB), width=style.VECTOR, at=0.5)
    ray(c, (P1[0], YB), (XDL[0], YB), width=style.VECTOR, at=0.6)
    ray(c, (XDL[0], YB), (XDL[0], YCART), width=style.VECTOR, at=0.5)
    ray(c, (XDL[0], YCART), (XDL[1], YCART), width=style.VECTOR, arrow=False)
    ray(c, (XDL[1], YCART), (XDL[1], YB), width=style.VECTOR, at=0.5)
    ray(c, (XDL[1], YB), (XC - 0.1, YB), width=style.VECTOR, at=0.6)
    m45(c, np.array([XDL[0], YB]), (1, -1))
    m45(c, np.array([XDL[1], YB]), (1, 1))
    m45(c, np.array([XDL[0], YCART]), (1, -1))
    m45(c, np.array([XDL[1], YCART]), (1, 1))
    cart = [(XDL[0] - 0.12, YCART - 0.08), (XDL[1] + 0.12, YCART - 0.08), (XDL[1] + 0.12, YCART - 0.2),
            (XDL[0] - 0.12, YCART - 0.2)]
    c.path(cart, color="ink", width=style.CTRL, fill="muted!25", closed=True)
    c.path([(XDL[0] - 0.35, YCART - 0.2), (XDL[0] - 0.35, YCART + 0.2)], color="ink", width=style.CTRL, arrow="<->")
    c.text((0.5 * (XDL[0] + XDL[1]), YCART - 0.2), "delay line", pos="below", gap=3)
    # the combiner, where the two beams meet, and the light out of it
    c.path([(XC - 0.1, YB - 0.1), (XC + 0.1, YB - 0.1), (XC + 0.1, YB + 0.1), (XC - 0.1, YB + 0.1)], color="ink",
           width=style.VECTOR, fill="muted!25", closed=True)
    ray(c, (XC, YB - 0.1), (XC, -0.45), width=style.VECTOR, at=0.7)
    c.text((XC, -0.45), "combiner", pos="below", gap=2)
    c.text((B + 0.45, -1.75), "not to scale", pos="left", gap=2)
