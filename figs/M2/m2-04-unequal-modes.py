"""M2, Chapter 4, fig:cpl-unequal-modes. The shapes of the modes of ex:cpl-unequal (m1 = 1.0 kg, m2 = 2.0 kg, three
springs of 100 N/m): a = (1, (1 + sqrt3)/2) and b = (1, (1 - sqrt3)/2). (a) In the plane of x1 and x2 the angle
between them is 73.9 degrees. (b) In the plane of sqrt(m1) x1 and sqrt(m2) x2 (masses in kg) they are at right
angles."""

import math

from phb.figlib import FULL, figure

ALT = ("Two plots. Left: axes x 1 and x 2, with two arrows from the origin, a up and to the right, steeper than "
       "45 degrees, and b to the right and a little down; the angle between them is marked 73.9 degrees. Right: the "
       "axes root m 1 times x 1 and root m 2 times x 2, with the same two shapes drawn there; a is steeper, b points "
       "further down, and a right-angle mark sits between them.")

A2 = (1 + math.sqrt(3)) / 2
B2 = (1 - math.sqrt(3)) / 2


def panel(c, ox, a, b, xl, yl, angle_label, title):
    s = 1.45
    c.arrow((ox - 0.5, 0), (ox + 3.0, 0), color="ink", width=0.5)
    c.arrow((ox, -1.2), (ox, 3.4), color="ink", width=0.5)
    c.label((ox + 3.0, 0), xl, pos="right")
    c.label((ox, 3.4), yl, pos="right")
    pa = (ox + s * a[0], s * a[1])
    pb = (ox + s * b[0], s * b[1])
    c.arrow((ox, 0), pa, color="accent", width=1.1)
    c.arrow((ox, 0), pb, color="ink", width=1.1)
    c.label(pa, r"\mathbf{a}", pos="above right", color="accent")
    c.label(pb, r"\mathbf{b}", pos="right", color="ink")
    if angle_label:
        c.angle((ox, 0), pb, pa, angle_label, r=16)
    else:
        c.right_angle((ox, 0), pb, pa, s=7)
    c.text((ox - 0.9, 3.65), title, pos="right")


@figure("m2-04-unequal-modes", size=(FULL, 2.5), alt=ALT)
def unequal_modes(c):
    c.view(0, 10.6, -1.3, 3.7)
    panel(c, 1.2, (1, A2), (1, B2), "x_1", "x_2", r"73.9^\circ", "(a)")
    r2 = math.sqrt(2)
    panel(c, 6.6, (1, A2 * r2), (1, B2 * r2), r"\sqrt{m_1}\,x_1", r"\sqrt{m_2}\,x_2", None, "(b)")
