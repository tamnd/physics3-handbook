"""F3, Chapter 8, fig:ith-green-rectangle. Green's theorem on a rectangle: the term with F_x.

The rectangle a <= x <= b, c <= y <= d (drawing units a = 1, b = 4, c = 0.9, d = 2.5) is run counterclockwise. The
bottom edge, at y = c, runs along +x (ink); the top edge, at y = d, runs along -x (accent). The two side edges are
thin, marked dx = 0: they add nothing to the integral of F_x dx. A vertical strip at one x, from y = c to y = d, is
shaded; its ends are marked F_x(x, c) and F_x(x, d), and the label under the drawing gives the fundamental theorem of
calculus in y: the integral of dF_x/dy up the strip is F_x(x, d) - F_x(x, c). For the sample field
F = (0.3 + 0.4 y^2 - 0.2 x y, 0.5 x + 0.1 x^2 y) on this rectangle, Gauss-Legendre quadrature gives this identity at
the x of the strip, and Green's theorem for the whole rectangle (the integral around the edge against the double
integral of dF_y/dx - dF_x/dy), each to 1e-12 (asserted).
"""

import numpy as np

from phb.figlib import figure, style, tint

A, B, C, D = 1.0, 4.0, 0.9, 2.5
XS = 2.2                       # the x of the strip
W = 0.16                       # the width of the strip in the drawing
XG, WG = np.polynomial.legendre.leggauss(20)


def fx(x, y):
    return 0.3 + 0.4 * y ** 2 - 0.2 * x * y


def fy(x, y):
    return 0.5 * x + 0.1 * x ** 2 * y


def dfx_dy(x, y):
    return 0.8 * y - 0.2 * x


def dfy_dx(x, y):
    return 0.5 + 0.2 * x * y


def gl(f, lo, hi):
    """The integral of f from lo to hi by Gauss-Legendre quadrature with 20 points."""
    t = lo + (hi - lo) / 2 * (XG + 1)
    return float(np.sum(WG * f(t))) * (hi - lo) / 2


assert abs(gl(lambda y: dfx_dy(XS, y), C, D) - (fx(XS, D) - fx(XS, C))) < 1e-12
EDGE = (gl(lambda x: fx(x, C), A, B) + gl(lambda y: fy(B, y), C, D) - gl(lambda x: fx(x, D), A, B)
        - gl(lambda y: fy(A, y), C, D))
AREA = gl(lambda x: np.array([gl(lambda y: dfy_dx(u, y) - dfx_dy(u, y), C, D) for u in x]), A, B)
assert abs(EDGE - AREA) < 1e-12

ALT = ("A rectangle in the xy plane, from x = a to x = b and from y = c to y = d, run counterclockwise. The bottom "
       "edge carries an arrow along +x and the top edge, in the accent colour, an arrow along -x. The two side edges "
       "are thin and each is marked d x = 0. A thin vertical strip at one x is shaded from the bottom edge to the top "
       "edge; its lower end is marked F_x(x, c) and its upper end F_x(x, d). Under the drawing: the integral from c "
       "to d of the partial derivative of F_x by y, d y, equals F_x(x, d) minus F_x(x, c).")


@figure("f3-08-green-rectangle", size=(3.7, 2.5), alt=ALT)
def green_rectangle(c):
    c.arrow((0, 0), (4.8, 0), color="ink", width=style.AXIS, label="x", pos="right")
    c.arrow((0, 0), (0, 3.15), color="ink", width=style.AXIS, label="y", pos="above")
    for x, name in ((A, "a"), (XS, "x"), (B, "b")):
        c.helper((x, 0), (x, C))
        c.tick((x, 0), (0, 1))
        c.label((x, 0), name, pos="below", gap=3)
    for y, name in ((C, "c"), (D, "d")):
        c.helper((0, y), (A, y))
        c.tick((0, y), (1, 0))
        c.label((0, y), name, pos="left", gap=3)
    c.path([(XS - W / 2, C), (XS + W / 2, C), (XS + W / 2, D), (XS - W / 2, D)], color="muted",
           width=style.CONSTR, closed=True, fill=tint("ink", 0.75), layer=1)
    c.segment((A, C), (B, C), color="ink", width=style.CURVE)
    c.arrow((3.0, C), (3.25, C), color="ink", width=style.CURVE)
    c.segment((B, D), (A, D), color="accent", width=style.CURVE)
    c.arrow((3.25, D), (3.0, D), color="accent", width=style.CURVE)
    c.segment((B, C), (B, D), color="ink", width=style.CONSTR)
    c.arrow((B, 1.6), (B, 1.8), color="ink", width=style.CONSTR)
    c.segment((A, D), (A, C), color="ink", width=style.CONSTR)
    c.arrow((A, 1.8), (A, 1.6), color="ink", width=style.CONSTR)
    c.label((B, 1.7), "\\mathrm{d}x = 0", pos="right", gap=3)
    c.label((A, 1.7), "\\mathrm{d}x = 0", pos="left", gap=3)
    c.point((XS, C), color="ink", r=1.6)
    c.point((XS, D), color="accent", r=1.6)
    c.label((XS, C), "F_x(x, c)", pos="below right", gap=2.5)
    c.label((XS, D), "F_x(x, d)", pos="above", color="accent", gap=3)
    c.label((2.5, -0.62), "\\int_c^d \\frac{\\partial F_x}{\\partial y}\\,\\mathrm{d}y = F_x(x, d) - F_x(x, c)",
            pos="center")
