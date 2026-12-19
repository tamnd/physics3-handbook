"""E1, Chapter 3, fig:gau-ball-field. The field of a uniform ball and of a thin shell, both of radius R and charge
Q, from Gauss's law: E = kQr/R^3 inside the ball, E = 0 inside the shell, and kQ/r^2 outside both. The dots are a test
with Coulomb's law alone: the ball is filled with a cubic lattice of 4169 equal point charges (spacing R/10), and the
field is summed at the centres of lattice cells on a diagonal, where no charge sits close. The sums agree with the
line of Gauss's law to within the graininess of the lattice (assert, 1 percent)."""

import numpy as np
from _e1_03 import Frame, field3

from phb.figlib import WIDE, figure, style

H = 0.1
g = np.arange(-1.0, 1.0 + 1e-9, H)
X, Y, Z = np.meshgrid(g, g, g, indexing="ij")
P = np.stack([X.ravel(), Y.ravel(), Z.ravel()], axis=1)
SRC = P[(P * P).sum(axis=1) <= 1.0 + 1e-9]
Q = np.full(len(SRC), 1.0 / len(SRC))
DIAG = np.array([1.0, 1.0, 1.0]) / np.sqrt(3)
MS = (0, 1, 2, 3, 4, 5, 7, 9, 11, 14)
RS = [(m + 0.5) * H * np.sqrt(3) for m in MS]
DOTS = [float(field3(SRC, Q, (m + 0.5) * H * np.ones(3)) @ DIAG) for m in MS]


def gauss(r):
    return r if r < 1 else 1 / r**2


assert all(abs(v - gauss(r)) < 0.01 * gauss(r) for r, v in zip(RS, DOTS)), list(zip(RS, DOTS))

ALT = ("A graph of the field against r over R from 0 to 3 for two bodies with the same charge and radius. For a "
       "uniform ball the field grows in a straight line from zero at the centre to its largest value at the surface, "
       "then falls as one over r squared. For a thin shell the field is zero inside and jumps to the same largest "
       "value at the surface. Dots summed from many point charges in the ball lie on the line of the ball.")


@figure("e1-03-ball-field", size=(WIDE, 2.4), alt=ALT)
def ball(c):
    f = Frame(c, (0, 3.0), (0, 1.15), (0, 0, 4.4, 2.5))
    f.axes(r"r/R", r"E\,/\,(kQ/R^2)", xticks=(0, 0.5, 1, 1.5, 2, 2.5, 3), yticks=(0, 0.25, 0.5, 0.75, 1))
    f.curve([0, 1], [0, 1], color="accent")
    xs = np.linspace(1, 3, 200)
    f.curve(xs, 1 / xs**2, color="accent")
    f.curve([0, 0.995], [0.005, 0.005], color="ink", width=style.VECTOR, dash="dashed")
    c.path([f(1.0, 0.005), f(1.0, 1.0)], color="ink", width=style.VECTOR, dash="dashed")
    for r, v in zip(RS, DOTS):
        f.mark(r, v, color="ink")
    c.label(f(0.55, 0.55), r"\frac{kQr}{R^3}", pos="above left", color="accent")
    c.label(f(1.7, 1 / 1.7**2), r"\frac{kQ}{r^2}", pos="above right", color="accent")
    c.text(f(1.9, 0.0), "shell: E = 0 inside", pos="above", color="ink", size="small")
    c.text(f(0.5, 0.3), "ball", pos="right", color="accent")
