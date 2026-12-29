"""E4, Chapter 2, fig:mpl-layer. A dipole layer: the jump across it, and the solid angle.

(a) Two sheets, -sigma at x = 0 and +sigma at x = t, drawn with t = 0.6 (the text takes t small). The field
sigma/eps0 between them points from + to -, so V climbs by sigma t / eps0 from left to right across the gap and is
flat outside: V = 0 for x < 0, V = (sigma/eps0) x between, V = sigma t/eps0 for x > t (drawn as 1.2 units).
(b) A layer bent into an arc of radius 1.6 about C = (1.7, 0), from -38 to +38 degrees, its positive side toward P
= (-1.3, 0). The cone from P to the rim (accent) holds the solid angle Omega, and V(P) = D Omega / (4 pi eps0).
Asserted: the rise in (a) equals sigma t / eps0 in the units of the drawing.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = 0.6
SIG = 2.0                       # sigma / eps0 in the units of the drawing
RISE = SIG * T
assert abs(RISE - 1.2) < 1e-12


def vx(x):
    return 0.0 if x < 0 else (SIG * x if x < T else RISE)


C, RA, A0 = (1.7, 0.0), 1.6, 38.0
P = (-1.3, 0.0)

ALT = ("(a) Two vertical sheets close together, marked minus on the left and plus on the right, and the graph of "
       "the potential across them: flat and low on the left, a steep straight rise between the sheets marked "
       "sigma t over epsilon 0, and flat and high on the right. (b) A curved layer, an arc bulging toward a "
       "point P on its left, with plus signs on the side toward P and minus signs on the far side; two accent "
       "lines from P to the ends of the arc enclose a shaded cone marked Omega.")


@figure("e4-02-layer", size=(FULL, 1.85), panels=2, ratios=(1.0, 1.1), alt=ALT)
def layer(a, b):
    f = ph.Frame(a, (-1.6, 2.2), (-0.3, 1.7), box=(-1.6, -0.3, 2.2, 1.7))
    f.axes("x", "V", xticks=(), yticks=(), grid=False, xat=-0.3, yat=-1.6, over=0.2)
    for x, s in ((0.0, "-"), (T, "+")):
        col = "ink" if s == "-" else "accent"
        a.segment((x, -0.3), (x, 1.6), color=col, width=style.CURVE)
        for y in (0.45, 0.95, 1.45):
            a.label((x, y), s, pos="left" if s == "-" else "right", color=col, size="footnotesize", tick=True)
    xs = np.linspace(-1.5, 2.1, 361)
    f.curve((xs, [vx(x) + 0.1 for x in xs]), color="ink", width=style.CURVE)
    a.brace((T + 1.0, 0.1), (T + 1.0, RISE + 0.1), "\\sigma t/\\varepsilon_0", amplitude=4)
    a.label((0.0, -0.3), "-\\sigma", pos="below", size="footnotesize")
    a.label((T, -0.3), "+\\sigma", pos="below", color="accent", size="footnotesize")
    a.caption = "two sheets"

    t = np.radians(np.linspace(180 - A0, 180 + A0, 61))
    arc = np.stack([C[0] + RA * np.cos(t), C[1] + RA * np.sin(t)], axis=1)
    e0, e1 = arc[0], arc[-1]
    b.region(np.vstack([[P], arc]), color="accent", k=0.85)
    b.segment(P, e0, color="accent", width=style.VECTOR)
    b.segment(P, e1, color="accent", width=style.VECTOR)
    b.path(arc, color="ink", width=style.CURVE * 1.6)
    for k in (6, 22, 39, 55):
        q = arc[k]
        n = (np.array(C) - q) / RA
        b.label(q - 0.17 * n, "+", pos="center", color="accent", size="footnotesize", tick=True)
        b.label(q + 0.17 * n, "-", pos="center", size="footnotesize", tick=True)
    b.point(P, "P", pos="left", r=1.9)
    b.label((-0.45, 0.0), "\\Omega", pos="center", color="accent")
    b.text(arc[-1], "layer", pos="below", size="footnotesize")
    b.caption = "solid angle"
