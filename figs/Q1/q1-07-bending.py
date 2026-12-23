"""Q1, Chapter 7, fig:dcy-bending. An alpha particle of 5.0 MeV, an electron of 1.0 MeV and a gamma ray enter a field
of 0.10 T into the page, drawn to scale in cm in a region of 20 cm by 12 cm. With the velocity along +x and B along
-z, q v x B points along +y for a positive charge: the alpha particle bends up on a circle of radius 3.22 m and the
electron bends down on a circle of radius 4.74 cm (ex:dcy-two-radii). After 20 cm the alpha path is 6 mm above
the line of the gamma ray."""

import math

from phb.figlib import FULL, figure, style

ALT = ("A plot to scale of a rectangular region of 20 cm by 12 cm with crosses that mark a field into the page. Three "
       "paths start at a dot on the left edge, 2 cm below the top, and go right. The gamma path is a straight "
       "horizontal line to the right edge. The alpha path is almost straight and ends at the right edge about 6 mm "
       "above the gamma line. The beta path curves down strongly on a half circle of radius 4.74 cm and comes back to "
       "the left edge below the dot. A scale bar is labelled 5 cm.")

C_LIGHT, B = 2.99792458e8, 0.10
M_ALPHA, M_E = 3727.38, 0.51100                       # MeV, rest energies
PC_A = math.sqrt(5.0 ** 2 + 2 * 5.0 * M_ALPHA)       # MeV, eq:fst-pc-from-k
PC_E = math.sqrt(1.0 ** 2 + 2 * 1.0 * M_E)
R_A = PC_A * 1e6 / (2 * C_LIGHT * B) * 100           # cm, r = p/(|q| B)
R_E = PC_E * 1e6 / (C_LIGHT * B) * 100
W, H, Y0 = 20.0, 12.0, 10.0                          # cm, the region and the height of the entry point
DEV = R_A - math.sqrt(R_A ** 2 - W ** 2)             # cm, the rise of the alpha path over the width
assert f"{PC_A:.1f}" == "193.1" and f"{R_A / 100:.2f}" == "3.22" and f"{R_E:.2f}" == "4.74"
assert f"{DEV * 10:.0f}" == "6" and round(R_A / R_E) == 68
assert Y0 - 2 * R_E > 0 and Y0 + DEV < H


@figure("q1-07-bending", size=(FULL, 3.4), alt=ALT)
def bending(c):
    c.polygon([(0, 0), (W, 0), (W, H), (0, H)], color="ink", width=style.CTRL)
    a = [(R_A * math.sin(t), Y0 + R_A - R_A * math.cos(t))
         for t in (math.asin(W / R_A) * i / 120 for i in range(121))]
    lab_a = a[int(0.85 * 120)]
    for i in range(10):
        for j in range(6):
            x, y = 1 + 2 * i, 1 + 2 * j
            near_e = abs(math.hypot(x, y - (Y0 - R_E)) - R_E) < 0.6 and x > -0.1
            if abs(y - Y0) > 0.8 and not near_e and not (12 < x < 19 and y < 2) \
                    and math.hypot(x - lab_a[0], y - lab_a[1]) > 1.0:
                c.label((x, y), r"\times", pos="center", color="muted", gap=0)
    c.segment((0, Y0), (W, Y0), color="series3", width=style.CURVE)
    c.label((W - 1.2, Y0), r"\gamma", pos="below", color="series3")
    n = 120
    c.path(a, color="series1", width=style.CURVE)
    c.label(lab_a, r"\alpha", pos="above", color="series1")
    e = [(R_E * math.cos(t), Y0 - R_E + R_E * math.sin(t))
         for t in (math.pi / 2 - math.pi * i / n for i in range(n + 1))]
    c.path(e, color="series2", width=style.CURVE)
    c.label((R_E, Y0 - R_E), r"\beta", pos="right", color="series2")
    c.point((0, Y0), color="ink", r=2.4)
    c.segment((13.0, 1.0), (18.0, 1.0), color="ink", width=style.VECTOR)
    for x in (13.0, 18.0):
        c.tick((x, 1.0), (0, 1), width=style.VECTOR)
    c.label((15.5, 1.0), r"5\ \mathrm{cm}", pos="above")
