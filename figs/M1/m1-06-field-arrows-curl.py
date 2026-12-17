"""M1, Chapter 6, fig:field-arrows-curl. (a) F1 = c (y, x): zero curl, potential U = -c x y; the thin curves are the
level curves x y = const, which the arrows cross at right angles. (b) F2 = c (-y, x): curl 2c, it turns about the
origin; the circle of radius R of ex:loop-test."""

import math

from phb.figlib import FULL, figure, style

N = 5
H = 0.42


def field(c, F, x0):
    for i in range(-N, N + 1):
        for j in range(-N, N + 1):
            x, y = i / N, j / N
            fx, fy = F(x, y)
            L = math.hypot(fx, fy)
            if L < 1e-9:
                continue
            s = H * 0.5 * min(1.0, L) / L
            p = (x0 + 2 * x - s * fx, 2 * y - s * fy)
            q = (x0 + 2 * x + s * fx, 2 * y + s * fy)
            c.arrow(p, q, color="ink", width=style.CONSTR)


ALT = ("Two square plots of arrows. Left: the arrows of the field F1 = c(y, x) point away from the origin along one "
       "diagonal and toward it along the other; thin hyperbolas, the curves of constant potential, cross the arrows at "
       "right angles. Right: the arrows of the field F2 = c(-y, x) circle the origin counterclockwise, and a circle "
       "of radius R is drawn.")


@figure("m1-06-field-arrows-curl", size=(FULL, 2.6), alt=ALT)
def curl(c):
    field(c, lambda x, y: (y, x), 0.0)
    for k in (-0.6, -0.25, 0.25, 0.6):
        for sx in (1, -1):
            pts = []
            for i in range(200):
                x = sx * (0.05 + 1.0 * i / 199)
                y = k / x
                if abs(y) <= 1.0 and abs(x) <= 1.0:
                    pts.append((2 * x, 2 * y))
            if len(pts) > 1:
                c.path(pts, color="accent", width=style.VECTOR)
    c.label((0, -2.25), r"\mathbf{F}_1 = c\,(y, x),\ \nabla\times\mathbf{F}_1 = 0", pos="below", size="footnotesize")
    c.text((-2.3, 2.35), "(a)", pos="right")
    field(c, lambda x, y: (-y, x), 5.6)
    c.circle((5.6, 0), 1.4, color="accent", width=style.CURVE)
    c.segment((5.6, 0), (5.6 + 1.4 * 0.707, -1.4 * 0.707), color="accent", width=style.VECTOR)
    c.label((5.6 + 0.7 * 0.707, -0.7 * 0.707), "R", pos="above right", color="accent")
    c.label((5.6, -2.25), r"\mathbf{F}_2 = c\,(-y, x),\ (\nabla\times\mathbf{F}_2)_z = 2c", pos="below",
            size="footnotesize")
    c.text((3.3, 2.35), "(b)", pos="right")
