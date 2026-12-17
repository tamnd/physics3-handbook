"""M1, Chapter 5, fig:cm-rod-density. A rod whose density grows along it: the mass of a slice and the centre of
mass at 5L/9."""

from phb.figlib import WIDE, figure, tint

from _m1_05 import Frame, cm_mark

ALT = ("Top: the graph of the linear density, from lambda0 at x = 0 to 2 lambda0 at x = L. Bottom: the rod, "
       "shaded darker toward the right end, with a thin slice of width dx at x. The centre of mass is marked at "
       "x = 5L/9, to the right of the middle.")


@figure("m1-05-cm-rod-density", size=(WIDE, 2.6), alt=ALT)
def rod(c):
    L = 8.0
    f = Frame(c, (0, 1.15), (0, 2.4), (0.0, 1.6, L * 1.15, 4.6))
    f.axes(xlabel="x", ylabel="\\lambda", xticks=[0, 1], xticklabels=["0", "L"], yticks=[1, 2],
           yticklabels=["\\lambda_0", "2\\lambda_0"], grid=True)
    c.curve(f.fn(lambda x: 1 + x, 0, 1), color="accent")
    n = 24
    for i in range(n):
        k = 0.9 - 0.45 * i / (n - 1)
        c.polygon([(L * i / n, 0), (L * (i + 1) / n, 0), (L * (i + 1) / n, 0.6), (L * i / n, 0.6)],
                  color=None, fill=tint("accent", k))
    c.polygon([(0, 0), (L, 0), (L, 0.6), (0, 0.6)], color="accent")
    xs = 0.3 * L
    c.polygon([(xs, -0.05), (xs + 0.3, -0.05), (xs + 0.3, 0.65), (xs, 0.65)], color="ink", width=0.8)
    c.brace((xs + 0.3, -0.12), (xs, -0.12), "\\mathrm{d}x")
    c.segment(f(0.3, 0), f(0.3, 1.3), color="muted", dash="dashed")
    X = 5 / 9
    cm_mark(c, (X * L, 0.3), r=0.16)
    c.label((X * L, 0.6), "X = 5L/9", pos="above")
