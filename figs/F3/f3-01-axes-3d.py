"""F3, Chapter 1, fig:vec-axes-3d. A vector in space, its three components and its direction angles.

a = (1.5, 2.0, 1.6), of length 2.968; the direction angles are alpha = 59.6, beta = 47.6 and gamma = 57.4 degrees,
and their cosines square to 1 (@eq:vec-direction-cosines, asserted). The dashed lines go from the tip of a down to
the foot (1.5, 2.0, 0) in the xy plane and from there to the x and y axes, and across to the z axis. Each angle is
drawn as an arc in the plane of a and its axis.
"""

import math

import numpy as np

from phb.figlib import figure, style

A = np.array([1.5, 2.0, 1.6])
LA = float(np.linalg.norm(A))
COS = A / LA
ANG = np.degrees(np.arccos(COS))
assert abs(LA - 2.968) < 5e-4 and abs(COS @ COS - 1) < 1e-12
assert np.allclose(ANG, (59.6, 47.6, 57.4), atol=0.05)
E = np.eye(3)

ALT = ("Three axes in space: x toward the lower left, y to the right and z up, a right-handed set. An arrow a goes "
       "from the origin up into the space between them. A dashed line drops from its tip to the xy plane, and two "
       "dashed lines go from that foot to the x axis and to the y axis; another goes from the tip across to the z "
       "axis. Thin arrows along the axes mark the components a x, a y and a z. Small arcs at the origin mark the "
       "angles alpha, beta and gamma between a and the x, y and z axes.")


def arc3(c, u, w, r, label, pos):
    """The arc of radius r from the axis u toward the vector w, in their plane, with its label at the middle."""
    u = u / np.linalg.norm(u)
    p = w - (w @ u) * u
    p /= np.linalg.norm(p)
    t1 = math.acos(float(u @ w / np.linalg.norm(w)))
    ts = np.linspace(0, t1, 40)
    c.path([r * (math.cos(t) * u + math.sin(t) * p) for t in ts], color="ink", width=style.CTRL)
    m = r * (math.cos(t1 / 2) * u + math.sin(t1 / 2) * p)
    c.label(m, label, pos=pos, gap=1.5)


@figure("f3-01-axes-3d", size=(3.6, 2.9), view=(35, 20), alt=ALT)
def axes3d(c):
    c.axes3(length=(2.4, 2.9, 2.4), labels=("x", "y", "z"), color="ink")
    foot = np.array([A[0], A[1], 0.0])
    c.segment3(A, foot, color="muted", width=style.CTRL, dash="dashed")
    c.segment3(foot, (A[0], 0, 0), color="muted", width=style.CTRL, dash="dashed")
    c.segment3(foot, (0, A[1], 0), color="muted", width=style.CTRL, dash="dashed")
    c.segment3(A, (0, 0, A[2]), color="muted", width=style.CTRL, dash="dashed")
    c.point(foot, r=1.4, color="muted")
    for k, (name, pos) in enumerate((("a_x", "above left"), ("a_y", "above"), ("a_z", "left"))):
        q = A[k] * E[k]
        c.segment3((0, 0, 0), q, color="ink", width=style.CURVE, arrow=True)
        c.label(q / 2 if k == 2 else q, name, pos=pos)
    c.segment3((0, 0, 0), A, color="accent", width=style.CURVE, arrow=True)
    c.label(A, "\\mathbf{a}", pos="above right", color="accent")
    arc3(c, E[0], A, 1.15, "\\alpha", "below")
    arc3(c, E[1], A, 0.95, "\\beta", "below right")
    arc3(c, E[2], A, 0.6, "\\gamma", "above")
