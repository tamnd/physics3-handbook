"""A1, Chapter 10: the shared code of the figures of The Milky Way.

Each part of the chapter keeps its helpers in its own block below.
"""

import math
import os

import numpy as np

from _a1_01 import not_to_scale, rows  # noqa: F401
from _a1_04 import legend  # noqa: F401

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
DATA = os.path.join(ROOT, "data", "A1")


# A1 chapter 10, sections 01 to 04 (part A) ----------------------------------------------------------------------
# The two numbers of the chapter: the distance of the Sun from the centre, 8.2 kpc (gravity2019 gives 8.178 kpc),
# and the circular speed there, 230 km/s (eilers2019 gives 229 km/s).
R0 = 8.2                     # kpc
V0 = 230.0                   # km/s
KPC = 3.0857e19              # m
MYR = 1e6 * 365.25 * 86400   # s

# The disk of the model of fig:mwy-disk and of the moving figure mwy-disk: an exponential disk of scale length
# 2.6 kpc (blandhawthorn2016), cut at 15 kpc, drawn as a thin sheet in the plane. All its stars have the absolute
# magnitude M = 0 and are counted to the magnitude 15, so without dust they are seen to 10 kpc. The dust takes
# 1 magnitude per kiloparsec (carroll2007, Section 12.1).
H_DISK, R_EDGE = 2.6, 15.0   # kpc
M_STAR, M_LIMIT = 0.0, 15.0
A_PER_KPC = 1.0              # mag/kpc


def reach(a_per_kpc: float) -> float:
    """The distance in kpc at which a star of M_STAR looks as faint as M_LIMIT, behind a_per_kpc of dust: the root
    of 5 log10(d / 10 pc) + a d = M_LIMIT - M_STAR (eq:mwy-modulus-extinction)."""
    lo, hi = 1e-3, 100.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if 5 * math.log10(mid * 100.0) + a_per_kpc * mid > M_LIMIT - M_STAR:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def density(x: float, y: float) -> float:
    """The number of stars per unit area of the model disk at (x, y) kpc from the centre, 1 at the centre."""
    r = math.hypot(x, y)
    return math.exp(-r / H_DISK) if r <= R_EDGE else 0.0


def counts(r_obs: float, a_per_kpc: float, n_l: int = 361, n_s: int = 400) -> tuple[np.ndarray, np.ndarray]:
    """The count of model stars in a thin wedge of the plane toward each longitude l (degrees, 0 toward the centre),
    for an observer at r_obs kpc from the centre: the sum of density times s ds out to the reach."""
    d = reach(a_per_kpc)
    ls = np.linspace(-180.0, 180.0, n_l)
    s = (np.arange(n_s) + 0.5) * d / n_s
    out = []
    for l in ls:
        t = math.radians(l)
        x, y = r_obs - s * math.cos(t), s * math.sin(t)
        out.append(sum(density(a, b) * si for a, b, si in zip(x, y, s)) * d / n_s)
    return ls, np.array(out)


def ccm(x: float, rv: float = 3.1) -> float:
    """The extinction A_lambda / A_V of Cardelli, Clayton and Mathis 1989 (cardelli1989, equations 2 and 3), for
    x = 1/lambda in 1/micrometre from 0.3 to 3.3."""
    if x < 1.1:
        a, b = 0.574 * x ** 1.61, -0.527 * x ** 1.61
    else:
        y = x - 1.82
        a = (1 + 0.17699 * y - 0.50447 * y ** 2 - 0.02427 * y ** 3 + 0.72085 * y ** 4 + 0.01979 * y ** 5
             - 0.77530 * y ** 6 + 0.32999 * y ** 7)
        b = (1.41338 * y + 2.28305 * y ** 2 + 1.07233 * y ** 3 - 5.38434 * y ** 4 - 0.62251 * y ** 5
             + 5.30260 * y ** 6 - 2.09002 * y ** 7)
    return a + b / rv


# The sketch of the arms of fig:mwy-orbit, fig:mwy-21cm and the moving figure mwy-galaxy. The galaxy is seen from the
# north galactic pole with the centre at (0, 0) and the Sun at (0, -R0); it turns clockwise, so the direction of the
# turn at the Sun (l = 90 degrees) is -x, and the line of sight at longitude l runs from the Sun along (-sin l, cos l).
# Four trailing logarithmic arms of pitch angle 12 degrees run from 4.6 to 15 kpc, and a short spur (the Local arm)
# from 7.8 to 9.0 kpc. Each arm is (the angle at which it starts, its first and last radius).
PITCH = math.radians(12)
ARMS = [(math.radians(60) + 0.39 + k * math.pi / 2, 4.6, 15.0) for k in range(4)] + [(math.radians(248), 7.8, 9.0)]


def arm_distance(x: float, y: float) -> float:
    """The distance in kpc from the point (x, y) to the nearest arm, across the arm (inf where no arm reaches the
    radius of the point): an arm at the radius R is a set of angles phi0 + ln(R / r0) / tan(pitch) + 2 pi n, and an
    angle d phi off it is R |d phi| sin(pitch) across it."""
    r, phi = math.hypot(x, y), math.atan2(y, x)
    best = math.inf
    for a0, r0, r1 in ARMS:
        if r0 <= r <= r1:
            d = (phi - a0 - math.log(r / r0) / math.tan(PITCH) + math.pi) % (2 * math.pi) - math.pi
            best = min(best, r * abs(d) * math.sin(PITCH))
    return best
