"""F5, Chapter 8, fig:lin-lines. Two lines through (1, 1), each with a band for the error of its right side.

Line 1 is y = 1, the row (0, 1) with the right side 1. Line 2 makes the angle phi with it: the row (-sin phi,
cos phi) with the right side cos phi - sin phi. Both rows have length 1, so a change of 0.15 in a right side moves
its line by 0.15; the bands are the lines moved by up to 0.15 each way. The patch where the bands overlap is the
parallelogram of the four solutions with the right sides changed by +-0.15. kappa_inf of the matrix of the two rows
is max(1, sin phi + cos phi) (1 + cos phi)/sin phi: 2.37 at 60 degrees and 16.2 at 8 degrees. The long half
diagonal of the patch is 0.15/sin(phi/2): 0.30 at 60 degrees and 2.15 at 8 degrees. The view is x and y from -2 to 4,
the same as in the moving figure lin-condition, which turns the line between 6 and 90 degrees.
"""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

D = 0.15
LO, HI = -2.0, 4.0


def rows(deg):
    p = math.radians(deg)
    return [(0.0, 1.0, 1.0), (-math.sin(p), math.cos(p), math.cos(p) - math.sin(p))]


def kappa(deg):
    p = math.radians(deg)
    return max(1, math.sin(p) + math.cos(p)) * (1 + math.cos(p)) / math.sin(p)


def cross(r1, r2, d1, d2):
    a, b, e = r1
    c, d, f = r2
    det = a * d - b * c
    return ((e + d1) * d - b * (f + d2)) / det, (a * (f + d2) - c * (e + d1)) / det


def clip(poly):
    """Clip a polygon to the square view, one side at a time (Sutherland and Hodgman)."""
    for ax, sg, lim in ((0, 1, HI), (0, -1, -LO), (1, 1, HI), (1, -1, -LO)):
        out = []
        for k in range(len(poly)):
            a, b = poly[k], poly[(k + 1) % len(poly)]
            ina, inb = sg * a[ax] <= lim, sg * b[ax] <= lim
            if ina:
                out.append(a)
            if ina != inb:
                r = (lim - sg * a[ax]) / (sg * b[ax] - sg * a[ax])
                out.append((a[0] + r * (b[0] - a[0]), a[1] + r * (b[1] - a[1])))
        poly = out
    return poly


def band(r, d):
    """The strip of the line a x + b y = e moved by up to d, as a long parallelogram clipped to the view."""
    a, b, e = r
    ux, uy = -b, a
    px, py = a * e, b * e
    L = 20
    return clip([(px + a * s + ux * t, py + b * s + uy * t) for s, t in ((-d, -L), (-d, L), (d, L), (d, -L))])


assert f"{kappa(60):.2f}" == "2.37" and f"{kappa(8):.1f}" == "16.2"
assert f"{2 * D / math.sin(math.radians(4)):.1f}" == "4.3" and D / math.sin(math.radians(3)) < 3

ALT = ("Two square panels with x and y from -2 to 4. Each has a horizontal black line at y = 1 and an accent "
       "line through the point (1, 1), each line inside a grey band. Where the two bands overlap there is a "
       "patch in a light accent colour around (1, 1). Left, labelled phi = 60 degrees and kappa = 2.4: the "
       "accent line is steep, and the patch is a small diamond. Right, labelled phi = 8 degrees and kappa = "
       "16.2: the accent line is nearly flat, and the patch is a long thin sliver along the lines, reaching "
       "about 2.1 to each side of the point.")


def panel(c, deg):
    g = ph.Frame(c, (LO, HI), (LO, HI), box=(0, 0, 2.0, 2.0))
    g.axes("x", "y", "", "", xticks=[-2, 0, 2, 4], yticks=[-2, 0, 2, 4], grid=False)
    r1, r2 = rows(deg)
    for r in (r1, r2):
        c.path([g(x, y) for x, y in band(r, D)], color=None, closed=True, fill=tint("muted", 0.65))
    patch = [cross(r1, r2, s1, s2) for s1, s2 in ((-D, -D), (-D, D), (D, D), (D, -D))]
    c.path([g(x, y) for x, y in patch], color="ink", width=style.CONSTR, closed=True, fill=tint("accent", 0.35))
    for r, col in ((r1, "ink"), (r2, "accent")):
        seg = band(r, 0.0)
        c.segment(g(*seg[0]), g(*seg[1]), color=col, width=style.CONSTR)
    c.label(g(-1.8, 3.6), f"\\varphi = {deg}^\\circ", pos="right")
    c.label(g(-1.8, 3.0), f"\\kappa_\\infty = {kappa(deg):.1f}", pos="right")


@figure("f5-08-lines", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def lines_fig(a, b):
    panel(a, 60)
    a.caption = "a wide angle"
    panel(b, 8)
    b.caption = "a narrow angle"
