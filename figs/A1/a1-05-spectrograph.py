"""A1, Chapter 5, fig:spc-spectrograph. The spectrograph at the focus of a telescope, seen from the side, not to
scale: the slit at the focus, the collimator lens one focal length behind it, a transmission grating, the camera lens
turned to the mean direction of the first order, and the detector in its focal plane. Two parallel beams, violet and
red, leave the grating at different angles (drawn larger than real) and come to two foci on the detector: each is an
image of the slit.

The program checks that the violet focus lies nearer the axis of the telescope than the red one.
"""

import math

import numpy as np
from phb.figlib import FULL, figure, style

import _a1_05 as s

SLIT_X, COLL_X, GRAT_X = 1.2, 2.5, 3.5
F1 = COLL_X - SLIT_X                        # the focal length of the collimator
HB = 0.42                                   # half the width of the parallel beam
TH = {"violet": math.radians(12.0), "red": math.radians(32.0)}
COL = {"violet": s.spectrum_colour(410), "red": s.spectrum_colour(690)}
TH0 = 0.5 * (TH["violet"] + TH["red"])
AX = np.array([math.cos(TH0), math.sin(TH0)])
PERP = np.array([-AX[1], AX[0]])
G = np.array([GRAT_X, 0.0])
L2 = G + 1.5 * AX                           # the camera lens
F2 = 1.6


def focus(name: str) -> np.ndarray:
    return L2 + F2 * AX + F2 * math.tan(TH[name] - TH0) * PERP


def at_lens(p, u):
    """Where the ray p + t u meets the plane of the camera lens."""
    t = np.dot(L2 - p, AX) / np.dot(u, AX)
    return p + t * u


assert focus("violet")[1] < focus("red")[1]


def lens(c, centre, axis, half):
    """A thin convex lens across the axis at centre, half its height."""
    a = np.asarray(axis, float)
    p = np.array([-a[1], a[0]])
    ts = np.linspace(-math.pi / 2, 1.5 * math.pi, 60)
    pts = [centre + half * math.sin(t) * p + 0.09 * math.cos(t) * a for t in ts]
    c.polygon(pts, fill="series1!15", color="ink", width=style.VECTOR)


ALT = ("A side view of a spectrograph. Light from the telescope comes in from the left and converges to a focus on a "
       "narrow slit. Behind the slit the light spreads to a collimator lens, which makes it a parallel beam. The beam "
       "passes through a grating. Beyond it a violet beam and a red beam leave at different angles, upward to the "
       "right, and a camera lens brings each to its own focus on a detector, the violet one lower, nearer the axis, "
       "and the red one higher.")


@figure("a1-05-spectrograph", size=(FULL, 2.3), alt=ALT)
def spectrograph(c):
    # the light of the telescope converging on the slit
    for y in (-HB, HB):
        c.path([(0.0, 1.3 * y), (SLIT_X, 0.0)], color="ink", width=style.CONSTR)
    c.text((0.0, -1.3 * HB), "from the telescope", pos="below", gap=3)
    c.path([(SLIT_X, 0.05), (SLIT_X, 0.45)], color="ink", width=1.6)
    c.path([(SLIT_X, -0.05), (SLIT_X, -0.45)], color="ink", width=1.6)
    c.text((SLIT_X, 0.45), "slit", pos="above", gap=2)
    # the collimator and the parallel beam
    for y in (-HB, 0.0, HB):
        c.path([(SLIT_X, 0.0), (COLL_X, y)], color="ink", width=style.CONSTR)
        c.path([(COLL_X, y), (GRAT_X, y)], color="ink", width=style.CONSTR)
    lens(c, np.array([COLL_X, 0.0]), (1, 0), 0.55)
    c.text((COLL_X, -0.55), "collimator", pos="below", gap=3)
    # the grating
    c.path([(GRAT_X, -0.6), (GRAT_X, 0.6)], color="ink", width=1.0)
    for y in np.linspace(-0.56, 0.56, 15):
        c.path([(GRAT_X - 0.05, y), (GRAT_X + 0.05, y)], color="ink", width=style.CONSTR)
    c.text((GRAT_X, -0.6), "grating", pos="below", gap=3)
    # the two beams through the camera to the detector
    for name in ("violet", "red"):
        u = np.array([math.cos(TH[name]), math.sin(TH[name])])
        fp = focus(name)
        for y in (-HB, 0.0, HB):
            p = np.array([GRAT_X, y])
            q = at_lens(p, u)
            c.path([p, q, fp], color=COL[name], width=0.6)
        c.polygon([fp + 0.06 * np.array([math.cos(a), math.sin(a)]) for a in np.linspace(0, 2 * math.pi, 24)],
                  fill=COL[name], color="ink", width=0.3)
        c.text(fp, name, pos="right", gap=6)
    lens(c, L2, AX, 0.95)
    c.text(L2 - 0.95 * PERP, "camera", pos="below right", gap=3)
    d0 = L2 + F2 * AX
    c.path([d0 - 0.75 * PERP, d0 + 0.75 * PERP], color="ink", width=2.2)
    c.text(d0 - 0.75 * PERP, "detector", pos="below", gap=3)
    c.path([(0.0, 0.0), (GRAT_X + 2.0, 0.0)], color="muted", width=style.CONSTR, dash="dashed")
    s.not_to_scale(c, (5.6, -0.95))
