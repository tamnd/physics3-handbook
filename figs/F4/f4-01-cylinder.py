"""F4, Chapter 1, fig:anf-cylinder. The flow past a cylinder and the pressure on its wall.

Phi = U(z + a^2/z) of eq:anf-cylinder, in units with U = a = 1. (a) The streamlines psi = U y (1 - a^2/r^2) = U a k
for k = +-0.25 to +-2 in steps of 0.25 (ph.contour on -3 <= x <= 3, -2.6 <= y <= 2.6), with arrows to the right,
and psi = 0: the axis outside the cylinder and the wall, with the stagnation points z = -a and z = a (dots). The
cylinder is shaded. (b) The pressure coefficient (p - p_inf)/(rho U^2/2) = 1 - 4 sin^2(theta) of eq:anf-pressure for
0 <= theta <= 180 degrees: 1 at 0 and 180, -3 at 90, zero at 30 and 150 (dots; asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

BOX = (-3.0, 3.0, -2.6, 2.6)
KS = [0.25 * k for k in range(1, 9)]


def psi(x, y):
    r2 = x * x + y * y
    return y * (1 - 1 / r2) if r2 > 1e-12 else 0.0


def cp(t):
    return 1 - 4 * math.sin(math.radians(t)) ** 2


assert abs(cp(30)) < 1e-12 and abs(cp(150)) < 1e-12 and cp(90) == -3 and cp(0) == 1
assert abs((1 - 1 / (1j) ** 2) - 2) < 1e-12        # Phi'(ia) = 2U: the speed 2U at the top


def outside(pts, r=1.0):
    """Split a polyline where it enters the cylinder."""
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


ALT = ("(a) Streamlines of a stream from left to right round a shaded disc, the cross section of a cylinder. Far "
       "from the disc they are straight and evenly spaced; near it they bend round it, crowding over the top and "
       "under the bottom, and the flow is the same in front and behind. The middle streamline runs along the axis, "
       "meets the disc at a dot on the left, splits round the disc and leaves at a dot on the right. (b) A graph of "
       "the pressure on the wall against the angle from 0 to 180 degrees: the curve starts at 1, falls through zero "
       "at 30 degrees to minus 3 at 90 degrees, and rises back through zero at 150 degrees to 1 at 180 degrees.")


@figure("f4-01-cylinder", size=(FULL, 2.2), panels=2, ratios=(1.15, 0.85), share=False, alt=ALT)
def cylinder(a, b):
    a.view(*BOX)
    a.circle((0.0, 0.0), 1.0, color="ink", width=style.CURVE)
    th = np.linspace(0, 2 * math.pi, 145)
    a.region(np.stack([np.cos(th), np.sin(th)], 1), color="muted", k=0.75)
    for k in KS:
        for lev in (k, -k):
            for pts in ph.contour(psi, BOX, lev, n=180):
                for q in outside(pts, 1.02):
                    a.path(q, color="ink", width=style.VECTOR)
                    i = int(np.argmin(np.abs(q[:, 0] + 2.2)))
                    if 0 < i < len(q) - 2 and abs(q[i, 0] + 2.2) < 0.1:
                        j = i + 1 if q[i + 1, 0] > q[i, 0] else i - 1
                        d = q[j] - q[i]
                        a.arrow(q[i], q[i] + 0.05 * d / np.hypot(*d), color="ink", width=style.VECTOR)
    a.segment((-3.0, 0.0), (-1.0, 0.0), color="ink", width=style.VECTOR)
    a.segment((1.0, 0.0), (3.0, 0.0), color="ink", width=style.VECTOR)
    a.arrow((-2.25, 0.0), (-2.2, 0.0), color="ink", width=style.VECTOR)
    a.point((-1.0, 0.0), r=2.2)
    a.point((1.0, 0.0), r=2.2)
    a.caption = "streamlines"

    f = ph.Frame(b, (0, 180), (-3.2, 1.2), box=(0, 0, 2.4, 1.75))
    f.axes("\\theta", "(p - p_\\infty)/\\tfrac{1}{2}\\rho U^2", "°", "", xticks=[0, 30, 90, 150, 180],
           yticks=[-3, -2, -1, 0, 1], grid=False, xat=-3.2)
    b.segment(f(0, 0), f(180, 0), color="muted", width=style.CONSTR)
    f.curve(cp, 0, 180, color="accent")
    f.point(30, 0, r=2.0)
    f.point(150, 0, r=2.0)
    b.caption = "pressure on the wall"
