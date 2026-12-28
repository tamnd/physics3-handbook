"""F4, Chapter 12, fig:tns-predict. The wooden cube of the prediction, 5.0 cm on a side, on two threads 6.0 cm apart
tied to a light straw, in three ways. Drawn to a scale of 10 units per metre, the threads 0.8 units long.

Each panel turns the cube so that one line through its centre is upright, and draws it with an orthographic camera
(azimuth -60, elevation 15 degrees), so that upright lines stay upright: (a) the line through the centres of two
opposite faces, (b) the diagonal of a face (the cube turned by 45 degrees about a horizontal edge direction), (c) the
diagonal from corner to corner (the cube turned so that (1, 1, 1) points up). Only the faces that look toward the
camera are drawn, with three tints. The straw is drawn at the top point of the cube.
"""

import itertools
import math

import numpy as np

from phb.figlib import Camera, WIDE, figure, style, tint
from phb.figlib import physics as ph

S, A, D, H = 10.0, 0.050, 0.060, 0.8
CAM = Camera(-60.0, 15.0)

ALT = ("Three drawings of a wooden cube hanging from a ceiling on two threads tied to a short straw at its top. (a) A "
       "face on top: the dashed upright line goes through the centres of the top and bottom faces. (b) The cube "
       "turned onto an edge: the dashed line is the diagonal of a face. (c) The cube standing on a corner: the dashed "
       "line goes from the top corner to the bottom corner through the centre.")


def turned(axis):
    """The rotation that takes the unit vector along axis to (0, 0, 1)."""
    u = np.asarray(axis, float) / np.linalg.norm(axis)
    z = np.array([0.0, 0.0, 1.0])
    v, c = np.cross(u, z), float(u @ z)
    if np.linalg.norm(v) < 1e-12:
        return np.eye(3)
    k = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
    return np.eye(3) + k + k @ k / (1 + c)


AXES = [(0, 0, 1), (1, 0, 1), (1, 1, 1)]
for ax in AXES:
    r = turned(ax)
    assert np.allclose(r @ r.T, np.eye(3)) and np.allclose(r @ (np.array(ax) / np.linalg.norm(ax)), (0, 0, 1))


def cube(c, axis):
    r = turned(axis)
    a = S * A / 2
    verts = {s: r @ (a * np.array(s, float)) for s in itertools.product((-1, 1), repeat=3)}
    top = max(v[2] for v in verts.values())
    for k in range(3):
        for sgn in (-1, 1):
            n = np.zeros(3)
            n[k] = sgn
            n = r @ n
            if n @ CAM.eye <= 1e-9:
                continue
            face = [s for s in verts if s[k] == sgn]
            o = [i for i in range(3) if i != k]
            face.sort(key=lambda s: math.atan2(s[o[1]], s[o[0]]))
            shade = 0.55 + 0.4 * abs(n[2]) if n[2] > 0 else 0.7
            c.path([CAM.project(verts[s]) for s in face], color="ink", width=style.CTRL, closed=True,
                   fill=tint("ink", min(0.92, shade)))
    c.path([CAM.project((0, 0, -a * 1.9)), CAM.project((0, 0, top + H))], color="muted", width=style.CTRL,
           dash="dashed")
    p = CAM.project((0, 0, top))
    c.path([(p[0] - 0.4, p[1]), (p[0] + 0.4, p[1])], color="ink", width=style.CURVE)
    for x in (-S * D / 2, S * D / 2):
        c.path([(p[0] + x, p[1]), (p[0] + x, p[1] + H)], color="ink", width=style.CONSTR)
    ph.ceiling(c, p[0] - 0.5, p[0] + 0.5, p[1] + H)


@figure("f4-12-predict", size=(WIDE, 2.0), panels=3, alt=ALT)
def predict(a, b, c):
    cube(a, AXES[0])
    a.caption = "through two faces"
    cube(b, AXES[1])
    b.caption = "along a face diagonal"
    cube(c, AXES[2])
    c.caption = "corner to corner"
