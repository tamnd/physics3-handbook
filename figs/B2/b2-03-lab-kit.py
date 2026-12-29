"""B2, Chapter 3, fig:ghg-lab-kit, Section 6 (lab:ghg-clear-sky). The set-up of the lab: an infrared thermometer
on open ground takes in a cone about 7 degrees wide (a spot of 125 mm at 1 m, distance to spot 8:1, refs/fluke2013),
drawn straight up and at 30 degrees above the horizon. Shaded wedges 15 degrees wide on each side of the cones are
kept clear of the tree on the left and the house on the right. By day the Sun stays low, and the readings point at
least 45 degrees away from it."""

import math

from phb.figlib import figure

HALF = math.degrees(math.atan(0.125 / 2 / 1.0))
assert round(2 * HALF, 1) == 7.2
R, CLEAR, SUN_EL = 5.0, 15.0, 20.0


def ray(a: float, r: float = R) -> tuple[float, float]:
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))


def wedge(a0: float, a1: float, r: float = R) -> list[tuple[float, float]]:
    return [(0.0, 0.0)] + [ray(a0 + (a1 - a0) * k / 24, r) for k in range(25)]


def disc(p, r: float) -> list[tuple[float, float]]:
    return [(p[0] + r * math.cos(2 * math.pi * k / 72), p[1] + r * math.sin(2 * math.pi * k / 72)) for k in range(72)]


# the tree and the house must lie outside the cones and their clear wedges
TREE = (-3.2, 0.0, 2.6)          # x of the trunk, foot, top of the crown
HOUSE = (4.0, 6.0, 0.7)          # x0, x1, height of the roof
assert math.degrees(math.atan2(TREE[2], TREE[0])) > 90 + HALF + CLEAR
assert math.degrees(math.atan2(HOUSE[2], HOUSE[0])) < 30 - HALF - CLEAR
assert 180 - SUN_EL - 90 >= 45 and 180 - SUN_EL - 30 >= 45

ALT = ("A drawing of open ground with a small box, the thermometer, in the middle, a tree on the left and a house "
       "on the right. Two narrow cones leave the thermometer, one straight up and one at 30 degrees above the "
       "horizon towards the right, each labelled 7 degrees. On each side of each cone a shaded wedge labelled 15 "
       "degrees stays clear of the tree and the roof. Low on the left, the Sun stands about 20 degrees above the "
       "horizon, and an arc from the upright cone to the Sun is labelled at least 45 degrees.")


@figure("b2-03-lab-kit", size=(5.0, 3.0), alt=ALT)
def lab_kit(c):
    c.segment((-5.5, 0), (6.2, 0), color="ink", width=1.0)
    for a in (90, 30):
        c.region(wedge(a - HALF - CLEAR, a - HALF), color="muted", k=0.8)
        c.region(wedge(a + HALF, a + HALF + CLEAR), color="muted", k=0.8)
        c.region(wedge(a - HALF, a + HALF), color="series1", k=0.45, edge="series1", width=0.6)
    c.label(ray(90 + HALF, R + 0.1), r"7^\circ", pos="above left")
    c.label(ray(30 + HALF, R + 0.1), r"7^\circ", pos="above right")
    c.label(ray(90 + HALF + CLEAR / 2, R - 0.4), r"15^\circ", pos="center")
    c.label(ray(30 - HALF - CLEAR / 2, R - 0.4), r"15^\circ", pos="center")
    c.arc((0, 0), 1.3, 0, 30, color="ink", width=0.6)
    c.label(ray(15, 1.35), r"30^\circ", pos="right")
    # the thermometer
    c.region([(-0.18, 0.0), (0.18, 0.0), (0.18, 0.35), (-0.18, 0.35)], color="ink", k=0.3)
    c.text((0.3, -0.25), "thermometer", pos="below")
    # the tree and the house
    x, foot, top = TREE
    c.segment((x, foot), (x, top - 1.0), color="ink", width=2.0)
    c.region(disc((x, top - 0.6), 0.6), color="series3", k=0.4, edge="ink", width=0.6)
    c.text((x, -0.25), "tree", pos="below")
    x0, x1, h = HOUSE
    c.region([(x0, 0), (x1, 0), (x1, h - 0.35), ((x0 + x1) / 2, h), (x0, h - 0.35)], color="muted", k=0.8)
    c.polygon([(x0, 0), (x1, 0), (x1, h - 0.35), ((x0 + x1) / 2, h), (x0, h - 0.35)], color="ink", width=0.8)
    c.text(((x0 + x1) / 2, -0.25), "house", pos="below")
    # the Sun, low and away from the cones
    sun = ray(180 - SUN_EL, 4.6)
    c.region(disc(sun, 0.3), color="series2", k=0.2, edge="series2", width=0.8)
    c.text((sun[0], sun[1] - 0.4), "Sun", pos="below")
    c.arc((0, 0), 2.4, 90 + HALF, 180 - SUN_EL, color="ink", width=0.6, dash="dashed")
    c.label(ray(130, 1.9), r"\geq 45^\circ", pos="center")
