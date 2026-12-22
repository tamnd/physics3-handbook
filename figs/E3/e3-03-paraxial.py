"""E3, Chapter 3, fig:lns-paraxial. Parallel rays at the height h meet a convex glass surface (n = 1.52, R = 10 mm)
and cross the axis at the distance cross_axis(h) from the vertex, exact by Snell's law (_e3_03). The paraxial
approximation gives L0 = n R/(n - 1) = 29.2 mm for every height (eq:lns-surface-focus). The exact rays cross 0.58 mm
short at h = 3 mm and 1.67 mm short at h = 5 mm (asserted in _e3_03 and again here).
"""

import numpy as np

from _e3_03 import L0, W, cross_axis
from phb.figlib import figure, style
from phb.figlib import physics as ph

assert round(L0, 1) == 29.2
SHORT = {h: L0 - cross_axis(h) for h in (3.0, 5.0)}
assert round(SHORT[3.0], 2) == 0.58 and round(SHORT[5.0], 2) == 1.67

ALT = ("A graph for a glass surface. It shows the distance at which a ray parallel to the axis crosses the axis, "
       "against the height of the ray. The distance goes from 26 to 30 millimetres, and the height from 0 to 6 "
       "millimetres. A dashed horizontal line at 29.2 millimetres is the paraxial result. The exact curve starts "
       "on it at zero height and falls below it more and more steeply. It is 0.58 millimetres short at 3 "
       "millimetres and 1.67 millimetres short at 5 millimetres.")


@figure("e3-03-paraxial", size=(W(0.7), 2.4), alt=ALT)
def paraxial(c):
    f = ph.Frame(c, (0, 6), (26, 30), box=(0.0, 0.0, 6.0, 3.2))
    f.axes("h", r"s_\mathrm{i}", "mm", "mm", xticks=range(7), yticks=[26, 27, 28, 29, 30])
    f.curve(([0, 6], [L0, L0]), color="ink", width=style.VECTOR, dash="dashed")
    hs = np.linspace(0.0, 6.0, 241)
    f.curve((hs, [cross_axis(h) if h > 0 else L0 for h in hs]))
    for h, s in SHORT.items():
        f.point(h, L0 - s, r=2.4)
        c.path([f(h, L0 - s), f(h, L0)], color="muted", width=style.CONSTR, arrow="<->")
        c.label(f(h, L0 - s / 2), fr"{s:.2f}\ \mathrm{{mm}}", pos="right")
    c.text(f(0.3, L0), "paraxial", pos="above right")
    c.text(f(4.3, cross_axis(4.3)), "exact", pos="below left")
