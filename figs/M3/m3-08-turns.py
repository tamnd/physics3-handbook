"""M3, Chapter 8, fig:gyr-turns. The three turns of the Euler angles of z-x-z (eq:gyr-r), drawn in space with
phi = 40, theta = 35 and psi = 50 degrees. (a) The turn by phi about z takes the axis x to the line of nodes n. (b)
The turn by theta about n takes z to the axis e3 of the body. (c) The turn by psi about e3 takes n to the body axis
e1. In each panel the axes before the turn are grey and the axes after it are black; the axes are the columns of the
products of _m3_08.rot."""

import math

import numpy as np

import _m3_08 as k
from phb.figlib import FULL, figure, style

PHI, TH, PSI = math.radians(40), math.radians(35), math.radians(60)
A = k.rot("z", PHI)
B = A @ k.rot("x", TH)
C = B @ k.rot("z", PSI)
assert np.allclose(A[:, 0], k.nodes(PHI)) and np.allclose(B[:, 2], k.axis(PHI, TH))
assert np.allclose(C, k.euler_matrix(PHI, TH, PSI))
ALT = ("Three drawings of axes in space. (a) The grey axes x, y and z. A turn by the angle phi about z, marked by an "
       "arc in the floor plane, takes x to a black axis n, the line of nodes, and y to y prime. (b) A turn by theta "
       "about n, marked by an arc, tips z over to the black axis e 3, and y prime to y double prime. (c) A turn by psi "
       "about e 3, marked by an arc at right angles to e 3, takes n to the black axis e 1 and y double prime to e 2.")


def axes(c, m, names, color, pos, skip=()):
    for i in range(3):
        if i in skip:
            continue
        e = m[:, i]
        c.segment3((0, 0, 0), 1.0 * e, color=color, width=style.VECTOR if color == "ink" else style.CTRL, arrow=True)
        c.label(1.0 * e, names[i], pos=pos[i], color=color, gap=2)


@figure("m3-08-turns", size=(FULL, 2.0), panels=3, ratios=(1.0, 1.0, 1.0), view=(-30, 22), alt=ALT)
def turns(a, b, c):
    eye = np.eye(3)
    axes(a, eye, ("x", "y", "z"), "muted", ("below", "right", "above"))
    axes(a, A, ("n", "y'", ""), "ink", ("below left", "below right", "above"), skip=(2,))
    m = k.arc3(a, (0, 0, 0), eye[:, 0], A[:, 0], 0.55)
    a.label(m, r"\phi", pos="below right", gap=2)
    a.caption = r"turn by $\phi$ about $z$"

    axes(b, A, ("n", "y'", "z"), "muted", ("below left", "right", "above"))
    axes(b, B, ("", "y''", r"\mathbf{e}_3"), "ink", ("below", "above right", "above left"), skip=(0,))
    m = k.arc3(b, (0, 0, 0), A[:, 2], B[:, 2], 0.6)
    b.label(m, r"\theta", pos="above", gap=1.5)
    b.caption = r"turn by $\theta$ about $n$"

    axes(c, B, ("n", "y''", r"\mathbf{e}_3"), "muted", ("below left", "above right", "above left"))
    axes(c, C, (r"\mathbf{e}_1", r"\mathbf{e}_2", ""), "ink", ("right", "right", "above"), skip=(2,))
    m = k.arc3(c, (0, 0, 0), B[:, 0], C[:, 0], 0.55)
    c.label(m, r"\psi", pos="right", gap=1.5)
    c.caption = r"turn by $\psi$ about $\mathbf{e}_3$"
