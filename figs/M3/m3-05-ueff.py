"""M3, Chapter 5, fig:orb-ueff. Effective potentials, in units with mu = 1. (a) The pull kappa/r^2 with kappa = 1:
U_eff = -1/r + l^2/(2 r^2) for l = 0.8, 1.0 and 1.4. The level E = -0.42 meets the curve of l = 1 at the turning
points r1 = 5/7 = 0.714 and r2 = 5/3 = 1.667. (b) The spring force -k r with k = 1: the potential r^2/2 (dashed), the barrier
l^2/(2 r^2) for l = 1 (dotted), and their sum. The level E = 1.5 meets it at 0.618 and 1.618."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

E_K, E_H = -0.42, 1.5
R1 = (-1 + math.sqrt(1 + 2 * E_K)) / (2 * E_K)
R2 = (-1 - math.sqrt(1 + 2 * E_K)) / (2 * E_K)
H1 = math.sqrt(E_H - math.sqrt(E_H**2 - 1))
H2 = math.sqrt(E_H + math.sqrt(E_H**2 - 1))
assert round(R1, 3) == 0.714 and round(R2, 3) == 1.667 and round(H1, 3) == 0.618 and round(H2, 3) == 1.618


def clip(f, f_, x0, x1, y0, y1, n=400):
    xs = np.linspace(x0, x1, n)
    ys = np.array([f_(x) for x in xs])
    m = (ys >= y0) & (ys <= y1)
    return xs[m], ys[m]


ALT = ("Two graphs of energy against the distance r. (a) Three curves that come down from high on the left, each "
       "to a minimum below zero, and rise slowly to zero on the right; the larger the angular momentum, the higher "
       "and further right the minimum. A level line at minus 0.42 meets the middle curve at 0.714 and 1.667. (b) A "
       "dashed parabola, a dotted curve that falls from the left, and their sum, a valley with its bottom at 1. A "
       "level line at 1.5 meets the valley at 0.618 and 1.618.")


@figure("m3-05-ueff", size=(FULL, 2.4), panels=2, aspect="auto", alt=ALT)
def ueff(a, b):
    f = ph.Frame(a, (0, 3.2), (-0.8, 0.6), box=(0, 0, 3.0, 2.0))
    f.axes("r", r"U_\mathrm{eff}", xticks=[0, 1, 2, 3], yticks=[-0.5, 0, 0.5], xat=-0.8)
    a.path([f(0, 0), f(3.2, 0)], color="muted", width=style.CONSTR)
    for l, col in ((0.8, "series2"), (1.0, "series1"), (1.4, "series3")):
        xs, ys = clip(None, lambda r: -1 / r + l * l / (2 * r * r), 0.2, 3.2, -0.8, 0.6)
        a.path(f.pts(xs, ys), color=col, width=style.CURVE)
    # the label of l = 1.4 sits at its minimum, r = l^2 and U = -1/(2 l^2); l = 0.8 below its tail
    a.label(f(2.8, -1 / 2.8 + 0.32 / 2.8**2), r"\ell = 0.8", pos="below", color="series2", gap=3)
    a.label(f(1.96, -1 / (2 * 1.96)), r"\ell = 1.4", pos="above", color="series3", gap=3)
    a.label(f(0.42, 0.6), r"\ell = 1", pos="above right", color="series1", gap=1)
    a.path([f(R1, E_K), f(R2, E_K)], color="ink", width=style.VECTOR, dash="dashed")
    for r in (R1, R2):
        f.point(r, E_K, color="ink")
    a.label(f(R1, E_K), "r_1", pos="below left", color="ink", gap=2)
    a.label(f(R2, E_K), "r_2", pos="below right", color="ink", gap=2)
    a.label(f(1.2, E_K), "E", pos="above", color="ink", gap=2)
    a.caption = r"$U = -\kappa/r$"
    g = ph.Frame(b, (0, 2.3), (0, 3.0), box=(0, 0, 3.0, 2.0))
    g.axes("r", r"U_\mathrm{eff}", xticks=[0, 1, 2], yticks=[0, 1, 2, 3])
    xs, ys = clip(None, lambda r: r * r / 2, 0.0, 2.3, 0, 3.0)
    b.path(g.pts(xs, ys), color="muted", width=style.CTRL, dash="dashed")
    xs, ys = clip(None, lambda r: 1 / (2 * r * r), 0.3, 2.3, 0, 3.0)
    b.path(g.pts(xs, ys), color="muted", width=style.CTRL, dash="dotted")
    xs, ys = clip(None, lambda r: r * r / 2 + 1 / (2 * r * r), 0.3, 2.3, 0, 3.0)
    b.path(g.pts(xs, ys), color="series1", width=style.CURVE)
    b.label(g(2.2, 2.2**2 / 2), r"\tfrac12 kr^2", pos="right", color="mutedtext", gap=3)
    b.label(g(1.9, 1 / (2 * 1.9**2)), r"\ell^2/2\mu r^2", pos="above", color="mutedtext", gap=3)
    b.path([g(H1, E_H), g(H2, E_H)], color="ink", width=style.VECTOR, dash="dashed")
    for r in (H1, H2):
        g.point(r, E_H, color="ink")
    b.label(g(H1, E_H), "r_1", pos="left", color="ink", gap=3)
    b.label(g(H2, E_H), "r_2", pos="right", color="ink", gap=3)
    b.label(g(1.0, E_H), "E", pos="above", color="ink", gap=2)
    b.caption = r"$U = \tfrac12 kr^2$"
