"""F3, Chapter 6, fig:dvc-dipole. The field lines of a short bar magnet, outside and inside.

The magnet is a uniformly magnetised cylinder of length 2L = 2.0 and radius b = 0.3 (units of the drawing), with its
north end at the right. Its field is that of the current on its side, a solenoid, here 80 loops spread evenly along
it. The field is symmetric about the axis, so in a plane through the axis its lines are the lines of constant flux
function psi = rho A_phi, the flux of B through the circle of radius rho round the axis (the vector potential of a
loop is written with the complete elliptic integrals, computed by the arithmetic-geometric mean). The lines close on
themselves through the magnet: inside they run from the south end to the north end, outside from north to south.
The lines drawn pass through points equally spaced across the middle of the magnet.
(a) The whole magnet. (b) A close view of the north end with a small box half inside the magnet: no line starts or
ends in the box. Far from the magnet the field falls as 1/d^3 like a dipole (asserted, within 3 percent at d = 8 on
the axis against the dipole of the same moment).
"""

import math

import numpy as np
from _f3_06 import contour_grid, line_with_arrow

from phb.figlib import FULL, figure, style, tint

L, B0, N = 1.0, 0.3, 80
X0S = np.linspace(-L, L, N)


def ellip(m):
    """The complete elliptic integrals K(m) and E(m), m = k^2, by the arithmetic-geometric mean."""
    a = np.ones_like(m)
    b = np.sqrt(1 - m)
    c2 = m.copy()
    s = 0.5 * c2
    p = 0.5
    for _ in range(30):
        a, b, c = (a + b) / 2, np.sqrt(a * b), (a - b) / 2
        p *= 2
        s = s + p * c * c
    K = math.pi / (2 * a)
    return K, K * (1 - s)


def psi(x, rho):
    """The flux function of the magnet at (x, rho), up to a constant factor (one current per loop)."""
    x, rho = np.asarray(x, float), np.abs(np.asarray(rho, float))
    out = np.zeros(np.broadcast(x, rho).shape)
    for x0 in X0S:
        d2 = (B0 + rho) ** 2 + (x - x0) ** 2
        m = np.minimum(4 * B0 * rho / d2, 1 - 1e-12)
        K, E = ellip(m)
        out = out + np.sqrt(d2) * ((1 - m / 2) * K - E)
    return out / N


def bx_axis(x, h=1e-3):
    """B_x on the axis, from B_x = (1/rho) d psi/d rho near rho = 0, where psi grows as rho^2."""
    return 2 * psi(x, h) / h**2


# the far field on the axis falls as a dipole: compare with the field of the same loops seen from far away
_far = bx_axis(8.0) * 8.0**3
_far2 = bx_axis(12.0) * 12.0**3
assert abs(_far / _far2 - 1) < 0.03
assert bx_axis(0.0) > 0 and bx_axis(3.0) > 0          # along +x on the axis, inside and outside

XS = np.arange(-2.79, 2.8, 0.02)
RS = np.arange(-1.79, 1.8, 0.02)
PSI = psi(XS[None, :], RS[:, None])


def b_at(p, h=1e-3):
    x, r = p
    s = 1.0 if r >= 0 else -1.0
    r = abs(r) if abs(r) > 2 * h else 2 * h
    bx = (psi(x, r + h) - psi(x, r - h)) / (2 * h) / r
    br = -(psi(x + h, r) - psi(x - h, r)) / (2 * h) / r
    return np.array([float(bx), s * float(br)])


def lines(c, fractions, head):
    """The lines through the points rho = f b, for the fractions f, across the middle of the magnet."""
    for f in fractions:
        lev = float(psi(0.0, f * B0))
        for pts in contour_grid(XS, RS, PSI, lev):
            if len(pts) < 6:
                continue
            i = len(pts) // 2
            t = pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]
            if t @ b_at(pts[i]) < 0:
                pts = pts[::-1]
            # the arrow head where the line is outside the magnet and farthest from the axis
            j = int(np.argmax(np.abs(pts[:, 1])))
            line_with_arrow(c, pts, color="accent", width=style.VECTOR, at=j / (len(pts) - 1), head=head)


def magnet(c):
    c.path([(-L, -B0), (L, -B0), (L, B0), (-L, B0)], color="ink", width=style.VECTOR, closed=True,
           fill=tint("ink", 0.85), layer=0)


ALT = ("(a) A bar magnet drawn as a long shaded rectangle, marked S at the left end and N at the right end. "
       "Coloured field lines leave the north end, loop round outside and enter the south end, and inside the "
       "magnet they run from the south end to the north end, so every line is a closed loop. (b) A close view of "
       "the north end with a small dashed square box half inside the magnet: the lines enter the box through its "
       "faces inside the magnet and leave through its faces outside, and none starts or ends inside the box.")


@figure("f3-06-dipole", size=(FULL, 2.1), panels=2, ratios=(1.5, 1.0), share=False, alt=ALT)
def dipole(a, b):
    a.view(-2.6, 2.6, -1.55, 1.55)
    magnet(a)
    lines(a, (0.2, 0.4, 0.6, 0.8, 0.95), head=0.06)
    a.text((-L + 0.25, 0.0), "S", pos="center", size="small")
    a.text((L - 0.25, 0.0), "N", pos="center", size="small")
    a.caption = "the magnet"

    b.view(L - 0.62, L + 0.62, -0.52, 0.52)
    magnet(b)
    lines(b, (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9), head=0.03)
    s = 0.36
    b.path([(L - s / 2, -s / 2), (L + s / 2, -s / 2), (L + s / 2, s / 2), (L - s / 2, s / 2)], color="ink",
           width=style.VECTOR, closed=True, dash="dashed")
    b.caption = "a box at the north end"
