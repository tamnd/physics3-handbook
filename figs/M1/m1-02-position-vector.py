"""M1, Chapter 2, fig:position-vector.

The position vector r of a point P is the arrow from the origin O to P. Its components x, y and z are the
distances along the three axes; the unit vectors x-hat, y-hat and z-hat have length 1. The point is (3, 2, 2.5) m.
"""

import math

from phb.figlib import HALF, figure

P = (3.0, 2.0, 2.5)
R = math.sqrt(sum(v * v for v in P))
assert abs(R - 4.39) < 0.01

ALT = ("Three axes x, y and z meet at the origin O. An arrow r goes from O to a point P. Dashed lines drop from P to "
       "the floor plane and then to the x and y axes, which shows the components x, y and z. Three short arrows of "
       "length 1 along the axes are the unit vectors.")


@figure("m1-02-position-vector", size=(HALF + 0.4, 2.6), view=(-35, 20), alt=ALT)
def position_vector(c):
    x, y, z = P
    c.axes3((4.0, 3.2, 3.2), labels=("x", "y", "z"))
    foot = (x, y, 0)
    c.segment3((x, 0, 0), foot, color="muted", width=0.5, dash="dashed")
    c.segment3((0, y, 0), foot, color="muted", width=0.5, dash="dashed")
    c.segment3(foot, P, color="muted", width=0.5, dash="dashed")
    c.segment3((0, 0, 0), P, color="accent", width=1.2, arrow=True)
    c.label((x * 0.5, y * 0.5, z * 0.5), r"\mathbf{r}", pos="above left", color="accent")
    for e, lab in (((1, 0, 0), r"\hat{\mathbf{x}}"), ((0, 1, 0), r"\hat{\mathbf{y}}"), ((0, 0, 1), r"\hat{\mathbf{z}}")):
        c.segment3((0, 0, 0), e, color="ink", width=1.0, arrow=True)
        c.label(e, lab, pos="below" if e[2] == 0 else "left")
    c.point(P, "P", pos="above right")
    c.point((0, 0, 0), "O", pos="below left")
    c.label((x / 2, 0, 0), "x", pos="below")
    c.label((x, y / 2, 0), "y", pos="below right")
    c.label((x, y, z / 2), "z", pos="right")
