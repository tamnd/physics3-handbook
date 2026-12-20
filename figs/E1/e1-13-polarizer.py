"""E1, Chapter 13, fig:emw-polarizer. Unpolarized light through two polarizers, P1 and P2, in space.

The light goes along +z (to the right). P1 has its axis along x (up). P2 has its axis turned by theta = 50 deg from
x. Before P1: E in many directions (a star of arrows). Between the sheets: E along x with the length E0. On P2: the
part E0 cos(theta) along its axis passes; behind P2 the field is along the axis of P2 with that length.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style

TH = math.radians(50)


def P(z, x, y):
    """z to the right, x up, y toward the viewer, as a rotation (x, y, z) -> (z, -y, x)."""
    return (z, -y, x)


ALT = ("A drawing in space. Light moves to the right along an axis. On the left, a star of arrows in many directions "
       "shows unpolarized light. It meets a first square sheet, P1, whose axis is drawn as vertical lines. Between "
       "the sheets a single vertical arrow shows the field E. A second sheet, P2, has its lines turned by the angle "
       "theta. On P2 the field arrow and its part along the axis of P2 are drawn. Behind P2 a shorter arrow along "
       "the axis of P2 shows the field that passes.")


def sheet(c, z0, ang, name):
    s = 1.15
    corners = [P(z0, -s, -s), P(z0, s, -s), P(z0, s, s), P(z0, -s, s)]
    c.polygon3(corners, fill="muted", k=0.9, opacity=0.6)
    u = np.array([math.cos(ang), math.sin(ang)])          # the axis in the plane of (x, y)
    n = np.array([-u[1], u[0]])
    for t in np.linspace(-0.8, 0.8, 5):
        p, q = t * n - 0.95 * u, t * n + 0.95 * u
        if np.max(np.abs(p)) <= s and np.max(np.abs(q)) <= s:
            c.segment3(P(z0, p[0], p[1]), P(z0, q[0], q[1]), color="muted", width=style.CONSTR)
    c.text(P(z0, s, -s), name, pos="above", size="small")


@figure("e1-13-polarizer", size=(FULL, 2.3), view=(-62, 16), alt=ALT)
def polarizer(c):
    c.segment3(P(-1.5, 0, 0), P(7.2, 0, 0), color="muted", width=style.AXIS, arrow=True)
    for k in range(6):
        a = k * math.pi / 6
        u = 0.8 * np.array([math.cos(a), math.sin(a)])
        c.segment3(P(-0.8, 0, 0), P(-0.8, u[0], u[1]), color="ink", width=style.CTRL, arrow=True)
        c.segment3(P(-0.8, 0, 0), P(-0.8, -u[0], -u[1]), color="ink", width=style.CTRL, arrow=True)
    sheet(c, 0.6, 0.0, "P1")
    c.segment3(P(2.2, 0, 0), P(2.2, 0.9, 0), color="ink", width=style.VECTOR, arrow=True)
    c.label(P(2.2, 0.9, 0), "\\mathbf{E}", pos="above")
    sheet(c, 4.0, TH, "P2")
    # on P2: E and its part along the axis
    e_on = np.array([0.9, 0.0])
    u = np.array([math.cos(TH), math.sin(TH)])
    part = (e_on @ u) * u
    c.segment3(P(4.0, 0, 0), P(4.0, e_on[0], e_on[1]), color="ink", width=style.VECTOR, arrow=True)
    c.segment3(P(4.0, 0, 0), P(4.0, part[0], part[1]), color="accent", width=style.VECTOR, arrow=True)
    c.segment3(P(4.0, e_on[0], e_on[1]), P(4.0, part[0], part[1]), color="muted", width=style.CTRL, dash="dashed")
    c.label(P(4.0, 0.5, 0.18), "\\theta", pos="center", size="small")
    c.segment3(P(5.8, 0, 0), P(5.8, part[0], part[1]), color="accent", width=style.VECTOR, arrow=True)
