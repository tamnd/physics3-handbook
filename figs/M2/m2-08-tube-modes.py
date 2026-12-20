"""M2, Chapter 8, fig:stw-tube-modes. The first three modes of (a) a tube open at both ends, s = cos(n pi x),
p = sin(n pi x), n = 1, 2, 3, and (b) a tube closed at x = 0 and open at x = 1, s = sin(n pi x/2), p = cos(n pi x/2),
n = 1, 3, 5. x in units of L. Ink: the largest displacement s; accent: the largest change of the pressure p; dots:
layers of air at the moment of largest displacement, x_j + 0.06 s(x_j); open circles: the nodes of s."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_08 import node

ALT = ("Two columns of three tubes. Left: tubes open at both ends. In the first mode the displacement curve is "
       "largest at the two ends and zero at the middle, while the pressure curve is zero at the ends and largest at "
       "the middle. The second and third modes have two and three nodes of the displacement. Right: tubes closed at "
       "the left end. The displacement is zero at the closed end and largest at the open end; the modes hold one, "
       "three and five quarter wavelengths. A row of dots in each tube shows layers of air bunched together near "
       "the nodes of the displacement and spread apart near its antinodes.")

XS = np.linspace(0, 1, 301)
XJ = np.linspace(0.02, 0.98, 33)


def tube(c, y0, closed, n, lab):
    fr = ph.Frame(c, (0, 1), (-1.6, 1.25), box=(0, y0, 4.4, y0 + 1.15))
    for yw in (-1.6, 1.25):
        c.path([fr(0, yw), fr(1, yw)], color="ink", width=style.CURVE)
    if closed:
        c.path([fr(0, -1.6), fr(0, 1.25)], color="ink", width=style.CURVE * 2)
        s, p = np.sin(n * np.pi * XS / 2), np.cos(n * np.pi * XS / 2)
        sj = np.sin(n * np.pi * XJ / 2)
        zs = [(2 * m) / n for m in range(n // 2 + 1)]
    else:
        s, p = np.cos(n * np.pi * XS), np.sin(n * np.pi * XS)
        sj = np.cos(n * np.pi * XJ)
        zs = [(m + 0.5) / n for m in range(n)]
    c.path([fr(0, 0), fr(1, 0)], color="mutedtext", width=style.CONSTR, dash="dotted")
    fr.curve((XS, p), color="accent", width=style.VECTOR)
    fr.curve((XS, s), color="ink", width=style.CURVE)
    for z in zs:
        assert abs(np.interp(z, XS, s)) < 1e-2
        node(c, fr(z, 0))
    for x in XJ + 0.06 * sj:
        c.point(fr(x, -1.25), r=1.1, color="mutedtext")
    c.label(fr(1, 0), lab, pos="right", gap=8)


@figure("m2-08-tube-modes", size=(FULL, 3.0), panels=2, cols=2, alt=ALT)
def tube_modes(a, b):
    cs = (a, b)
    for i, n in enumerate((1, 2, 3)):
        tube(a, -i * 1.6, False, n, "f_1" if n == 1 else f"{n}f_1")
    for i, n in enumerate((1, 3, 5)):
        tube(b, -i * 1.6, True, n, "f_1" if n == 1 else f"{n}f_1")
    a.caption = "open at both ends"
    b.caption = "closed at the left end"
