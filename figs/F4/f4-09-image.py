"""F4, Chapter 9, fig:lgd-image. A grounded metal ball near a point charge, ex:lgd-image.

Lengths in centimetres: the ball a = 5 at the centre, the charge q = 1 nC on the axis at d = 10, its image -q a/d = -0.5
nC at a^2/d = 2.5 (open circle). (a) In a plane through the axis (z up), the equipotentials 60, 120, 240 and 480 V of
the charge and its image, from marching squares (physics.contour, 241 x 241 on the box x from -15.5 to 15.5, z from -8
to 23) and cut to r >= a; the ball is filled. The levels 60, 120 and 240 are labelled where they cross the axis above
the charge (z - d = 10.6, 5.8 and 3.2, asserted). Asserted: the potential of the pair is 0 on the sphere (to 1e-9 V at 7
angles). (b) The charge density of eq:lgd-image-sigma on the ball, in units of 1e-8 C/m^2, against theta from 0 to 180
degrees: -9.549 at the near pole and -0.3537 at the far pole (asserted, dots), and the total charge on the ball, the
integral of sigma 2 pi a^2 sin(theta), is -0.5 nC to 1e-4 (asserted)."""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

K = 8.9875517874e9
Q, A, D = 1e-9, 5.0, 10.0
KQ = K * Q * 100  # volts times centimetres
QI, ZI = -Q * A / D, A * A / D
LEVELS = (60, 120, 240, 480)


def pot(x, z):
    r1 = max(math.hypot(x, z - D), 1e-9)
    r2 = max(math.hypot(x, z - ZI), 1e-9)
    return KQ * (1 / r1 - (A / D) / r2)


for t in np.linspace(0, math.pi, 7):
    assert abs(pot(A * math.sin(t), A * math.cos(t))) < 1e-9


def outside(lines):
    """The parts of the polylines with r >= a."""
    out = []
    for p in lines:
        cur = []
        for q in p:
            if math.hypot(q[0], q[1]) >= A:
                cur.append(q)
            elif cur:
                if len(cur) > 1:
                    out.append(np.array(cur))
                cur = []
        if len(cur) > 1:
            out.append(np.array(cur))
    return out


def cross(v):
    """The z > d where the potential on the axis above the charge equals v."""
    lo, hi = D + 0.05, D + 40.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if pot(0, mid) > v else (lo, mid)
    return (lo + hi) / 2


assert [round(cross(v) - D, 1) for v in (60, 120, 240)] == [10.6, 5.8, 3.2]


BOXT = (-15.5, 15.5, -8.0, 23.0)
EQUI = [line for v in LEVELS for line in outside(ph.contour(pot, BOXT, v, 240))]


def sigma(t):
    """The charge density on the ball in C/m^2, eq:lgd-image-sigma, lengths in metres."""
    a, d = A / 100, D / 100
    return -Q / (4 * math.pi * a) * (d * d - a * a) / (a * a + d * d - 2 * a * d * math.cos(t)) ** 1.5


TH = np.linspace(0, math.pi, 721)
SIG = np.array([sigma(t) for t in TH])
assert abs(SIG[0] / 1e-8 + 9.549) < 1e-3 and abs(SIG[-1] / 1e-8 + 0.3537) < 1e-4
TOTAL = np.trapezoid(SIG * 2 * math.pi * (A / 100) ** 2 * np.sin(TH), TH)
assert abs(TOTAL / QI - 1) < 1e-4

ALT = ("(a) A filled disc, the grounded ball, with a charge above it on the vertical axis and a small open circle "
       "inside the ball between its centre and the charge, the image. Closed equipotentials ring the charge: small "
       "near it, larger further out, and the outer one flattens and bends close over the top of the ball without "
       "touching it. Numbers 240, 120 and 60 mark them in volts on the axis above the charge. (b) The charge density "
       "on the ball against the angle from 0 to 180 degrees, in units of 10 to the minus 8 coulombs per square metre: "
       "it starts at minus 9.55 on the near side, rises steeply and then levels off near minus 0.35 on the far "
       "side, with dots at both ends.")


@figure("f4-09-image", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def image(a, b):
    a.view(*BOXT)
    a.path([(0, BOXT[2]), (0, BOXT[3])], color="light", width=style.GRID)
    for p in EQUI:
        a.path(p, color="ink", width=style.VECTOR)
    a.circle((0, 0), A, color="ink", width=style.CURVE, fill=tint("ink", 0.85))
    ph.charge(a, (0, D), 1, r=0.8)
    a.point((0, ZI), hollow=True, color="ink")
    for v in LEVELS[:3]:
        a.label((0, cross(v)), f"{v}", pos="center", size="small", halo=True)
    a.caption = "the equipotentials"

    g = ph.Frame(b, (0, 180), (-10.5, 0.5), box=(0, 0, 2.0, 1.6))
    g.axes("\\theta", "\\sigma", "{}^\\circ", "10^{-8}\\,C/m^2", xticks=[0, 45, 90, 135, 180],
           yticks=[-10, -8, -6, -4, -2, 0], grid=False)
    g.curve((np.degrees(TH), SIG / 1e-8), color="accent", width=style.CURVE)
    g.point(0, SIG[0] / 1e-8, color="accent")
    g.point(180, SIG[-1] / 1e-8, color="accent")
    b.caption = "the charge on the ball"
