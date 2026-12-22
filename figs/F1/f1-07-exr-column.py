"""F1, Chapter 7, fig:scl-exr-column. A tower of bricks of one cross-section A and height h, with the weight of the
tower above that the bottom layer carries, for exr:scl-column.
"""

from phb.figlib import FULL, figure, tint

X0, X1 = 1.6, 2.6                          # the sides of the tower on the page
Y0, NL, BH = 0.45, 9, 0.24                 # the base, the number of layers, the height of one layer
YT = Y0 + NL * BH
K = 0.45                                   # the depth of the top face on the page (oblique)

ALT = ("A tall tower of bricks drawn from the front, with the height h marked by a double arrow on its left. The "
       "bottom layer is filled in the accent. A down arrow marked rho g h A shows the weight of the tower above "
       "it. The top face of the tower has the label A.")


@figure("f1-07-exr-column", size=(FULL, 3.1), alt=ALT)
def column(c):
    for i in range(NL):
        y = Y0 + i * BH
        fill = tint("accent", 0.55) if i == 0 else tint("ink", 0.88)
        c.path([(X0, y), (X1, y), (X1, y + BH), (X0, y + BH)], color="ink", width=0.7, closed=True, fill=fill)
        xm = (X0 + X1) / 2 + (0.25 if i % 2 else 0.0)
        for xs in (xm - 0.5, xm):
            if X0 < xs < X1:
                c.path([(xs, y), (xs, y + BH)], color="ink", width=0.5)
    dx, dy = 0.5 * K, 0.35 * K
    c.path([(X0, YT), (X1, YT), (X1 + dx, YT + dy), (X0 + dx, YT + dy)], color="ink", width=0.7, closed=True,
           fill=tint("ink", 0.94))
    c.path([(X1, Y0), (X1 + dx, Y0 + dy), (X1 + dx, YT + dy), (X1, YT)], color="ink", width=0.7, closed=True,
           fill=tint("ink", 0.78))
    c.label(((X0 + X1 + dx) / 2, YT + dy), "A", pos="above", gap=3)
    c.path([(0.3, Y0), (4.9, Y0)], color="ink", width=1.0)
    xa = X0 - 0.35
    c.arrow((xa, Y0), (xa, YT), both=True, width=0.7)
    c.label((xa, (Y0 + YT) / 2), "h", pos="left", gap=4)
    xf = X1 + dx + 0.45
    c.arrow((xf, Y0 + 1.1), (xf, Y0 + BH + 0.03), width=1.2, color="accent")
    c.label((xf, Y0 + 0.75), r"\rho g h A", pos="right", gap=5)
