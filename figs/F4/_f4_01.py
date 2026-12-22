"""F4, Chapter 1: the shared tools of the figures of Analytic functions.

- zaxes(c, x0, x1, y0, y1): the axes of a complex plane, named x and y in the z plane and u and v in the w plane;
- seg(z0, z1, n) and xy(zs): the points of a straight segment of the plane, and complex points as (x, y) pairs;
- image(f, zs): the image of a polyline of complex points under the map f, as (u, v) pairs;
- square(z0, s): the corners of the square of side s centred on z0, counterclockwise from the lower left;
- the pair of line charges of ex:anf-line-pair: LAM = 2.0 nC/m at z = -A and -LAM at z = +A with A = 0.050 m,
  K = LAM/(2 pi eps0) = 35.950 V with eps0 = 8.8541878188e-12 F/m of constants.yaml (CODATA 2022), the point
  P = 0.03 + 0.04i m, and dphi(z) = K 2A/(z^2 - A^2), the derivative of the complex potential of eq:anf-pair;
- apollonius(m): the centre and the radius of the circle |z - A|/|z + A| = m, an equipotential of the pair;
- arc_through(beta): the points of the field line of the pair that leaves the charge at -A at the angle beta, the
  arc of the circle through both charges with its centre on the imaginary axis.
"""

from __future__ import annotations

import math

import numpy as np

EPS0 = 8.8541878188e-12
LAM, A = 2.0e-9, 0.050
K = LAM / (2 * math.pi * EPS0)
P = 0.03 + 0.04j
assert round(K, 3) == 35.950


def dphi(z):
    return K * 2 * A / (z * z - A * A)


assert abs(dphi(P) / K - (-20 - 15j)) < 1e-9


def zaxes(c, x0, x1, y0, y1, xticks=(), yticks=(), names=("x", "y"), xticklabels=None, yticklabels=None,
          zero="0"):
    c.axes(x0, x1, y0, y1, xlabel=names[0], ylabel=names[1], xticks=xticks, yticks=yticks,
           xticklabels=xticklabels, yticklabels=yticklabels, over=0.06 * (x1 - x0), zero=zero)


def seg(z0, z1, n: int = 200):
    return z0 + (z1 - z0) * np.linspace(0.0, 1.0, n)


def xy(zs):
    zs = np.asarray(zs, dtype=complex)
    return np.stack([zs.real, zs.imag], axis=1)


def image(f, zs):
    return xy(f(np.asarray(zs, dtype=complex)))


def square(z0, s):
    h = s / 2
    return [z0 + complex(-h, -h), z0 + complex(h, -h), z0 + complex(h, h), z0 + complex(-h, h)]


def apollonius(m):
    """|z - A| = m |z + A|: the centre on the real axis and the radius (m != 1)."""
    return A * (1 + m * m) / (1 - m * m), 2 * A * m / abs(1 - m * m)


def arc_through(beta, n: int = 400):
    """The field line that leaves -A in the direction beta (0 < beta < pi, radians): the circle through -A and +A
    with its centre at (0, -A cot beta), from -A to +A along the side that the direction beta points to."""
    cy = -A / math.tan(beta)
    r = math.hypot(A, cy)
    a0 = math.atan2(-cy, -A)
    a1 = math.atan2(-cy, A)
    # the direction of travel: counterclockwise if the tangent at -A turned left of the radius is beta
    ccw = math.cos(a0 + math.pi / 2) * math.cos(beta) + math.sin(a0 + math.pi / 2) * math.sin(beta) > 0
    if ccw:
        a1 = a1 if a1 > a0 else a1 + 2 * math.pi
    else:
        a1 = a1 if a1 < a0 else a1 - 2 * math.pi
    t = np.linspace(a0, a1, n)
    return np.stack([r * np.cos(t), cy + r * np.sin(t)], axis=1)
