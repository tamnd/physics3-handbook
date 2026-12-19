"""E1, Chapter 3, fig:gau-conductor-surface. (a) The cut through a long charged metal bar with an elliptic cross
section (half axes 1.6 and 0.7). The surface charge is solved for, not assumed: 400 line charges on the surface take
the values that make the potential the same all round (conductor2d). The program checks the result against the exact
charge of a conducting ellipse, sigma proportional to 1/sqrt(x^2/a^4 + y^2/b^4) (assert), and checks that just
outside the surface the field is normal and equal to sigma/eps0 (assert). The + signs and the field lines start at
equal steps of charge, so they crowd at the sharp ends. The dashed curve is a Gaussian surface just inside the metal.
(b) A pillbox across the surface: field zero below, E normal above, so E A = sigma A/eps0."""

import math

import numpy as np
from _e1_03 import draw_lines
from _e1_03b import conductor2d, ellipse, equal_charge_points, line_field, trace_fn

from phb.figlib import FULL, figure, style, tint

A, B, N = 1.6, 0.7, 400
PTS, DS = ellipse(A, B, N)
CH, V = conductor2d(PTS, DS, q=1.0)
SIG = CH / DS
EXACT = 1 / np.sqrt(PTS[:, 0] ** 2 / A**4 + PTS[:, 1] ** 2 / B**4)
EXACT *= 1.0 / float(np.sum(EXACT * DS))
assert np.max(np.abs(SIG - EXACT)) < 0.01 * np.max(EXACT)
assert SIG.max() / SIG.min() > 2.2          # the ends carry more than twice the charge per length of the sides

# just outside: the field is normal and equal to sigma/eps0; with 2k = 1, eps0 = 1/(2 pi). The surface curves, so
# the field is read at 2 and 4 element lengths out and carried back to the surface along a straight line.
def normal_field(i, h):
    x, y = PTS[i]
    nx, ny = x / A**2, y / B**2
    nn = math.hypot(nx, ny)
    nx, ny = nx / nn, ny / nn
    ex, ey = line_field(x + h * nx, y + h * ny, PTS, CH)
    return ex * nx + ey * ny, -ex * ny + ey * nx


for i in (0, 50, 100, 150):
    e2, t2 = normal_field(i, 2 * DS[i])
    e4, _ = normal_field(i, 4 * DS[i])
    assert abs((2 * e2 - e4) / (2 * math.pi * SIG[i]) - 1) < 0.02 and abs(t2) < 0.03 * e2


def inside(x, y):
    return x * x / A**2 + y * y / B**2 < 1


def lines():
    starts = equal_charge_points(PTS, CH, 24)
    out = []
    for x, y in starts:
        nx, ny = x / A**2, y / B**2
        nn = math.hypot(nx, ny)
        p0 = (x + 0.02 * nx / nn, y + 0.02 * ny / nn)
        out.append(trace_fn(lambda u, v: line_field(u, v, PTS, CH), p0, h=0.02, nmax=400,
                            keep=lambda u, v: abs(u) < 3.0 and abs(v) < 1.9 and not inside(u, v)))
    return out


ALT = ("(a) The cut through a long metal bar with an oval cross section that carries a positive charge. Plus signs sit "
       "on the surface, crowded at the two pointed ends and sparse on the flat sides, and field lines leave the "
       "surface at right angles, one from each sign. A dashed oval a little inside the metal is a Gaussian surface, and "
       "the inside of the metal is marked E equals zero. (b) A close view of the surface with a small pillbox across "
       "it: the field is zero in the lower half inside the metal, and points straight out through the upper face.")


@figure("e1-03-conductor-surface", size=(FULL, 2.3), panels=2, ratios=(1.55, 1), share=False, alt=ALT)
def surface(a, b):
    t = np.linspace(0, 2 * math.pi, 241)
    a.path(np.stack([A * np.cos(t), B * np.sin(t)], axis=1), color="ink", width=style.VECTOR, closed=True,
           fill=tint("muted", 0.75))
    draw_lines(a, lines(), width=style.CTRL, heads=(0.55,), clip=(-3.0, 3.0, -1.9, 1.9))
    for x, y in equal_charge_points(PTS, CH, 24):
        nx, ny = x / A**2, y / B**2
        nn = math.hypot(nx, ny)
        a.label((x - 0.1 * nx / nn, y - 0.1 * ny / nn), "+", pos="center", color="accent", gap=0)
    a.path(np.stack([(A - 0.45) * np.cos(t), (B - 0.28) * np.sin(t)], axis=1), color="accent",
           dash="dashed", width=style.VECTOR, closed=True)
    a.label((0, 0), r"\mathbf{E} = 0", pos="center")
    a.label((0.6, -0.3), "S", pos="above", color="accent", gap=1)
    a.caption = "a charged metal bar"

    b.path([(-1.6, 0), (1.6, 0), (1.6, -1.0), (-1.6, -1.0)], color=None, closed=True, fill=tint("muted", 0.75),
           layer=0)
    b.segment((-1.6, 0), (1.6, 0), color="ink", width=style.VECTOR)
    for x in np.linspace(-1.4, 1.4, 8):
        b.label((x, -0.14), "+", pos="center", color="accent", gap=0)
    b.path([(-0.5, -0.55), (0.5, -0.55), (0.5, 0.55), (-0.5, 0.55)], color="accent", dash="dashed",
           width=style.VECTOR, closed=True)
    for x in (-0.3, 0.0, 0.3):
        b.arrow((x, 0.0), (x, 1.05), color="ink", width=style.VECTOR)
    b.label((0.3, 1.05), r"\mathbf{E}", pos="right")
    b.label((0.5, 0.35), "A", pos="right", color="accent")
    b.label((-1.1, -0.65), r"\mathbf{E} = 0", pos="center")
    b.text((-1.2, 0.35), "air", pos="center", color="mutedtext")
    b.text((1.15, -0.65), "metal", pos="center", color="mutedtext")
    b.caption = "a pillbox at the surface"
