"""E1, Chapter 4, fig:pot-two-spheres. Two conducting spheres, far apart and joined by a thin wire, at one potential.

The spheres of @ex:pot-two-spheres have the radii R1 = 8.0 cm and R2 = 2.0 cm and the common potential V = 30 kV.
Each is far from the other, so each is like a lone sphere: V = kQ/R, Q is proportional to R, and the field at the
surface is E = V/R. The arrows on each surface have a length proportional to E, so those on the small sphere are four
times as long. The wire is drawn short; in the example the spheres are far apart compared with their radii.
"""

import math

from phb.figlib import FULL, figure, style, tint

K = 8.988e9
R1, R2, V = 0.080, 0.020, 3.0e4
Q1, Q2 = V * R1 / K, V * R2 / K
E1, E2 = V / R1, V / R2
assert round(Q1 * 1e9) == 267 and round(Q2 * 1e9, 1) == 66.8
assert round(E1 / 1e5, 2) == 3.75 and round(E2 / 1e6, 2) == 1.5 and E2 / E1 == 4.0

S = 10.0                    # drawing units per metre
C1, C2 = (0.0, 0.0), (4.0, 0.0)
A = 0.25 / 3.75e5           # the length of an arrow per V/m

ALT = ("Two metal spheres, a large one on the left and a small one on the right, joined by a thin wire, so both are "
       "at the same potential. Arrows point out from each surface, with a length that shows the size of the field. "
       "The arrows on the small sphere are four times as long as those on the large one.")


def arrows(c, centre, r, e, angles):
    for deg in angles:
        t = math.radians(deg)
        u = (math.cos(t), math.sin(t))
        p0 = (centre[0] + r * u[0], centre[1] + r * u[1])
        p1 = (p0[0] + A * e * u[0], p0[1] + A * e * u[1])
        c.arrow(p0, p1, color="accent", width=style.VECTOR)


@figure("e1-04-two-spheres", size=(FULL, 2.1), alt=ALT)
def two_spheres(c):
    c.view(-1.4, 5.4, -1.55, 1.3)
    r1, r2 = S * R1, S * R2
    c.path([(C1[0] + r1, 0.0), (C2[0] - r2, 0.0)], color="ink", width=style.CTRL)
    for centre, r in ((C1, r1), (C2, r2)):
        c.circle(centre, r, color="accent", width=style.VECTOR, fill=tint("accent", 0.8))
    arrows(c, C1, r1, E1, [30 * k + 15 for k in range(12) if k not in (0, 11)])
    arrows(c, C2, r2, E2, [45 * k for k in range(8) if k != 4])
    t = math.radians(210)
    c.path([C1, (C1[0] + r1 * math.cos(t), r1 * math.sin(t))], color="ink", width=style.CONSTR)
    c.label((0.5 * r1 * math.cos(t), 0.5 * r1 * math.sin(t)), "R_1", pos="above", size="footnotesize")
    c.label((C1[0], -r1 - A * E1), r"E_1 = V/R_1", pos="below", gap=4)
    c.label((C2[0], -r2 - A * E2), r"E_2 = V/R_2 = 4E_1", pos="below", gap=4)
    c.label((2.15, 0.0), r"V", pos="above", gap=3)
