"""S14, Chapter 12, fig:spr-mis-thick (mis:spr-thick-material). Two steel wires of length 2.0 m, 0.50 mm and
1.00 mm across, under loads of 0 to 40 N, COMPUTED from Delta L = F L / (E A) with E = 200 GPa (MIS of _s14_12b).
(a) The extension against the load: the thin wire (accent) stretches four times as far as the thick wire (ink).
(b) The stress against the strain of the same points: all of them lie on one line, of slope E = 200 GPa. The largest
thick point (40 N) and the first thin point (10 N) have the same stress and the same strain, so they coincide.
"""

from _s14_12b import MIS_DL, MIS_F, MIS_STRAIN, MIS_STRESS

from phb.figlib import figure, style
from phb.figlib import physics as ph

COL = ("accent", "ink")
R = (1.8, 3.0)           # the thick points are larger, so that a thin point on top of one stays in sight
NAMES = (r"d = 0.50\,\mathrm{mm}", r"d = 1.00\,\mathrm{mm}")

ALT = ("Two graphs of two steel wires of the same length, one 0.50 mm and one 1.00 mm across. (a) The extension "
       "delta L in millimetres, from 0 to 2.2, against the load F in newtons, from 0 to 40. Each wire gives a "
       "straight line of dots through the origin. The line of the thin wire rises to about 2.0 mm at 40 N, and the "
       "line of the thick wire to about 0.5 mm. (b) The stress sigma in megapascals, from 0 to 220, against the "
       "strain epsilon, from 0 to 0.0011. The dots of both wires lie on one straight line through the origin, "
       "marked E = 200 GPa. The dots of the thick wire sit near the origin, and the dots of the thin wire go four "
       "times as far along the line.")


@figure("s14-12-mis-thick", size=(5.1, 2.3), panels=2, aspect="auto", share=False, alt=ALT)
def mis_thick(a, b):
    f = ph.Frame(a, (0, 44), (0, 2.3))
    f.axes("F", "", "N", "", xticks=[0, 10, 20, 30, 40], yticks=[0, 0.5, 1.0, 1.5, 2.0],
           yticklabels=["0", "0.5", "1.0", "1.5", "2.0"], over=(0.1, 0.06))
    a.label(f(0, 2.3) + (0, 0.06), r"\Delta L\ (\mathrm{mm})", pos="right", gap=4)
    for row, col, r, name in zip(MIS_DL, COL, R, NAMES):
        f.curve(lambda x, s=row[-1] / MIS_F[-1]: s * x, 0, MIS_F[-1], color=col, width=style.CTRL)
        for x, y in zip(MIS_F, row):
            a.point(tuple(f(x, y)), color=col, r=r)
        a.label(tuple(f(MIS_F[-1], row[-1])), name, pos="above left", gap=6, color=col)

    g = ph.Frame(b, (0, 1.1), (0, 230))
    g.axes(r"\varepsilon", "", "", "", xticks=[0, 0.5, 1.0], xticklabels=["0", "0.0005", "0.0010"],
           yticks=[0, 50, 100, 150, 200], over=(0.1, 0.06))
    b.label(g(0, 230) + (0, 0.06), r"\sigma\ (\mathrm{MPa})", pos="right", gap=4)
    g.curve(lambda x: 200 * x, 0, 1.1, color="muted", width=style.CTRL)
    b.label(tuple(g(1.05, 210)), r"E = 200\,\mathrm{GPa}", pos="above left", gap=4)
    for xs, ys, col, r in zip(MIS_STRAIN[::-1], MIS_STRESS[::-1], COL[::-1], R[::-1]):
        for x, y in zip(xs, ys):
            b.point(tuple(g(x, y)), color=col, r=r)
    b.label(tuple(g(0.764, 152.8)), NAMES[0], pos="left", gap=10, color=COL[0])
    b.label(tuple(g(0.191, 38.2)), NAMES[1], pos="right", gap=10, color=COL[1])
