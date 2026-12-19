"""E1, Chapter 3, fig:gau-div-theorem. The divergence theorem as a sum over small boxes (drawn as squares in a cut).
(a) Two boxes that share a face: the flux that leaves the left box through the shared face enters the right box,
so in the sum of the two fluxes the shared face cancels, and only the outer faces remain. (b) A region cut into 64
squares of side 0.25, in the field E = (0.5 x + 0.3 x^2, 0.5 y), whose divergence is 1 + 0.6 x. The flux out of each
square is a numerical sum over its four sides. The program checks that the sum of the 64 fluxes is the flux out of
the outer staircase boundary (assert, the inner sides cancel), and that each flux is the divergence at the centre
times the area, to second order in the side (assert)."""

import numpy as np

from phb.figlib import FULL, figure, style, tint

H = 0.25
GL_X, GL_W = np.polynomial.legendre.leggauss(6)


def field(x, y):
    return 0.5 * x + 0.3 * x * x, 0.5 * y


def div(x, y):
    return 1 + 0.6 * x


def side_flux(p, q):
    """The flux through the straight side from p to q, with the normal to the right of the direction p -> q, which
    is the outward normal when the sides run counterclockwise."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    t = q - p
    n = np.array([t[1], -t[0]])
    tot = 0.0
    for s, w in zip(GL_X, GL_W):
        x, y = p + (s + 1) / 2 * t
        ex, ey = field(x, y)
        tot += w / 2 * (ex * n[0] + ey * n[1])
    return tot


def cell_sides(i, j):
    x0, y0 = i * H, j * H
    c = [(x0, y0), (x0 + H, y0), (x0 + H, y0 + H), (x0, y0 + H)]      # counterclockwise
    return [(c[k], c[(k + 1) % 4]) for k in range(4)]


CELLS = [(i, j) for i in range(-5, 5) for j in range(-5, 5)
         if ((i + 0.5) * H) ** 2 / 1.25**2 + ((j + 0.5) * H) ** 2 / 0.95**2 < 1]
assert len(CELLS) == 64
FLUX = {c: sum(side_flux(p, q) for p, q in cell_sides(*c)) for c in CELLS}
TOTAL = sum(FLUX.values())
# the outer boundary: the sides of the cells that no other cell shares
OUTER = []
for c in CELLS:
    for p, q in cell_sides(*c):
        if not any((q, p) in cell_sides(*d) for d in CELLS if d != c):
            OUTER.append((p, q))
BOUND = sum(side_flux(p, q) for p, q in OUTER)
assert abs(TOTAL - BOUND) < 1e-12
for (i, j), f in FLUX.items():
    assert abs(f - div((i + 0.5) * H, (j + 0.5) * H) * H * H) < 0.6 * 0.3 * H**4 + 1e-12

ALT = ("(a) Two squares side by side. The field crosses the side that they share: for the left square that flux goes "
       "out, for the right square the same flux comes in, so it cancels when the two are added. (b) An oval region "
       "cut into 64 small squares, with the field drawn as arrows. The outer staircase edge of the squares is drawn "
       "in colour. The sum of the fluxes out of all the squares is equal to the flux out of the staircase edge, "
       "4.00 in the units of the drawing.")


@figure("e1-03-div-theorem", size=(FULL, 2.3), panels=2, ratios=(1, 1.3), share=False, alt=ALT)
def theorem(a, b):
    for x0, col in ((0.0, "ink"), (1.0, "ink")):
        a.path([(x0, 0), (x0 + 1, 0), (x0 + 1, 1), (x0, 1)], color=col, width=style.VECTOR, closed=True)
    a.segment((1.0, 0), (1.0, 1), color="accent", width=style.CURVE)
    for y in (0.3, 0.7):
        a.arrow((0.7, y), (1.3, y), color="ink", width=style.VECTOR)
    a.label((0.5, 0.5), "1", pos="center", color="mutedtext")
    a.label((1.5, 0.5), "2", pos="center", color="mutedtext")
    a.label((0.95, 1.0), r"+\Phi", pos="above left", halo=True)
    a.label((1.05, 1.0), r"-\Phi", pos="above right", halo=True)
    a.caption = "a shared face cancels"

    for (i, j) in CELLS:
        x0, y0 = i * H, j * H
        b.path([(x0, y0), (x0 + H, y0), (x0 + H, y0 + H), (x0, y0 + H)], color="muted", width=style.GRID,
               closed=True, fill=tint("accent", 0.9))
    for p, q in OUTER:
        b.segment(p, q, color="accent", width=style.CURVE)
    for x in np.arange(-1.125, 1.2, 0.5):
        for y in np.arange(-0.875, 1.0, 0.5):
            ex, ey = field(x, y)
            b.arrow((x - 0.25 * ex, y - 0.25 * ey), (x + 0.25 * ex, y + 0.25 * ey), color="ink", width=style.CTRL)
    b.label((0, -1.3), r"\textstyle\sum \Phi_\text{box} = \oint \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = "
            + f"{TOTAL:.2f}", pos="center")
    b.caption = "64 boxes"
