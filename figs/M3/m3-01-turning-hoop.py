"""M3, Chapter 1, fig:cns-turning-hoop. A hoop that a motor turns at the rate Omega about its vertical diameter, seen
at a slant: the plane of the hoop makes the angle BETA with the page, so the hoop is an ellipse. The bead is at the
angle theta from the lowest point. The push of the hoop that carries the bead round is across the plane of the hoop,
drawn as an arrow; a curved arrow at the top of the axle shows Omega."""

import math

import numpy as np

import _m3_01 as k
from phb.figlib import FULL, figure, style

BETA = math.radians(55)
TH = math.radians(60)


def hp(theta, r=1.0):
    """A point of the hoop at the angle theta from the lowest point, in the page."""
    return np.array([r * math.sin(theta) * math.cos(BETA), -r * math.cos(theta)])


ALT = ("A vertical axle with a box marked motor at its foot. A hoop is fixed to the axle along a diameter and is "
       "seen at a slant, as an ellipse. A bead on the lower right part of the hoop is at the angle theta from the "
       "lowest point. A curved arrow round the top of the axle is marked capital omega. An arrow from the bead "
       "across the plane of the hoop is marked push of the hoop.")


@figure("m3-01-turning-hoop", size=(0.68 * FULL, 2.7), alt=ALT)
def turning(c):
    c.view(-1.2, 2.3, -1.75, 1.6)
    c.segment((0, -1.45), (0, 1.35), color="ink", width=style.CURVE)
    c.rounded_rect(-0.3, -1.75, 0.3, -1.45, 0.05, color="ink", width=0.9)
    c.text((0, -1.6), "motor", pos="center", size="footnotesize")
    pts = [hp(t) for t in np.linspace(0, 2 * math.pi, 181)]
    c.path(pts, color="ink", width=style.CURVE, closed=True)
    # Omega: a flat curved arrow round the top of the axle
    ring = [np.array([0.28 * math.cos(a), 1.2 + 0.08 * math.sin(a)]) for a in np.linspace(-2.6, 2.2, 40)]
    c.path(ring, color="ink", width=style.VECTOR, arrow="->")
    c.label((0.3, 1.2), r"\Omega", pos="right", gap=3)
    p = hp(TH)
    c.segment((0, 0), (0, -1.0), color="muted", width=style.CTRL, dash="dashed")
    c.segment((0, 0), p, color="muted", width=style.CTRL)
    arc = [hp(t, 0.32) for t in np.linspace(0, TH, 20)]
    c.path(arc, color="ink", width=style.CTRL)
    c.label(hp(TH / 2, 0.32), r"\theta", pos="below right", gap=2)
    c.arrow(p, p + np.array([0.6, 0.05]), color="accent", width=style.VECTOR)
    c.text(p + np.array([0.25, -0.02]), "push of the hoop", pos="below right", gap=4, color="accent")
    k.bead(c, p)
