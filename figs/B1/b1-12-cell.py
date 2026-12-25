"""B1, Chapter 12, fig:saf-cell, Section 2 (crumple zones). A sketch of a car from the side, not to scale: the front
and the back are crumple zones (shaded), the rigid cell around the seats has a thick outline, and two seats sit in
it. The car faces right."""

from phb.figlib import figure

ALT = ("A sketch of a car seen from the side, facing right. The front part, under the bonnet, and the back part, "
       "under the boot, are shaded and labelled crumple zone. The middle part, around the two seats under the "
       "roof, has a thick outline and is labelled rigid cell. Two wheels sit under the car.")

BODY = [(4.6, 0.35), (4.6, 0.8), (4.45, 0.95), (3.3, 1.1), (2.4, 1.75), (0.95, 1.75), (0.15, 1.2), (-0.55, 1.15),
        (-0.6, 0.75), (-0.5, 0.35)]
CELL = [(0.5, 0.35), (3.15, 0.35), (3.3, 1.1), (2.4, 1.75), (0.95, 1.75), (0.5, 1.28)]


def seat(c, x):
    c.path([(x, 0.55), (x + 0.5, 0.55), (x + 0.5, 0.7), (x + 0.02, 0.7), (x - 0.12, 1.35), (x - 0.27, 1.32),
            (x - 0.13, 0.7), (x, 0.55)], color="ink", width=0.6, closed=True, fill="white")


@figure("b1-12-cell", size=(4.7, 1.9), aspect="equal", alt=ALT)
def cell(c):
    c.path(BODY, color="ink", width=0.8, closed=True)
    c.region([(3.15, 0.35), (4.6, 0.35), (4.6, 0.8), (4.45, 0.95), (3.3, 1.1)], color="accent", k=0.65,
             edge="ink", width=0.6)
    c.region([(-0.5, 0.35), (0.5, 0.35), (0.5, 1.28), (0.15, 1.2), (-0.55, 1.15), (-0.6, 0.75)], color="accent",
             k=0.65, edge="ink", width=0.6)
    c.polygon(CELL, color="ink", width=1.8)
    seat(c, 1.35)
    seat(c, 2.45)
    for x in (0.0, 3.7):
        c.circle((x, 0.35), 0.33, color="ink", width=0.8, fill="white")
    c.segment((-1.0, 0.02), (5.0, 0.02), color="ink", width=0.5)
    c.text((4.3, 1.5), "crumple zone", pos="above")
    c.segment((4.1, 1.5), (3.95, 0.85), color="ink", width=0.4)
    c.text((-0.3, 1.75), "crumple zone", pos="above")
    c.segment((-0.3, 1.75), (-0.1, 1.0), color="ink", width=0.4)
    c.text((1.7, 1.75), "rigid cell", pos="above")
    c.view(-1.3, 5.3, 0.0, 2.2)
