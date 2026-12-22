"""F3, Chapter 7, fig:lsi-friction-paths. Friction on a box pushed across a floor by two paths, seen from above.

The box goes from A = (0, 0) to B = (4.0 m, 3.0 m): straight (5.0 m) or along the wall, 4.0 m east and then 3.0 m
north (7.0 m). Kinetic friction of size mu m g = 0.30 x 20 kg x 9.81 m/s^2 = 58.9 N points against the motion at each
point, so the work is -58.9 N times the length: -294 J and -412 J (asserted).
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

MU, M, G = 0.30, 20.0, 9.81
FR = MU * M * G
A, C, B = np.array([0.0, 0.0]), np.array([4.0, 0.0]), np.array([4.0, 3.0])
L1, L2 = float(np.linalg.norm(B - A)), 7.0
assert round(FR, 1) == 58.9 and L1 == 5.0
assert round(-FR * L1) == -294 and round(-FR * L2) == -412

ALT = ("A top view of a floor. A box goes from the point A at the lower left to the point B at the upper right "
       "by two paths: straight, 5.0 metres along the diagonal, or first 4.0 metres along the bottom and then 3.0 "
       "metres up. Along each path short arrows of the friction force point backward, against the motion.")


@figure("f3-07-friction-paths", size=(3.6, 2.4), alt=ALT)
def friction_paths(c):
    c.view(-0.6, 5.0, -0.8, 3.5)
    c.path([A, B], color="accent", width=style.CURVE, arrow="->")
    c.path([A, C, B], color="ink", width=style.CURVE, dash="dashed")
    u = (B - A) / L1
    for t in (1.4, 3.4):
        ph.force(c, A + t * u, -0.7 * u, color="accent", width=style.VECTOR)
    c.label(A + 3.4 * u - 0.7 * u, r"\mathbf{f}", pos="above left", color="accent", gap=2)
    for p, d in (((2.2, 0.0), (-0.7, 0.0)), ((4.0, 1.8), (0.0, -0.7))):
        ph.force(c, p, d, color="ink", width=style.VECTOR)
    c.point(A, "A", pos="below left")
    c.point(B, "B", pos="above right")
    c.label((A + B) / 2, r"5.0\,\mathrm{m}", pos="above left", gap=3, size="footnotesize")
    c.label((A + C) / 2 + (0.4, 0), r"4.0\,\mathrm{m}", pos="below", gap=3, size="footnotesize")
    c.label((C + B) / 2, r"3.0\,\mathrm{m}", pos="right", gap=4, size="footnotesize")
