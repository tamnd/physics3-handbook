"""E1, Chapter 2, fig:efl-rod-element. The field of a rod of length L and charge Q on its bisector. (a) The element
dq = lambda dy at height y gives dE at P, at the distance r = sqrt(x^2 + y^2), with the parts dE_x and dE_y.
(b) The element at -y gives the same dE_x and the opposite dE_y: the parts along the rod cancel in pairs."""

import math

import numpy as np

from phb.figlib import WIDE, figure

ALT = ("Two panels with a vertical charged rod and a point P at a distance x to its right, level with the middle of "
       "the rod. In the first panel a short piece dq of the rod at height y sends an arrow dE to P, pointing away "
       "from the piece, with its horizontal and vertical parts drawn. In the second panel a second piece at -y sends "
       "a mirror image arrow; the vertical parts cancel and the horizontal parts add.")

L, X, Y = 4.0, 2.4, 1.2
DE = 1.3      # the drawn length of each dE
P = np.array([X, 0.0])


def rod(c):
    c.path([(0.0, -L / 2), (0.0, L / 2)], color="accent", width=3.2)
    c.brace((-0.7, -L / 2), (-0.7, L / 2), label="L")
    c.segment((0, 0), P, color="muted", width=0.4, dash="dashed")
    c.point(P)


def element(c, y, lab=True, at=0.6):
    e = np.array([0.0, y])
    c.path([(0.0, y - 0.12), (0.0, y + 0.12)], color="ink", width=4.0, layer=3)
    c.segment(e, P, color="muted", width=0.4)
    d = (P - e) / np.linalg.norm(P - e)
    v = DE * d
    c.arrow(P, P + v, label=r"\mathrm{d}\mathbf{E}", pos="below left" if y > 0 else "above left", at=at)
    c.helper(P, P + np.array([v[0], 0.0]))
    c.helper(P + np.array([v[0], 0.0]), P + v)
    return e, v


@figure("e1-02-rod-element", size=(WIDE, 2.4), panels=2, alt=ALT)
def rodfig(a, b):
    for c in (a, b):
        c.view(-1.3, 4.85, -2.35, 2.35)
        rod(c)
    e, v = element(a, Y)
    a.label(P, "P", pos="above", gap=4)
    b.label(P, "P", pos="below", gap=4)
    a.label(e, r"\mathrm{d}q", pos="above right", gap=6)
    a.brace((-0.18, 0.05), (-0.18, Y), label="y")
    a.label((P + e) / 2, "r", pos="above right", gap=2)
    a.label(P + np.array([v[0] / 2, 0.0]), r"\mathrm{d}E_x", pos="above", gap=3)
    a.label(P + np.array([v[0], v[1] / 2]), r"\mathrm{d}E_y", pos="right", gap=3)
    a.brace((X, -0.12), (0.1, -0.12), label="x")
    for y in (Y, -Y):
        _, v = element(b, y, at=0.85)
    # the sum of the two drawn arrows: the dE_y cancel and the dE_x add
    b.arrow(P, P + np.array([2 * v[0], 0.0]), color="accent", width=1.2)
    assert abs(2 * v[0] - 2 * DE * X / math.hypot(X, Y)) < 1e-12
