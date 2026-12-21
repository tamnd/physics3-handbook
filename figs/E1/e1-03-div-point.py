"""E1, Chapter 3, fig:gau-div-point. The field of a point charge, E proportional to r_hat/r^2, has zero divergence at
every point except the charge. (a) The field in a plane through the charge, with a small box away from the charge:
the flux that enters through its near face is equal to the flux that leaves through its far face and sides (the
numerical flux out of a box of side 0.4 at distance 1.2 is zero to 1e-6 of the flux through one face, assert); a
sphere round the charge has the flux q/eps0 however small it is. (b) A small uniform ball of radius a with the same
charge q has the density rho = 3q/(4 pi a^3) and the field kqr/a^3 inside: as a shrinks, the field outside does not
change, and the charge squeezes into a point. Shown: E/(kq) against r for a = 1, 0.7 and 0.5."""

import math

import numpy as np
from _e1_03 import Frame, charge

from phb.figlib import FULL, figure, style

GL_X, GL_W = np.polynomial.legendre.leggauss(12)


def e(p):
    r = np.linalg.norm(p)
    return p / r**3


def box_flux(c, s):
    """The flux of r_hat/r^2 out of the cube of side s centred at c, with 12 x 12 Gauss points on each face."""
    tot, face = 0.0, 0.0
    for ax in range(3):
        for sgn in (-1, 1):
            o = [k for k in range(3) if k != ax]
            f = 0.0
            for u, wu in zip(GL_X, GL_W):
                for v, wv in zip(GL_X, GL_W):
                    p = np.array(c, float)
                    p[ax] += sgn * s / 2
                    p[o[0]] += u * s / 2
                    p[o[1]] += v * s / 2
                    f += wu * wv * (s / 2) ** 2 * sgn * e(p)[ax]
            tot += f
            if ax == 0 and sgn == -1:
                face = f
    return tot, face


NET, FACE = box_flux((1.2, 0.3, 0.0), 0.4)
assert abs(NET) < 1e-6 * abs(FACE)
RS = np.linspace(0.001, 2.5, 600)


def ball(r, a):
    return np.where(r < a, r / a**3, 1 / np.maximum(r, 1e-9) ** 2)


ALT = ("(a) A point charge with its field lines pointing out in all directions. A small square away from the charge "
       "has lines that go in on the side near the charge and out on the far side, with net flux zero. A small dashed "
       "circle round the charge has the flux q over epsilon zero. (b) A graph of the field against r for three small "
       "balls with the same charge and radii 1, 0.7 and 0.5. Inside each ball the field rises in a straight line, "
       "steeper for the smaller ball; outside all three lie on the same one over r squared curve.")


@figure("e1-03-div-point", size=(FULL, 2.4), panels=2, ratios=(1, 1.25), share=False, alt=ALT)
def point(a, b):
    for j in range(16):
        t = 2 * math.pi * (j + 0.5) / 16
        u = np.array([math.cos(t), math.sin(t)])
        a.path([0.2 * u, 1.9 * u], color="ink", width=style.CTRL)
        a.arrow(1.45 * u, 1.55 * u, color="ink", width=style.CTRL)
    charge(a, (0, 0), 1, r=0.13)
    a.circle((0, 0), 0.4, color="accent", dash="dashed", width=style.VECTOR)
    a.path([(-0.42, 0), (-0.70, 0)], color="accent", width=style.CTRL)  # a leader along the gap between two lines
    a.label((-0.70, 0), r"q/\varepsilon_0", pos="left", color="accent", halo=True, gap=2)
    a.path([(1.0, 0.1), (1.4, 0.1), (1.4, 0.5), (1.0, 0.5)], color="accent", width=style.VECTOR, closed=True)
    a.label((1.4, 0.5), r"\Phi = 0", pos="above right", color="accent", halo=True)
    a.caption = r"$\nabla\cdot\mathbf{E} = 0$ away from $q$"

    f = Frame(b, (0, 2.5), (0, 4.5), (0, 0, 3.0, 2.2))
    f.axes(r"r", r"E/(kq)", xticks=(0, 0.5, 0.7, 1, 2), yticks=(0, 1, 2, 3, 4),
           xticklabels=("0", "0.5", "", "1", "2"))
    out = RS[RS >= 0.5]
    f.curve(out, 1 / out**2, color="ink", width=style.CURVE)
    for a_, col, dash in ((1.0, "ink", "dotted"), (0.7, "ink", "dashed"), (0.5, "accent", "solid")):
        wd = style.VECTOR if col == "ink" else style.CURVE
        rr = RS[RS <= a_]
        f.curve(rr, ball(rr, a_), color=col, width=wd, dash=dash)
        f.mark(a_, 1 / a_**2, color=col)
    b.label(f(1.0, 1.0), "a = 1", pos="above right", halo=True)
    b.label(f(0.7, 1 / 0.49), "a = 0.7", pos="above right", halo=True)
    b.label(f(0.5, 4.0), "a = 0.5", pos="above right", color="accent", halo=True)
    b.label(f(1.6, 1 / 1.6**2), r"1/r^2", pos="above right")
    b.caption = "the charge squeezes to a point"
