"""F4, Chapter 9, fig:lgd-exr-shell. The shell with V0 cos^2(theta) on it, exr:lgd-shell.

Units a = 1, V0 = 10 V, in a plane through the axis (z up). Inside, V = 10/3 + (20/3) r^2 P2(cos theta); outside,
V = (10/3)/r + (20/3) P2(cos theta)/r^3. Both equal 10 cos^2(theta) on the shell (asserted at 7 angles). The
equipotentials 1 to 9 V come from marching squares (physics.contour, 241 x 241 on the box -2.4 to 2.4), the
inside ones cut to r <= 1 and the outside ones to r >= 1. The shell is the accent circle. Numbers in volts mark
the levels 4, 6, 8 on the axis inside (at z = 0.316, 0.632, 0.837), 2 on the equator inside (at rho = 0.632), and
3 and 2 on the axis outside (asserted where each crosses). Outside, on the equator, V rises from 0 at the shell to
its largest value 1.283 V at rho = 3^(1/2) (asserted), so the level 1 V crosses the equator twice there.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

BOX = 2.4


def vin(x, z):
    r2 = x * x + z * z
    p2r2 = (3 * z * z - r2) / 2
    return 10 / 3 + 20 / 3 * p2r2


def vout(x, z):
    r = max(math.hypot(x, z), 1e-9)
    c = z / r
    return 10 / (3 * r) + 20 / 3 * (3 * c * c - 1) / 2 / r ** 3


for t in np.linspace(0, math.pi, 7):
    x, z = math.sin(t), math.cos(t)
    assert abs(vin(x, z) - 10 * z * z) < 1e-12 and abs(vout(x, z) - 10 * z * z) < 1e-12


def cut(lines, inside):
    """The parts of the polylines inside (r <= 1) or outside (r >= 1) the shell."""
    out = []
    for p in lines:
        cur = []
        for q in p:
            if (math.hypot(q[0], q[1]) <= 1.0) == inside:
                cur.append(q)
            elif cur:
                if len(cur) > 1:
                    out.append(np.array(cur))
                cur = []
        if len(cur) > 1:
            out.append(np.array(cur))
    return out


def solve(f, lo, hi, v):
    """The point of [lo, hi] where the monotone f equals v, by bisection."""
    up = f(hi) > f(lo)
    for _ in range(80):
        mid = (lo + hi) / 2
        if (f(mid) > v) == up:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


BOXT = (-BOX, BOX, -BOX, BOX)
LEVELS = range(1, 10)
LINES = [line for v in LEVELS for line in cut(ph.contour(vin, BOXT, v, 240), True)]
LINES += [line for v in LEVELS for line in cut(ph.contour(vout, BOXT, v, 240), False)]

MARKS = [((0.0, solve(lambda z: vin(0, z), 0, 1, v)), v) for v in (4, 6, 8)]
MARKS += [((solve(lambda x: vin(x, 0), 0, 1, 2), 0.0), 2)]
MARKS += [((0.0, solve(lambda z: vout(0, z), 1, BOX, v)), v) for v in (3, 2)]
assert [round(p[1], 3) for p, _ in MARKS[:3]] == [0.316, 0.632, 0.837] and round(MARKS[3][0][0], 3) == 0.632
RHO = np.linspace(1, BOX, 2001)
VEQ = np.array([vout(x, 0) for x in RHO])
assert abs(VEQ.max() - 1.283) < 1e-3 and abs(RHO[VEQ.argmax()] - math.sqrt(3)) < 2e-3

ALT = ("A circle, the shell, in a plane through its vertical axis, with its equipotentials. Inside, the lines near "
       "the poles are caps marked 4, 6 and 8 volts, rising toward the poles where the shell holds 10, and the lines "
       "near the equator are low curves marked 2 volts, falling toward the equator where the shell holds 0. "
       "Outside, the lines leave the shell near the poles, marked 3 and 2 on the axis, and spread into nearly round "
       "rings further out, with a small loop of 1 volt beside the equator.")


@figure("f4-09-exr-shell", size=(3.2, 3.2), alt=ALT)
def exr_shell(c):
    c.view(*BOXT)
    c.path([(0, -BOX), (0, BOX)], color="light", width=style.GRID)
    c.path([(-BOX, 0), (BOX, 0)], color="light", width=style.GRID)
    for p in LINES:
        c.path(p, color="ink", width=style.VECTOR)
    c.circle((0, 0), 1.0, color="accent", width=style.CURVE)
    for p, v in MARKS:
        c.label(p, f"{v}", pos="center", size="small", halo=True)
