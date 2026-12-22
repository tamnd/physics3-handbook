"""F3, Chapter 11, fig:eig-checks. Four checks on the modes of the tower of ex:eig-tower.

K/k = [[2, -1, 0], [-1, 2, -1], [0, -1, 1]], M = m I, m = 0.200 kg, k = 800 N/m.
(a) Symmetry: K equals its transpose (asserted); the grid of K/k with its diagonal shaded, and the row sums 1, 0, 0
(asserted; only the row of the floor held by the ground is not zero). (b) Trace and determinant: the eigenvalues
0.198, 1.555 and 3.247 add up to the trace 5 and multiply to the determinant 1 (asserted); drawn as a bar of the three
eigenvalues end to end above a bar of the diagonal 2 + 2 + 1. (c) The shapes over the floors 0 (the ground) to 3:
the shape of mode j changes sign j - 1 times (asserted), and the shapes are orthogonal (asserted). (d) The Rayleigh
quotient of @eq:eig-rayleigh for the straight shape (1, 2, 3): x.Kx/x.Mx = 3k/(14 m), 4.66 Hz, above the lowest mode
at 4.48 Hz (asserted), on a scale of frequency from 4.3 to 4.8 Hz.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

M, K = 0.200, 800.0
KM = np.array([[2, -1, 0], [-1, 2, -1], [0, -1, 1]])
assert np.array_equal(KM, KM.T) and list(KM.sum(axis=1)) == [1, 0, 0]
LAM, V = np.linalg.eigh(KM.astype(float))
assert np.allclose(np.round(LAM, 3), (0.198, 1.555, 3.247))
assert abs(LAM.sum() - np.trace(KM)) < 1e-12 and abs(LAM.prod() - round(np.linalg.det(KM))) < 1e-12
assert np.trace(KM) == 5 and round(np.linalg.det(KM)) == 1
SH = [V[:, j] / np.abs(V[:, j]).max() for j in range(3)]
SH = [s if s[0] > 0 else -s for s in SH]
for j, s in enumerate(SH):
    full = np.concatenate([[0.0], s])
    assert int(np.sum(np.diff(np.sign(full[1:])) != 0)) == j
for i in range(3):
    for j in range(i + 1, 3):
        assert abs(SH[i] @ SH[j]) < 1e-12
X = np.array([1.0, 2.0, 3.0])
R = (X @ (K * KM) @ X) / (X @ (M * X))
F_R = math.sqrt(R) / (2 * math.pi)
F_1 = math.sqrt(LAM[0] * K / M) / (2 * math.pi)
assert abs(R - 3 * K / (14 * M)) < 1e-9 and round(F_R, 2) == 4.66 and round(F_1, 2) == 4.48 and F_R > F_1

ALT = ("Four panels. (a) A three by three grid of the numbers of K over k, 2, minus 1, 0; minus 1, 2, minus 1; 0, "
       "minus 1, 1, with its diagonal shaded, and the row sums 1, 0 and 0 beside it. (b) Two bars of "
       "the same length 5: the top one in three pieces, 0.198, 1.555 and 3.247, and the bottom one in pieces 2, 2 "
       "and 1. (c) The three mode shapes drawn over the floors from the ground to the top: mode 1 never crosses "
       "zero, mode 2 crosses once and mode 3 twice. (d) A scale of frequency from 4.3 to 4.8 hertz with a dot at "
       "4.48, the lowest mode, and an accent dot at 4.66, the bound from the straight shape, above it.")


@figure("f3-11-checks", size=(FULL, 3.4), panels=4, cols=2, share=False, alt=ALT)
def checks(a, b, c, d):
    for i in range(3):
        a.polygon([(i * 0.7 - 0.3, -i * 0.6 - 0.26), (i * 0.7 + 0.3, -i * 0.6 - 0.26), (i * 0.7 + 0.3, -i * 0.6 + 0.26),
                   (i * 0.7 - 0.3, -i * 0.6 + 0.26)], fill=tint("muted", 0.85), color="white", width=style.CTRL)
    for i in range(3):
        for j in range(3):
            a.label((j * 0.7, -i * 0.6), str(KM[i, j]), pos="center")
        a.label((2.3, -i * 0.6), str(KM[i].sum()), pos="center", color="accent")
    a.path([(-0.4, 0.35), (-0.5, 0.35), (-0.5, -1.55), (-0.4, -1.55)], color="ink", width=style.VECTOR)
    a.path([(1.8, 0.35), (1.9, 0.35), (1.9, -1.55), (1.8, -1.55)], color="ink", width=style.VECTOR)
    a.label((2.3, 0.35), r"\Sigma", pos="above", color="accent", gap=2)
    a.caption = r"$\mathsf{K} = \mathsf{K}^\mathsf{T}$"

    x = 0.0
    for v in LAM:
        b.polygon([(x, 0.6), (x + v, 0.6), (x + v, 1.0), (x, 1.0)], fill=tint("accent", 0.8), color="ink",
                  width=style.CTRL)
        x += v
    x = 0.0
    for v in np.diag(KM):
        b.polygon([(x, 0.0), (x + v, 0.0), (x + v, 0.4), (x, 0.4)], fill=tint("muted", 0.85), color="ink",
                  width=style.CTRL)
        b.label((x + v / 2, 0.2), str(v), pos="center")
        x += v
    b.label((LAM[2] / 2 + LAM[0] + LAM[1], 0.8), f"{LAM[2]:.3f}", pos="center")
    b.label((LAM[0] + LAM[1] / 2, 0.8), f"{LAM[1]:.3f}", pos="center")
    b.label((LAM[0], 1.0), f"{LAM[0]:.3f}", pos="above", gap=2)
    b.label((5.0, 0.5), "= 5", pos="right", gap=4)
    b.caption = r"$\lambda_1 + \lambda_2 + \lambda_3 = \operatorname{tr}\mathsf{K}/k$"

    f = ph.Frame(c, (0, 3), (-1.1, 1.1), box=(0, 0, 3.4, 1.8))
    f.axes("", "", xticks=[0, 1, 2, 3], yticks=[-1, 0, 1], over=0.2, xat=-1.1)
    c.path([f(0, 0), f(3, 0)], color="muted", width=style.CONSTR)
    for j, (s, dash) in enumerate(zip(SH, ("solid", "dashed", "dotted"))):
        full = np.concatenate([[0.0], s])
        f.curve(([0, 1, 2, 3], full), color="accent" if j == 0 else "ink", width=style.VECTOR, dash=dash)
        c.label(f(3, full[3]), str(j + 1), pos="right", gap=3)
    c.text(f(1.5, -1.1) + (0, -0.45), "floor", pos="center")
    c.caption = "the shapes"

    g = ph.Frame(d, (4.3, 4.8), (0, 1), box=(0, 0, 3.4, 1.0))
    d.path([g(4.3, 0), g(4.86, 0)], color="ink", width=style.AXIS, arrow="->")
    for t in (4.3, 4.4, 4.5, 4.6, 4.7, 4.8):
        d.tick(g(t, 0), (0, 1))
        d.label(g(t, 0), f"{t:.1f}", pos="below", gap=3)
    d.label(g(4.86, 0), r"f\ (\mathrm{Hz})", pos="right", gap=3)
    g.point(F_1, 0, r=2.6)
    d.label(g(F_1, 0), f"{F_1:.2f}", pos="above", gap=4)
    g.point(F_R, 0, color="accent", r=2.6)
    d.label(g(F_R, 0), f"{F_R:.2f}", pos="above", color="accent", gap=4)
    d.caption = "the bound"
