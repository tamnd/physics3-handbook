"""F3, Chapter 11, fig:eig-plate-axes. The principal axes of a plate about its corner, ex:eig-plate.

A plate of M = 1.0 kg, a = 0.30 m along x by b = 0.20 m along y, about its corner, for turns about axes in its plane:
I = [[M b^2/3, -M a b/4], [-M a b/4, M a^2/3]] = [[0.01333, -0.015], [-0.015, 0.03]] kg m^2 (asserted). Its
eigenvalues 0.00451 and 0.03883 kg m^2 have the axes at 30.5 and 120.5 degrees to the long side (asserted); the
diagonal is at 33.7 degrees (dashed). (a) The two principal axes (accent) and the diagonal. (b) A spin omega along the
long edge, (1, 0): L = I omega = (0.01333, -0.015), at -48.4 degrees, 48 degrees away from omega (asserted). (c) A spin
along the first principal axis: L = 0.00451 omega lies along omega. The arrows of L show its direction; their lengths are
not to scale. The drawing is in metres.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

M, A, B = 1.0, 0.30, 0.20
I = np.array([[M * B ** 2 / 3, -M * A * B / 4], [-M * A * B / 4, M * A ** 2 / 3]])
assert np.allclose(np.round(I, 5), [[0.01333, -0.015], [-0.015, 0.03]])
LAM, V = np.linalg.eigh(I)
assert np.allclose(np.round(LAM, 5), (0.00451, 0.03883))
ANG = [math.degrees(math.atan2(V[1, i], V[0, i])) % 180 for i in range(2)]
assert [round(t, 1) for t in ANG] == [30.5, 120.5]
DIAG = math.degrees(math.atan2(B, A))
assert round(DIAG, 1) == 33.7
L_EDGE = I @ np.array([1.0, 0.0])
TILT = math.degrees(math.atan2(L_EDGE[1], L_EDGE[0]))
assert round(TILT, 1) == -48.4
U1 = np.array([math.cos(math.radians(ANG[0])), math.sin(math.radians(ANG[0]))])
assert np.allclose(I @ U1, LAM[0] * U1)

ALT = ("Three panels of a flat rectangular plate, 0.30 by 0.20 metres, with one corner at the origin. (a) Two accent "
       "lines through the corner, the principal axes, at 30.5 degrees and 120.5 degrees to the long side, and a "
       "dashed diagonal at 33.7 degrees, close to the first axis but not on it. (b) A spin arrow omega along the long "
       "edge, and an accent arrow L pointing down to the right, 48 degrees away from it. (c) A spin arrow along the "
       "first principal axis, with the accent arrow L along it.")


def plate(c):
    c.polygon([(0, 0), (A, 0), (A, B), (0, B)], fill=tint("muted", 0.85), color="ink", width=style.VECTOR)
    c.point((0, 0), r=2.0)
    c.view(-0.12, 0.42, -0.25, 0.32)


@figure("f3-11-plate-axes", size=(FULL, 2.1), panels=3, alt=ALT)
def plate_axes(a, b, c):
    plate(a)
    a.path([(0, 0), (A, B)], color="muted", width=style.CTRL, dash="dashed")
    for t, r in zip(ANG, (0.38, 0.22)):
        u = np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])
        a.path([(0, 0), r * u], color="accent", width=style.CURVE)
    a.angle((0, 0), (0.1, 0), 0.1 * U1, label=f"{ANG[0]:.1f}^\\circ", r=26)
    a.caption = "the principal axes"

    plate(b)
    b.arrow((0, 0), (0.36, 0), color="ink", width=style.CURVE, label=r"\boldsymbol{\omega}", pos="above")
    b.arrow((0, 0), 10 * L_EDGE, color="accent", width=style.CURVE, label=r"\mathbf{L}", pos="right")
    b.angle((0, 0), 10 * L_EDGE, (0.1, 0), label="48^\\circ", r=18)
    b.caption = "a spin along the edge"

    plate(c)
    c.arrow((0, 0), 0.36 * U1, color="ink", width=style.CURVE, label=r"\boldsymbol{\omega}", pos="right")
    c.arrow((0, 0), 0.24 * U1, color="accent", width=style.CURVE + 0.6)
    c.label(0.24 * U1, r"\mathbf{L}", pos="below right", color="accent", gap=3)
    c.caption = "a spin along an axis"
