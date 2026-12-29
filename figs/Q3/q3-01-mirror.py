"""Q3, Chapter 1, fig:sym-mirror. A nucleus with its spin and the momentum of an electron, and their image in a mirror: an upright mirror and a flat one.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q3_01 import DEG, polar  # noqa: E402

ALT = ("Two pictures with a double line for a mirror. Picture a: the mirror stands upright. Left of it a ball with a red arrow I up and a dark arrow p down and to the left. "
       "Right of it the red arrow points down, and the dark arrow points down and to the right. Picture b: the mirror lies flat, and the first ball is above it with the same arrows. "
       "Below it the red arrow points up as before, and the dark arrow points up and to the left.")
FLY = 205                                      # direction of the electron, measured from the spin, clockwise


def image(v, n):
    k = 2 * (v[0] * n[0] + v[1] * n[1])
    return v[0] - k * n[0], v[1] - k * n[1]


def nucleus(c, q, spin, p):
    c.circle(q, 0.42, color="ink", width=style.VECTOR, fill="light")
    n = math.hypot(*p)
    c.arrow((q[0] + 0.5 * p[0] / n, q[1] + 0.5 * p[1] / n), (q[0] + p[0], q[1] + p[1]), color="ink", width=style.CURVE)
    c.label((q[0] + p[0], q[1] + p[1]), r"\mathbf{p}", pos="left" if p[0] < 0 else "right", gap=4)
    s = 1 if spin[1] > 0 else -1
    c.arrow((q[0], q[1] + 0.42 * s), (q[0], q[1] + 1.35 * s), color="accent", width=1.4 * style.CURVE)
    c.label((q[0], q[1] + 1.35 * s), r"\mathbf{I}", pos="right", color="accent", gap=5)
    arc = [(q[0] + 0.3 * math.sin(t * DEG), q[1] - 0.03 - 0.13 * math.cos(t * DEG)) for t in range(-75, 76, 5)][::s]
    c.path(arc[:-4], color="ink", width=style.AXIS)
    c.arrow(arc[-9], arc[-1], color="ink", width=style.AXIS)


@figure("q3-01-mirror", size=(FULL, 3.0), panels=2, share=True, alt=ALT)
def mirror(a, b):
    spin, p = (0, 1), polar(1.6, 90 - FLY)
    for c, n, q in ((a, (1, 0), (-1.9, 0.0)), (b, (0, 1), (0.0, 2.0))):
        si = tuple(-v for v in image(spin, n))                    # the spin is an axial vector
        pi = image(p, n)
        assert abs(spin[1] * p[1] + si[1] * pi[1]) < 1e-9         # the product changes its sign
        nucleus(c, q, spin, p)
        nucleus(c, image(q, n), si, pi)
        for e in (-0.05, 0.05):
            u = (-n[1], n[0])
            c.segment((e * n[0] - 2.6 * u[0], e * n[1] - 2.6 * u[1]), (e * n[0] + 2.6 * u[0], e * n[1] + 2.6 * u[1]), color="ink", width=style.AXIS)
        c.view(-3.4, 3.4, -3.8, 3.8)
    a.caption, b.caption = "an upright mirror", "a flat mirror"
