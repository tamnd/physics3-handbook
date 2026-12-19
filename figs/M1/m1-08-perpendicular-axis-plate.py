"""M1, Chapter 8, fig:perpendicular-axis-plate. A flat plate in the plane z = 0. A piece dm at (x, y) is at the distance
sqrt(y^2) from the x axis, sqrt(x^2) from the y axis, and sqrt(x^2 + y^2) from the z axis, so I_z = I_x + I_y. The
theorem holds only for a flat body: a piece out of the plane would add z^2 to I_x and I_y but not to I_z."""

import numpy as np

from phb.figlib import WIDE, figure, style, tint

ALT = ("A flat plate in a horizontal plane, seen in perspective, with three axes x, y and z through a point O of the "
       "plate; z stands at right angles to the plate. A small piece dm of the plate sits at the point with "
       "coordinates x and y. Dashed lines show its distances x and y to the two axes in the plate, and a line from O "
       "shows its distance rho to the z axis.")

P = np.array([1.1, 0.8, 0.0])


@figure("m1-08-perpendicular-axis-plate", size=(WIDE, 2.4), view=(-55, 24), alt=ALT)
def plate(c):
    a, b = 1.7, 1.3
    c.polygon3([(-a, -b, 0), (a, -b, 0), (a, b, 0), (-a, b, 0)], fill="muted", k=0.8, opacity=0.8, edge="ink")
    c.arrow3((0, 0, 0), (2.3, 0, 0), color="ink", width=style.AXIS, label="x", pos="below")
    c.arrow3((0, 0, 0), (0, 2.0, 0), color="ink", width=style.AXIS, label="y", pos="right")
    c.arrow3((0, 0, 0), (0, 0, 1.8), color="accent", width=style.VECTOR, label="z", pos="right")
    c.segment3((P[0], 0, 0), P, color="muted", width=style.CTRL, dash="dashed")
    c.segment3((0, P[1], 0), P, color="muted", width=style.CTRL, dash="dashed")
    c.segment3((0, 0, 0), P, color="accent", width=style.VECTOR)
    c.label(0.5 * P, r"\rho", pos="above", color="accent")
    c.label((P[0], 0, 0), "x", pos="below", size="footnotesize")
    c.label((0, P[1], 0), "y", pos="left", size="footnotesize")
    c.point(P, r"\mathrm{d}m", pos="right")
    c.point((0, 0, 0), "O", pos="below left")
