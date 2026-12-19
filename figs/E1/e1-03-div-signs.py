"""E1, Chapter 3, fig:gau-div-signs. Three fields in the plane and the flux out of a small square of side 0.6 at the
middle. (a) E = (x, y): the field spreads out, the divergence is +2, and the flux out of the square is 2 times its
area. (b) E = (x, -y): the field flows in at the top and the bottom and out at the sides; the divergence is 0 and the
flux is 0. (c) E = (1 - 0.4 x, 0): every arrow points to the right, but the field weakens along x, so less leaves
than enters; the divergence is -0.4. Each flux is a numerical sum over the four sides, checked against the
divergence times the area (assert)."""

import numpy as np

from phb.figlib import FULL, figure, style

FIELDS = [
    (lambda x, y: (x, y), 2.0),
    (lambda x, y: (x, -y), 0.0),
    (lambda x, y: (1 - 0.4 * x, 0.0 * y), -0.4),
]
S = 0.3


def flux(fn, n=400):
    s = (np.arange(n) + 0.5) / n * 2 * S - S
    ds = 2 * S / n
    right = sum(fn(S, v)[0] for v in s) * ds
    left = -sum(fn(-S, v)[0] for v in s) * ds
    top = sum(fn(u, S)[1] for u in s) * ds
    bottom = -sum(fn(u, -S)[1] for u in s) * ds
    return right + left + top + bottom


FLUX = [flux(f) for f, _ in FIELDS]
for (f, div), fl in zip(FIELDS, FLUX):
    assert abs(fl - div * (2 * S) ** 2) < 1e-9

ALT = ("Three arrow maps of fields in the plane, each with a small dashed square at the middle. (a) The arrows point "
       "away from the middle and grow outward: more flux leaves the square than enters, and the divergence is "
       "positive. (b) The arrows come in from the top and the bottom and go out at the sides: as much leaves as "
       "enters, and the divergence is zero. (c) All arrows point to the right, but they get shorter to the right: "
       "less leaves than enters, and the divergence is negative.")

TITLES = [r"\nabla\cdot\mathbf{E} > 0", r"\nabla\cdot\mathbf{E} = 0", r"\nabla\cdot\mathbf{E} < 0"]


@figure("e1-03-div-signs", size=(FULL, 1.9), panels=3, alt=ALT)
def signs(*panels):
    g = np.linspace(-1.0, 1.0, 5)
    for c, (fn, div), title in zip(panels, FIELDS, TITLES):
        for x in g:
            for y in g:
                vx, vy = fn(x, y)
                if abs(vx) + abs(vy) < 1e-9:
                    c.point((x, y), r=1.0)
                    continue
                c.arrow((x - 0.17 * vx, y - 0.17 * vy), (x + 0.17 * vx, y + 0.17 * vy), color="ink",
                        width=style.CTRL)
        c.path([(-S, -S), (S, -S), (S, S), (-S, S)], color="accent", dash="dashed", width=style.VECTOR, closed=True)
        c.label((0, -1.3), title, pos="center")
