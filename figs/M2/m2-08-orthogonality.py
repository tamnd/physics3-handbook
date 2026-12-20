"""M2, Chapter 8, fig:stw-orthogonality. (a) sin(pi x) and sin(2 pi x) (thin) and their product (thick), with the area
under the product shaded: integral 0. (b) sin(2 pi x) (thin) and its square (thick): integral 1/2 (L = 1)."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs over the length of a string. Left: the first two modes as thin curves and their product as a "
       "thick curve, which is above the axis over the first half and below it over the second half; the two shaded "
       "areas are equal, so the total is zero. Right: the second mode and its square, which never goes below the "
       "axis; its shaded area is half the length.")


def shade(c, fr, xs, y):
    for sgn, col in ((1, "accent"), (-1, "muted")):
        yy = np.where(sgn * y > 0, y, 0.0)
        pts = [fr(x, v) for x, v in zip(xs, yy)] + [fr(xs[-1], 0), fr(xs[0], 0)]
        c.region(pts, color=col)


@figure("m2-08-orthogonality", size=(FULL, 2.2), panels=2, cols=2, alt=ALT)
def orthogonality(*cs):
    xs = np.linspace(0, 1, 401)
    for c, (f, g, lab, cap) in zip(cs, ((1, 2, "\\sin\\frac{\\pi x}{L}\\,\\sin\\frac{2\\pi x}{L}", "modes 1 and 2"),
                                        (2, 2, "\\sin^2\\frac{2\\pi x}{L}", "mode 2 with itself"))):
        fr = ph.Frame(c, (0, 1), (-1.15, 1.15), box=(0, 0, 4, 2.6))
        fr.axes("x", "", xticks=[0, 0.5, 1], xticklabels=["0", "L/2", "L"], yticks=[-1, 0, 1], xat=0)
        y = np.sin(f * np.pi * xs) * np.sin(g * np.pi * xs)
        shade(c, fr, xs, y)
        if f != g:
            fr.curve((xs, np.sin(f * np.pi * xs)), color="muted", width=style.CONSTR)
        fr.curve((xs, np.sin(g * np.pi * xs)), color="muted", width=style.CONSTR)
        fr.curve((xs, y), color="ink", width=style.CURVE)
        c.label(fr(0.5, 1.15), lab, pos="above", size="small")
        c.caption = cap
        area = np.trapezoid(y, xs)
        assert abs(area - (0.5 if f == g else 0.0)) < 1e-6
