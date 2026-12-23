"""E3, Chapter 6, fig:frs-exr-fingerprint. A finger on the face of a prism (n = 1.52), seen from the side and not to
scale.

The prism has a right angle at its lowest corner and its long face on top, where the finger rests. The skin has
ridges that touch the glass and valleys between them that hold air (period and depth drawn far larger than to
scale). Two parallel beams enter the left face along its normal and meet the top face at 45 degrees. Beam A meets it
under a valley: 45 degrees is past the critical angle against air, 41.14 degrees (asserted), so it reflects totally,
leaves the right face along its normal and goes to the camera. Beam B meets it under a ridge: 45 degrees is short of
the critical angle against skin (n = 1.40), 67.08 degrees (asserted), so it enters the skin, at 50.15 degrees from
the normal (asserted, not marked), and only a weak reflection (dashed) goes on.
"""

import math

import numpy as np

from _e3_06 import W, ray
from phb.figlib import figure, style

N_P, N_SKIN = 1.52, 1.40
assert round(math.degrees(math.asin(1 / N_P)), 2) == 41.14
assert round(math.degrees(math.asin(N_SKIN / N_P)), 2) == 67.08
T_SKIN = math.degrees(math.asin(N_P * math.sin(math.radians(45.0)) / N_SKIN))
assert round(T_SKIN, 2) == 50.15

HALF = 1.8                      # the half width of the top face; the right angle is at (0, -HALF)
PER, DEPTH = 1.0, 0.25          # the ridges of the skin
X_RIDGE = 0.4                   # a ridge here; valleys halfway between ridges
XA, XB = -0.1, X_RIDGE - PER    # where beams A and B meet the top face
assert abs(((XA - X_RIDGE) / PER) % 1 - 0.5) < 1e-12
UP = np.array([1.0, 1.0]) / math.sqrt(2)     # the beams inside, before the top face
DN = np.array([1.0, -1.0]) / math.sqrt(2)    # after it

ALT = ("A finger resting on the top face of a glass prism, labelled n = 1.52, seen from the side. The skin has "
       "ridges that touch the glass and valleys between them that hold air. Two parallel beams of light enter the "
       "left face of the prism and meet the top face at 45 degrees. The beam under a valley reflects totally, "
       "leaves through the right face and reaches a camera. The beam under a ridge passes into the skin, and only "
       "a weak reflection, drawn dashed, goes on.")


def skin(x):
    s = math.sin(math.pi * (x - X_RIDGE) / PER) ** 2
    return DEPTH * min(1.0, max(0.0, (s - 0.4) / 0.6))


def _left(x_top):
    """Where a beam that meets the top face at x_top enters the left face (x + y = -HALF)."""
    t = (x_top + HALF) / 2
    return np.array([x_top - t, -t])


def _right(x_top):
    """Where a beam from x_top on the top face meets the right face (x - y = HALF)."""
    t = (HALF - x_top) / 2
    return np.array([x_top + t, -t])


@figure("e3-06-exr-fingerprint", size=(W(0.8), 3.0), alt=ALT)
def fingerprint(c):
    # the finger: a fill with the skin as its lower edge, open at the top
    xs = np.linspace(-1.75, 1.75, 281)
    prof = [(x, skin(x)) for x in xs]
    c.path(prof + [(1.75, 1.0), (-1.75, 1.0)], color=None, closed=True, fill="accent!10")
    c.path(prof, color="ink", width=style.CTRL)
    # the prism
    c.path([(-HALF, 0), (HALF, 0), (0, -HALF)], color="ink", width=style.CTRL, closed=True, fill="muted!35")
    # beam A, under a valley: total reflection to the camera
    a_in = _left(XA)
    a_out = _right(XA)
    cam = a_out + 1.25 * DN
    ray(c, a_in - 0.9 * UP, a_in, width=style.CURVE, at=0.55)
    c.segment(a_in, (XA, 0), color="accent", width=style.CURVE)
    ray(c, (XA, 0), a_out, width=style.CURVE, at=0.5)
    c.segment(a_out, cam - 0.3 * DN, color="accent", width=style.CURVE)
    # beam B, under a ridge: into the skin, and a weak reflection
    b_in = _left(XB)
    b_out = _right(XB)
    ray(c, b_in - 0.9 * UP, b_in, width=style.CURVE, at=0.55)
    c.segment(b_in, (XB, 0), color="accent", width=style.CURVE)
    ts = math.radians(T_SKIN)
    ray(c, (XB, 0), (XB + 0.5 * math.sin(ts), 0.5 * math.cos(ts)), width=style.CURVE, at=0.9)
    c.segment((XB, 0), b_out, color="accent!45", width=style.VECTOR, dash="dashed")
    c.segment(b_out, b_out + 0.5 * DN, color="accent!45", width=style.VECTOR, dash="dashed")
    # the camera: a box with a lens toward the beam
    nrm = np.array([1.0, 1.0]) / math.sqrt(2)
    box = [cam + s1 * 0.22 * DN + s2 * 0.17 * nrm for s1, s2 in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    c.path(box, color="ink", width=style.CTRL, closed=True, fill="muted!60")
    lens = [cam - 0.22 * DN - 0.1 * nrm, cam - 0.22 * DN + 0.1 * nrm, cam - 0.34 * DN + 0.13 * nrm,
            cam - 0.34 * DN - 0.13 * nrm]
    c.path(lens, color="ink", width=style.CTRL, closed=True, fill="muted!60")
    c.text(cam + 0.25 * nrm, "camera", pos="right", gap=4)
    # the normal and the angle at A
    c.segment((XA, 0), (XA, -0.6), color="muted", width=style.CONSTR, dash="dashed")
    c.angle(np.array([XA, 0.0]), np.array([XA, 0.0]) - UP, (XA, -0.6), r"45^\circ", r=18)
    # the labels
    c.text(a_in - 0.9 * UP, "light", pos="below left", gap=2)
    c.label((0, -HALF), r"n = 1.52", pos="below", gap=4)
    for q0, p1, text, pos in (((XA, 0.5 * DEPTH), (0.55, 1.05), "valley", "above right"),
                              ((XB - PER + 0.05, 0.04), (-2.05, 0.5), "ridge", "left")):
        c.segment(q0, p1, color="muted", width=style.CONSTR)
        c.text(p1, text, pos=pos, gap=2)
    c.text((-1.0, 0.72), "skin", pos="center")
