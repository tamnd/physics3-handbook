"""E1, Chapter 10, fig:far-sign-rule. The signs in Faraday's law; not to scale.

A flat disc lies level and is seen from a little above (ring_points of _e1_10, axis "y"). (a) Its normal n points up,
and the positive direction round its edge goes counterclockwise seen from above (right-hand rule with the thumb along
n): on the near edge it goes from left to right. (b) A field B along n grows, so the flux grows and the emf is
negative: the induced current I goes clockwise seen from above (ring sense -1) and its own field B_ind points down,
against n.
"""

import math

import numpy as np
from _e1_10 import ring, ring_points

from phb.figlib import WIDE, figure, style

R, TILT = 1.0, 0.3


def near_arc(t0, t1, k=1.18):
    """Points a little outside the edge of the disc, from the parameter t0 to t1 (near half: 0 < t < pi)."""
    t = np.linspace(t0, t1, 40)
    return np.stack([k * R * np.cos(t), -TILT * k * R * np.sin(t)], axis=1)


# about +y (up) counterclockwise goes with decreasing t, so on the near edge (t near pi/2) it goes to +x
POS = near_arc(0.5 * math.pi + 0.55, 0.5 * math.pi - 0.55)
assert POS[-1, 0] > POS[0, 0]
# the up vector n, the near-edge direction +x and the radius toward the reader (-y on the page, +depth): the
# right-hand rule n = r x v with r toward the reader and v along +x gives up, so +x on the near edge is positive
r_, v_ = np.array([0, 0, 1.0]), np.array([1.0, 0, 0])   # (x, up, toward the reader)
assert np.cross(r_, v_)[1] > 0

ALT = ("Two panels, each with a flat disc seen from a little above. (a) The normal n points up from the centre, "
       "and a curved arrow on the near edge goes from left to right, the positive direction. (b) B arrows go up "
       "through the disc and grow. The induced current I on the near edge goes from right to left, and a dashed "
       "arrow B ind points down through the centre.")


def disc(c):
    _, pts, _ = ring_points((0, 0), R, axis="y", tilt=TILT)
    c.region(pts, color="muted", k=0.85)


@figure("e1-10-sign-rule", size=(WIDE, 2.3), panels=2, alt=ALT)
def sign_rule(a, b):
    disc(a)
    ring(a, (0, 0), R, axis="y", tilt=TILT)
    a.arrow((0, 0), (0, 1.1), color="ink", label=r"\hat{\mathbf{n}}", pos="above")
    a.path(POS, color="ink", width=style.VECTOR, arrow="->")
    a.text((0, -TILT * 1.18 * R - 0.12), "positive direction", pos="below", size="small")
    a.caption = "the normal"

    disc(b)
    for x in (-0.85, -0.5, 0.5, 0.85):
        b.arrow((x, -1.0), (x, 1.0), color="accent", width=style.VECTOR,
                label=r"\mathbf{B}" if x == 0.85 else None, pos="right")
    b.text((0.85 + 0.12, 0.62), "grows", pos="right", size="small", color="accent")
    ring(b, (0, 0), R, axis="y", tilt=TILT, sense=-1, label="I", pos="below", at=0.5 * math.pi + 0.27)
    b.arrow((0, 0.75), (0, -0.85), color="accent", width=style.VECTOR, dash="dashed",
            label=r"\mathbf{B}_\mathrm{ind}", pos="right")
    b.caption = "a growing field"
