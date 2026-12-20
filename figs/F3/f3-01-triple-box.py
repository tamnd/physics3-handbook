"""F3, Chapter 1, fig:vec-triple-box. The box with the edges a, b and c, and the triple product c . (a x b).

a = (1.8, 0, 0) and b = (0.5, 1.2, 0) span the base, of area |a x b| = 2.16; a x b = (0, 0, 2.16) stands at a right
angle to it. c = (0.6, 0.4, 1.3) leans; the height of the box is the component of c along a x b, 1.3, so the volume
is c . (a x b) = 2.808 (asserted). The base is shaded, and the dashed line drops from the tip of c to the base.
"""

import numpy as np

from phb.figlib import figure, style

A = np.array([1.8, 0.0, 0.0])
B = np.array([0.5, 1.2, 0.0])
C = np.array([0.6, 0.4, 1.3])
N = np.cross(A, B)
H = float(C @ N / np.linalg.norm(N))
assert np.allclose(N, (0, 0, 2.16)) and abs(H - 1.3) < 1e-12 and abs(C @ N - 2.808) < 1e-12 and C @ N > 0

ALT = ("A slanted box in space. Three arrows from one corner form three of its edges: a along the front of the base, "
       "b going back along the base, and c leaning up and to the side. The base, made by a and b, is shaded. From "
       "the same corner an arrow a cross b stands straight up from the base, longer than the box is high. A dashed "
       "line drops from the tip of c straight down to the base, to a dot; it is the height h of the box.")


@figure("f3-01-triple-box", size=(3.6, 2.8), view=(-62, 20), alt=ALT)
def box(c):
    o = np.zeros(3)
    c.polygon3([o, A, A + B, B], fill="accent", k=0.82, opacity=0.8, edge=None)
    corners = (A, B, C, A + B, A + C, B + C, A + B + C)
    for p in corners:                   # the nine edges that do not start at the origin
        for e in (A, B, C):
            if any(np.allclose(p + e, v) for v in corners):
                c.segment3(p, p + e, color="muted", width=style.CONSTR)
    for v, name, pos in ((A, "\\mathbf{a}", "below"), (B, "\\mathbf{b}", "right"), (C, "\\mathbf{c}", "left")):
        c.segment3(o, v, color="ink", width=style.CURVE, arrow=True)
        c.label(v, name, pos=pos)
    c.segment3(o, N, color="accent", width=style.CURVE, arrow=True)
    c.label(N, "\\mathbf{a} \\times \\mathbf{b}", pos="left", color="accent")
    foot = C - H * N / np.linalg.norm(N)
    c.segment3(C, foot, color="ink", width=style.CTRL, dash="dashed")
    c.point(foot, r=1.4)
    c.label((C + foot) / 2, "h", pos="right")
