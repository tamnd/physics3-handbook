"""M1, Chapter 2, fig:components-two-axes.

One displacement, two sets of axes. The arrow (4, 3) m in the axes x, y has the components (4.96, 0.60) m in the axes
x', y' turned by phi = 30 degrees. The components change; the arrow and its length, 5 m, do not.
"""

import math

from phb.figlib import HALF, figure

V = (4.0, 3.0)
PHI = math.radians(30)
XP = V[0] * math.cos(PHI) + V[1] * math.sin(PHI)
YP = -V[0] * math.sin(PHI) + V[1] * math.cos(PHI)
assert abs(XP - 4.964) < 1e-3 and abs(YP - 0.598) < 1e-3 and abs(math.hypot(XP, YP) - 5) < 1e-9

ALT = ("An arrow from the origin to the point (4, 3) is drawn over two sets of axes. Grey dashed lines give its "
       "components 4 and 3 on the axes x and y, and its components 4.96 and 0.60 on the axes x' and y', which are "
       "turned by 30 degrees. The arrow is the same in both.")


@figure("m1-02-components-two-axes", size=(HALF + 0.6, 2.6), alt=ALT)
def components(c):
    ex, ey = (math.cos(PHI), math.sin(PHI)), (-math.sin(PHI), math.cos(PHI))
    c.arrow((-0.4, 0), (5.6, 0), color="ink", width=0.5)
    c.arrow((0, -0.4), (0, 4.2), color="ink", width=0.5)
    c.label((5.6, 0), "x", pos="below")
    c.label((0, 4.2), "y", pos="left")
    L1, L2 = 5.8, 2.8
    c.arrow((0, 0), (L1 * ex[0], L1 * ex[1]), color="muted", width=0.5)
    c.arrow((0, 0), (L2 * ey[0], L2 * ey[1]), color="muted", width=0.5)
    c.label((L1 * ex[0], L1 * ex[1]), "x'", pos="right", color="muted")
    c.label((L2 * ey[0], L2 * ey[1]), "y'", pos="left", color="muted")
    c.helper(V, (V[0], 0))
    c.helper(V, (0, V[1]))
    fx = (XP * ex[0], XP * ex[1])
    fy = (YP * ey[0], YP * ey[1])
    c.helper(V, fx)
    c.helper(V, fy)
    c.right_angle(fx, (0, 0), V)
    c.point((V[0], 0), None)
    c.point((0, V[1]), None)
    c.label((V[0], 0), "4", pos="below", size="footnotesize")
    c.label((0, V[1]), "3", pos="left", size="footnotesize")
    c.label(fx, "4.96", pos="below right", size="footnotesize", color="muted")
    c.label(fy, "0.60", pos="left", size="footnotesize", color="muted")
    c.arrow((0, 0), V, color="accent", width=1.2)
    c.label((V[0] * 0.45, V[1] * 0.45), r"\Delta\mathbf{r}", pos="above left", color="accent", halo=True)
    c.angle((0, 0), (1, 0), ex, r"\varphi", r=22)
