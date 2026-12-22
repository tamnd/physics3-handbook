"""F4, Chapter 1, fig:anf-circulation. The flow past a cylinder with circulation.

Phi = U(z + a^2/z) + (i Gamma/2 pi) ln z of eq:anf-circulation with the clockwise circulation Gamma = 2 pi U a, in
units with U = a = 1, so psi = y (1 - 1/r^2) + ln r. The streamlines psi = k/4 for k = -7 to 10 (ph.contour on
-3 <= x <= 3, -2.4 <= y <= 2.4, cut at the wall), with arrows in the direction of the velocity, and the wall
(psi = 0, shaded cylinder). The velocity on the wall, counted counterclockwise, is -2U sin(theta) - Gamma/(2 pi a),
zero where sin(theta) = -1/2: the stagnation points at 210 and 330 degrees (dots; asserted from Phi').
"""

import cmath
import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

BOX = (-3.0, 3.0, -2.4, 2.4)
G = 2 * math.pi


def dphi(z):
    return 1 - 1 / z ** 2 + 1j * G / (2 * math.pi * z)


def psi(x, y):
    r2 = x * x + y * y
    return y * (1 - 1 / r2) + 0.5 * math.log(r2) if r2 > 1e-12 else -10.0


STAG = [cmath.rect(1.0, math.radians(t)) for t in (210, 330)]
for s in STAG:
    assert abs(dphi(s)) < 1e-12
assert abs(dphi(1j)) > abs(dphi(-1j))        # faster over the top
assert abs(dphi(1j) - 3) < 1e-12 and abs(dphi(-1j) - 1) < 1e-12


def outside(pts, r=1.0):
    keep = np.hypot(pts[:, 0], pts[:, 1]) > r
    out, cur = [], []
    for p, k in zip(pts, keep):
        if k:
            cur.append(p)
        elif cur:
            out.append(np.array(cur))
            cur = []
    if cur:
        out.append(np.array(cur))
    return [q for q in out if len(q) > 2]


ALT = ("Streamlines of a stream from left to right round a shaded disc, with a circulation added. Over the top "
       "they crowd together; under the bottom they spread apart. The streamline that meets the disc comes in from "
       "the lower left and touches the wall at a dot low on the left side, at 210 degrees; a second dot low on the "
       "right side, at 330 degrees, is where it leaves.")


@figure("f4-01-circulation", size=(WIDE, 2.4), alt=ALT)
def circulation(c):
    c.view(*BOX)
    th = np.linspace(0, 2 * math.pi, 145)
    c.region(np.stack([np.cos(th), np.sin(th)], 1), color="muted", k=0.75)
    c.circle((0.0, 0.0), 1.0, color="ink", width=style.CURVE)
    for k in range(-7, 11):
        for pts in ph.contour(psi, BOX, k / 4, n=200):
            for q in outside(pts, 1.015):
                c.path(q, color="ink", width=style.VECTOR)
                i = int(np.argmin(np.abs(q[:, 0] + 2.3)))
                if 0 < i < len(q) - 2 and abs(q[i, 0] + 2.3) < 0.1:
                    z = complex(*q[i])
                    w = dphi(z)
                    v = np.array([w.real, -w.imag])
                    c.arrow(q[i], q[i] + 0.05 * v / np.hypot(*v), color="ink", width=style.VECTOR)
    for s in STAG:
        c.point((s.real, s.imag), r=2.2)
