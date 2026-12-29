"""E4, Chapter 2, fig:mpl-exr-layer. A disc with a dipole layer, and the potential on its axis.

(a) The disc of radius R seen edge on, positive side up (+ above, - below), and a point on the axis at the height
z = 1.2 R. It sees the disc in the cone of half angle alpha (accent), tan(alpha) = R/z, so cos(alpha) =
z/sqrt(z^2 + R^2) = 0.768 and alpha = 39.8 degrees; the solid angle is Omega = 2 pi (1 - cos(alpha)).
(b) V on the axis in units of D/(2 eps0) against z/R from -3 to 3: V = 1 - z/sqrt(z^2 + R^2) for z > 0 and
V = -(1 - |z|/sqrt(z^2 + R^2)) for z < 0, odd in z, with the jump D/eps0 (two units) at z = 0. Asserted: the
value of cos(alpha), the jump, and V(3R) = 0.0513 against the far dipole value R^2/(2 z^2) = 0.0556.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ZP = 1.2


def v(z):
    s = 1.0 if z > 0 else -1.0
    return s * (1 - abs(z) / math.hypot(z, 1.0))


assert abs(ZP / math.hypot(ZP, 1.0) - 0.768) < 0.001
assert abs(math.degrees(math.atan(1 / ZP)) - 39.8) < 0.05
assert abs(v(1e-9) - v(-1e-9) - 2) < 1e-6
assert abs(v(3.0) - 0.0513) < 1e-4 and abs(1 / (2 * 9) - 0.0556) < 1e-4

ALT = ("(a) A disc seen edge on as a thick horizontal line, with plus signs above it and minus signs below. A point "
       "on the vertical axis above the centre is joined to both edges of the disc by accent lines, a shaded cone, "
       "and the half angle alpha between the axis and an edge line is marked at the point. The radius R and the "
       "height z are marked. (b) The potential on the axis against z from minus 3 R to 3 R. Left of zero it is "
       "negative and falls from near zero to minus one unit as z comes in to zero; there it jumps up by two units, "
       "marked D over epsilon 0, and on the right it falls from one unit back toward zero.")


@figure("e4-02-exr-layer", size=(FULL, 2.0), panels=2, ratios=(0.8, 1.2), share=False, alt=ALT)
def exr_layer(a, b):
    a.view(-1.55, 1.45, -0.75, 1.75)
    a.segment((0, -0.6), (0, 1.7), color="muted", width=style.CONSTR, arrow="->")
    p = (0.0, ZP)
    a.region([p, (-1.0, 0.0), (1.0, 0.0)], color="accent", edge="accent")
    a.segment((-1, 0), (1, 0), color="ink", width=2.2)
    for x in (-0.75, -0.25, 0.25, 0.75):
        a.label((x, 0.06), "+", pos="above", color="accent", size="footnotesize", math=False)
        a.label((x, -0.06), "-", pos="below", size="footnotesize")
    a.point(p, r=1.9)
    a.angle(p, (0.0, 0.0), (1.0, 0.0), label="\\alpha", r=20, color="accent")
    a.arrow((0, -0.48), (1, -0.48), color="ink", width=style.CTRL, both=True)
    a.label((0.5, -0.48), "R", pos="below", size="footnotesize")
    a.arrow((-1.3, 0), (-1.3, ZP), color="ink", width=style.CTRL, both=True)
    a.label((-1.3, ZP / 2), "z", pos="left", size="footnotesize")
    a.segment((-1.38, ZP), (-0.06, ZP), color="muted", width=style.CONSTR)

    f = ph.Frame(b, (-3, 3), (-1.2, 1.2), box=(0, -1.5, 4.6, 1.5))
    f.axes("z", "V", xticks=[-3, -2, -1, 0, 1, 2, 3],
           xticklabels=["-3R", "-2R", "-R", "0", "R", "2R", "3R"], yticks=[-1, 0, 1],
           yticklabels=["-\\mathcal{D}/2\\varepsilon_0", "0", "\\mathcal{D}/2\\varepsilon_0"], xat=-1.2)
    f.curve(v, -3, -1e-4, color="accent", width=style.CURVE)
    f.curve(v, 1e-4, 3, color="accent", width=style.CURVE)
    b.segment(f(0, -1), f(0, 1), color="muted", width=style.CONSTR, dash="dashed")
    f.point(0, 1, color="accent", r=1.9, hollow=True)
    f.point(0, -1, color="accent", r=1.9, hollow=True)
    b.brace(f(-0.06, -0.92), f(-0.06, 1), "\\mathcal{D}/\\varepsilon_0", amplitude=4.0)
