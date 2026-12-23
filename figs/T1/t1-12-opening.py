"""T1, Chapter 12, fig:phs-opening, the opening. A pot of water boiling on a flame at five places, from Hanoi by the
sea to the top of Everest, set on a mountain drawn with the heights to scale, 1 unit of the drawing for 2000 m.

Above each pot stands its boiling point, tb(isa(z)) of _t1_12: the pressure of the standard atmosphere at the height
[@ussa1976] and the boiling point from the rows of data/T1/nist-webbook-fluids/extract/water-saturation.csv. The
asserts check the five boiling points to one decimal, as the caption gives them. The drawing is not to scale across.
"""

from _t1_12 import PLACES, isa, pot, tb

from phb.figlib import FULL, figure, style

TB = [tb(isa(z)) - 273.15 for _, z in PLACES]
assert [round(t, 1) for t in TB] == [99.9, 95.0, 89.5, 87.8, 70.2]
XS = [0.7, 2.7, 4.7, 6.6, 9.0]

ALT = ("A mountain range in profile rises from the sea on the left to a high peak on the right. Five small pots of "
       "water boil on flames at five places along it, each with its name and height below and its boiling point "
       "above: Hanoi, 10 m, 99.9 °C; Đà Lạt, 1500 m, 95.0 °C; Fansipan, 3143 m, 89.5 °C; La Paz, 3640 m, 87.8 °C; "
       "and Everest, 8849 m, 70.2 °C, on the peak.")


def y_of(z):
    return z / 2000


@figure("t1-12-opening", size=(FULL, 3.0), alt=ALT)
def opening(c):
    ground = [(-0.3, -0.2), (-0.3, 0.0), (1.3, 0.0), (2.0, 0.5), (2.4, y_of(1500)), (3.0, y_of(1500)), (3.6, 1.1),
              (4.4, y_of(3143)), (5.0, y_of(3143)), (5.6, 1.4), (6.3, y_of(3640)), (6.9, y_of(3640)),
              (7.6, 2.6), (8.0, 2.3), (8.4, y_of(8849)), (9.6, y_of(8849)), (10.0, 3.0), (10.0, -0.2)]
    c.region(ground, color="muted", k=0.75)
    c.path(ground[1:-1], color="muted", width=style.VECTOR)
    c.region([(-0.3, -0.2), (0.2, -0.2), (0.2, 0.0), (-0.3, 0.0)], color="series1", k=0.6)
    for (name, z), x, t in zip(PLACES, XS, TB):
        y = y_of(z)
        top = pot(c, x, y)
        c.label((top[0], top[1] + 0.3), rf"{t:.1f}\,^\circ\mathrm{{C}}", pos="above", gap=2)
        drop = 0.2 if z < 100 else 0.0
        c.text((x, y - 0.05 - drop), name, pos="below", gap=2)
        c.label((x, y - 0.33 - drop), rf"{z:.0f}\,\mathrm{{m}}", pos="below", gap=2, size="footnotesize")
    c.view(-0.3, 10.0, -0.9, 5.6)
