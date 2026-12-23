"""F1, Chapter 11, fig:phe-column. A column of rock of height h stands on the ground of a body with the gravity g. Its
weight presses on the rock under it with rho g h for each area of the base (eq:phe-column-pressure). Where this is
larger than the yield stress sigma_y, the rock under the base flows out to the sides.
"""

from phb.figlib import WIDE, figure, style, tint

X0, X1 = 1.7, 2.5                                  # the sides of the column
YG, YT = 0.8, 2.6                                  # the ground and the top of the column

ALT = ("A tall rectangle of rock in light brown stands on a wide band of ground, also light brown. A double arrow at "
       "the left of the rectangle, from the ground to its top, is marked h. An arrow at the right points down, marked "
       "g. Three short black arrows point down onto the base of the column, marked rho g h. Under the base two "
       "curved arrows in the accent point out to the left and to the right, with the words flows out if, and rho g h "
       "greater than sigma_y.")


@figure("f1-11-column", size=(WIDE, 2.9), alt=ALT)
def column(c):
    c.polygon([(0.3, 0.2), (3.9, 0.2), (3.9, YG), (0.3, YG)], fill=tint("series2", 0.82), color=None)
    c.path([(0.3, YG), (3.9, YG)], color="series2", width=0.8)
    c.polygon([(X0, YG), (X1, YG), (X1, YT), (X0, YT)], fill=tint("series2", 0.68), color="series2", width=0.8)
    c.arrow((X0 - 0.2, YG), (X0 - 0.2, YT), both=True, width=style.CTRL)
    c.label((X0 - 0.2, (YG + YT) / 2), "h", pos="left", gap=3)
    c.arrow((X1 + 0.45, YT - 0.1), (X1 + 0.45, YT - 0.6), width=1.0)
    c.label((X1 + 0.45, YT - 0.35), "g", pos="right", gap=3)
    for x in (X0 + 0.15, (X0 + X1) / 2, X1 - 0.15):
        c.arrow((x, YG + 0.4), (x, YG + 0.04), width=1.0)
    c.label(((X0 + X1) / 2, YG + 0.45), r"\rho g h", pos="above", gap=2)
    ym = YG - 0.25
    for s in (-1, 1):
        xa = (X0 + X1) / 2 + s * 0.2
        c.path([(xa, YG - 0.08), (xa + s * 0.25, ym), (xa + s * 0.75, ym - 0.05)], color="accent", width=1.2,
               arrow="->", smooth=True)
    c.text((2.1, ym - 0.17), "flows out if", pos="below")
    c.label((2.1, ym - 0.4), r"\rho g h > \sigma_\mathrm{y}", pos="below", gap=2)
