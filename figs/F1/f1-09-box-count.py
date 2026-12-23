"""F1, Chapter 9, fig:pwl-box-count. Left: the coast of Great Britain (data/F1/coastline-gb) on the map of
fig:pwl-coastline, and the 134 boxes of side 40 km, on a grid from the south-west corner of the island, that the coast
touches (_f1_09.boxes). Right: the number N of boxes against their side eps for the five sizes 10 to 160 km, on log
axes, and the fit by least squares to the logarithms, with the slope -D_f of eq:pwl-box-count.
"""

from phb.figlib import FULL, figure, tint

from _f1_01 import Frame
from _f1_09 import BOX_EPS, BOX_N, BX_B, GB, GB_X0, GB_Y0, boxes, fit, lg

K = 0.0026
EPS = 40
W = (max(x for x, _ in GB) - GB_X0) * K


def thin(pts, step=3.0):
    out = [pts[0]]
    for p in pts[1:]:
        if (p[0] - out[-1][0]) ** 2 + (p[1] - out[-1][1]) ** 2 >= step * step:
            out.append(p)
    return out + [pts[-1]]


ALT = ("Two parts side by side. On the left, a map of the island of Great Britain with the coast as a black line and "
       "a row of shaded squares of side 40 km along it, every square that the coast touches, marked eps = 40 km and "
       "N = 134. On the right, a graph on log axes of the number N of boxes, from 10 to 1000 up, against their side "
       "eps in kilometres, from 7 to 230 across. Five dots fall from 677 at 10 km to 21 at 160 km, and the dot at "
       "40 km is in the accent. A straight line in the accent, marked slope minus 1.25, passes close to all five.")


@figure("f1-09-box-count", size=(FULL, 3.0), alt=ALT)
def box_count(c):
    def m(p):
        return ((p[0] - GB_X0) * K, (p[1] - GB_Y0) * K)

    s = EPS * K
    for i, j in sorted(boxes(EPS)):
        x, y = i * s, j * s
        c.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], fill=tint("accent", 0.8), color="accent",
                  width=0.3)
    c.path([m(p) for p in thin(GB)], color="ink", width=0.6)
    c.text((W / 2, -0.12), rf"$\varepsilon = {EPS}$ km", pos="below")
    c.text((W / 2, -0.32), f"$N = {BOX_N[EPS]}$", pos="below")
    f = Frame(c, (7.0, 230.0), (10.0, 1000.0), (2.45, 0.2, 5.25, 2.2), logx=True, logy=True)
    f.axes(xlabel=r"$\varepsilon$ (km)", ylabel=r"$N$", xticks=BOX_EPS, yticks=[10, 100, 1000],
           xticklabels=[str(e) for e in BOX_EPS], yticklabels=["10", "100", "1000"])
    b, _, a, _ = fit([lg(e) for e in BOX_EPS], [lg(BOX_N[e]) for e in BOX_EPS])
    c.path([f(8, 10 ** (a + b * lg(8))), f(200, 10 ** (a + b * lg(200)))], color="accent", width=1.0)
    for e in BOX_EPS:
        f.mark(e, BOX_N[e], color="accent" if e == EPS else "ink", r=2.0)
    c.text(f(70, 10 ** (a + b * lg(70))), f"slope ${BX_B:.2f}$", pos="above right", gap=6, color="accent")
