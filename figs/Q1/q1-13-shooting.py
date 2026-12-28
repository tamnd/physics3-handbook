"""Q1, Chapter 13, fig:sch-shooting. The shooting method of eq:sch-shoot for the well of fig:sch-finite-well
(walls of 5 eV, 0 < x < 1 nm). The wave starts with psi = 0 and 1e-6 at x = -1 nm and is stepped with h = 0.001 nm
to x = 2 nm, with the factor 26.25 of the program in the text. Each wave is scaled to its largest value inside the
well and cut where it leaves the frame. The program checks that the end goes up for 0.262 eV and down for 0.282 eV,
that bisection between 0.1 and 0.5 eV gives 0.272 eV, and that the wave for 0.272 eV is small at x = 1.5 nm.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A well between x equals 0 and 1 nanometre with walls of 5 electronvolts, drawn as grey areas. Three waves "
       "start at the left far inside the wall at zero and rise through the well. The wave for 0.262 electronvolts "
       "ends far to the right shooting upwards. The wave for 0.282 electronvolts ends shooting downwards. The wave "
       "for 0.272 electronvolts dies away towards zero inside the right wall.")


def shoot(E, h=0.001):
    n = int(round(3.0 / h))
    p0, p1 = 0.0, 1e-6
    xs, ps = [-1.0, -1.0 + h], [p0, p1]
    for j in range(1, n):
        x = -1.0 + j * h
        U = 0.0 if 0 < x < 1.0 else 5.0
        p0, p1 = p1, 2 * p1 - p0 + 26.25 * (U - E) * p1 * h * h
        xs.append(x + h)
        ps.append(p1)
    return xs, ps


def bisect(lo, hi):
    flo = shoot(lo)[1][-1]
    for _ in range(40):
        m = (lo + hi) / 2
        fm = shoot(m)[1][-1]
        if (fm > 0) == (flo > 0):
            lo, flo = m, fm
        else:
            hi = m
    return (lo + hi) / 2


E1 = bisect(0.1, 0.5)
assert f"{E1:.3f}" == "0.272"
assert shoot(0.262)[1][-1] > 0 and shoot(0.282)[1][-1] < 0
YMAX = 1.6


def scaled(E):
    xs, ps = shoot(E)
    top = max(abs(p) for x, p in zip(xs, ps) if 0 <= x <= 1)
    xo, yo = [], []
    for x, p in zip(xs, ps):
        if abs(p / top) > YMAX:
            break
        if x >= -0.5:
            xo.append(x)
            yo.append(p / top)
    return xo[::5] + [xo[-1]], yo[::5] + [yo[-1]]


W = scaled(E1)
assert abs(W[1][W[0].index(min(W[0], key=lambda x: abs(x - 1.5)))]) < 0.05


@figure("q1-13-shooting", size=(FULL, 2.4), alt=ALT)
def shooting(c):
    g = ph.Frame(c, (-0.5, 2.0), (-1.6, 1.6), box=(0, 0, 4.4, 2.0))
    for xa, xb in ((-0.5, 0), (1, 2.0)):
        c.path([g(xa, -1.6), g(xb, -1.6), g(xb, 1.6), g(xa, 1.6)], color=None, closed=True, fill="light")
    g.axes("x", r"\psi", "nm", "", xticks=(0, 0.5, 1, 1.5, 2), yticks=(), grid=False, xat=-1.6, yat=-0.5)
    c.path([g(-0.5, 0), g(2.0, 0)], color="muted", width=style.CTRL)
    for E, col, dash in ((0.262, "ink", "dashed"), (0.282, "ink", "solid"), (E1, "accent", "solid")):
        xs, ys = scaled(E)
        g.curve((xs, ys), color=col, width=style.CURVE, dash=dash)
        if E != E1:
            j = next(j for j, y in enumerate(ys) if xs[j] > 1 and abs(y) > 1.0)
            c.label(g(xs[j], ys[j]), rf"{E:.3f}\ \mathrm{{eV}}", pos="left", size="footnotesize", gap=4)
        else:
            c.label(g(1.6, 0.0), r"0.272\ \mathrm{eV}", pos="above", size="footnotesize", gap=3)
    c.label(g(1.75, -1.3), r"U_0", pos="center", size="footnotesize")
