"""E4, Chapter 3, fig:fim-exr-bar. A cylinder polarized along its axis, and the field at its centre against its shape.

(a) The cylinder from the side, drawn with L = 1.6 and R = 0.5 (L/2R = 1.6), its axis up, P up (accent). The bound
charge is +P on the top face (plus signs on the upper ellipse) and -P on the bottom face (minus signs on the lower
one); the curved side, parallel to P, has none.
(b) The factor 1 - L/sqrt(L^2 + 4R^2) = 1 - u/sqrt(u^2 + 1), u = L/2R, of the field at the centre,
E = -(P/eps0)(1 - L/sqrt(L^2 + 4R^2)) (exr:fim-bar), against u on a log scale from 0.01 to 100. It tends to 1 for a
thin disc (u -> 0, the field P/eps0 of a slab) and to 0 for a long bar. The sphere's 1/3 is the dashed level line.
The dot is L = 2R, u = 1, where the factor is 1 - 1/sqrt(2) = 0.293. Asserted: 0.950 for L = R/10, 0.293 for
L = 2R, 0.0194 for L = 10R (sol:exr:fim-bar), and 0.900 for the electret disc of (d), u = 0.1.
"""

import math

import numpy as np

from _e4_03a import minus, plus
from phb.figlib import figure, style, tint
from phb.figlib import physics as ph


def factor(u):
    return 1 - u / math.sqrt(u * u + 1)


assert abs(factor(0.05) - 0.950) < 0.0005 and abs(factor(1.0) - 0.293) < 0.0005
assert abs(factor(5.0) - 0.0194) < 0.00005 and abs(factor(0.1) - 0.900) < 0.0005
R, L, RY = 0.5, 1.6, 0.13

ALT = ("(a) A cylinder seen from the side, its axis vertical, with an accent arrow P pointing up inside it. Plus "
       "signs on the top face are marked plus P, minus signs on the bottom face are marked minus P, and the curved "
       "side carries none; the length L and the radius R are marked. (b) A graph of the factor 1 minus L over the "
       "square root of L squared plus 4 R squared against L over 2R on a log scale from 0.01 to 100. The curve "
       "starts near 1 for a thin disc on the left and falls to near 0 for a long bar on the right. A dashed level "
       "line at one third is marked for the sphere, and a dot on the curve at L equal to 2R is marked 0.293, a "
       "little below the line.")


def ell(cy, a0, a1, n=60):
    t = np.radians(np.linspace(a0, a1, n))
    return np.stack([R * np.cos(t), cy + RY * np.sin(t)], axis=1)


@figure("e4-03-exr-bar", size=(4.75, 2.0), panels=2, share=False, ratios=(1.55, 4.0), alt=ALT)
def bar(a, b):
    a.view(-1.05, 1.2, -1.3, 1.2)
    h = L / 2
    a.polygon([(-R, -h), (R, -h), (R, h), (-R, h)], fill=tint("muted", 0.85), color=None, layer=0)
    a.polygon(ell(-h, 180, 360), fill=tint("muted", 0.85), color=None, layer=0)
    a.polygon(ell(h, 0, 360), fill=tint("muted", 0.75), color=None, layer=0)
    a.path(ell(h, 0, 360), color="ink", width=style.VECTOR, closed=True)
    a.path(ell(-h, 180, 360), color="ink", width=style.VECTOR)
    a.path(ell(-h, 0, 180), color="ink", width=style.CTRL, dash="dashed")
    for s in (-1, 1):
        a.segment((s * R, -h), (s * R, h), color="ink", width=style.VECTOR)
    for x, y in ((-0.25, 0.0), (0.0, 0.06), (0.25, 0.0), (-0.12, -0.07), (0.13, -0.07)):
        plus(a, (x, h + y), 0.05)
        minus(a, (x, -h + y), 0.05)
    a.arrow((0, -0.45), (0, 0.45), color="accent", width=style.CURVE)
    a.label((0, 0.1), "\\mathbf{P}", pos="right", color="accent")
    a.label((R, h), "+P", pos="right", size="footnotesize")
    a.label((R, -h), "-P", pos="right", size="footnotesize")
    ph.dimension(a, (-R, -h), (-R, h), "L", offset=0.25)
    ph.dimension(a, (0, -h), (R, -h), "R", offset=-(RY + 0.12))
    a.caption = "the bound charge"

    f = ph.Frame(b, (-2.0, 2.0), (0.0, 1.0), box=(0, 0, 3.6, 1.7))
    f.axes("L/2R", "1 - L/\\sqrt{L^2 + 4R^2}", xticks=[-2, -1, 0, 1, 2],
           xticklabels=["0.01", "0.1", "1", "10", "100"], yticks=[0, 1 / 3, 0.5, 1],
           yticklabels=["0", "\\tfrac13", "0.5", "1"], grid=False)
    b.segment(f(-2, 1 / 3), f(2, 1 / 3), color="muted", width=style.CTRL, dash="dashed")
    b.text(f(1.95, 1 / 3), "sphere", pos="above left", size="footnotesize")
    f.curve(lambda x: factor(10 ** x), color="accent", n=400)
    b.segment(f(0, 0), f(0, factor(1.0)), color="muted", width=style.CONSTR, dash="dotted")
    f.point(0, factor(1.0), color="accent", r=2.2)
    b.label(f(0, factor(1.0)), "0.293", pos="below left", size="footnotesize")
    b.text(f(-1.95, 0.8), "thin disc", pos="right", size="footnotesize")
    b.text(f(1.2, factor(10 ** 1.2)), "long bar", pos="above", size="footnotesize")
    b.caption = "the factor of the field at the centre"
