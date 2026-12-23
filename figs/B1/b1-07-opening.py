"""B1, Chapter 7, fig:bol-opening, the opening. A pot of water boiling on a camping stove on the top of Fansipan,
with a thermometer in the water that reads 89.5 °C, the boiling point at the pressure of the standard atmosphere
there (_b1_07: eq:bol-standard and the saturation curve of data/B1/water-properties). On the right, a scale of
heights, 1 cm for 2000 m in the units of the drawing, marks the four places of the chapter with the boiling point at
each. The asserts check the four boiling points of tbl:bol-places to one decimal. The drawing is not to scale."""

import math

from phb.figlib import figure

from _b1_07 import PLACES, boiling_point, standard

TB = {name: boiling_point(standard(z)) for name, z in PLACES}
assert [round(TB[n], 1) for n, _ in PLACES] == [99.9, 95.0, 89.5, 70.2]

ALT = ("On the left, a pot of water on a small camping stove stands on the flat top of a mountain. Bubbles rise in "
       "the water and steam curls up above the pot. A thermometer leans in the water, and its reading is 89.5 °C. "
       "On the right, a vertical scale of heights has four marks: Hanoi at 10 m, 99.9 °C; Đà Lạt at 1500 m, "
       "95.0 °C; Fansipan at 3143 m, 89.5 °C, marked with a dot; and Everest at 8849 m, 70.2 °C.")

SX = 7.0


def y_of(z):
    return 0.3 + z / 2000


def flame(cx, y0):
    return [(cx - 0.16, y0), (cx - 0.09, y0 + 0.18), (cx, y0 + 0.36), (cx + 0.09, y0 + 0.18), (cx + 0.16, y0)]


@figure("b1-07-opening", size=(5.3, 2.8), alt=ALT)
def opening(c):
    c.region([(-0.6, -0.5), (0.2, 0.0), (1.0, 0.4), (4.4, 0.4), (5.2, 0.0), (5.9, -0.5)], color="muted", k=0.7)
    c.polyline([(-0.6, -0.5), (0.2, 0.0), (1.0, 0.4), (4.4, 0.4), (5.2, 0.0), (5.9, -0.5)], color="muted",
               width=0.8)
    c.segment((1.9, 0.4), (2.1, 0.8), color="ink", width=1.0)
    c.segment((3.3, 0.4), (3.1, 0.8), color="ink", width=1.0)
    c.rounded_rect(1.85, 0.75, 3.35, 0.95, 0.06, color="ink", width=0.9, fill="white")
    for x in (2.2, 2.6, 3.0):
        c.polygon(flame(x, 0.95), fill="accent", color="accent", width=0.4)
    x0, x1, y0, y1, lvl = 1.3, 3.9, 1.3, 3.0, 2.6
    c.region([(x0, y0), (x1, y0), (x1, lvl), (x0, lvl)], color="accent", k=0.82)
    c.segment((x0, lvl), (x1, lvl), color="accent", width=0.8)
    c.polyline([(x0 - 0.1, y1), (x0, y1), (x0, y0), (x1, y0), (x1, y1), (x1 + 0.1, y1)], color="ink", width=1.4)
    c.segment((x0 - 0.45, 2.75), (x0, 2.75), color="ink", width=1.2)
    for (bx, by), r in (((1.8, 1.7), 0.08), ((2.1, 2.2), 0.06), ((2.6, 1.9), 0.07), ((2.9, 2.4), 0.05),
                        ((2.3, 1.55), 0.05)):
        c.circle((bx, by), r, color="accent", width=0.5)
    for sx in (1.9, 2.6):
        c.curve([(sx + 0.12 * math.sin(3 * t), 3.15 + 0.3 * t) for t in [k / 10 for k in range(0, 23)]],
                color="muted", width=0.7)
    a = math.radians(68)
    bx, by, ln = 3.25, 1.6, 2.7
    tx, ty = bx + ln * math.cos(a), by + ln * math.sin(a)
    nx, ny = 0.07 * math.sin(a), -0.07 * math.cos(a)
    c.polygon([(bx + nx, by + ny), (tx + nx, ty + ny), (tx - nx, ty - ny), (bx - nx, by - ny)], fill="white",
              color="ink", width=0.7)
    c.segment((bx, by), (bx + 0.55 * ln * math.cos(a), by + 0.55 * ln * math.sin(a)), color="accent", width=1.6)
    c.circle((bx, by), 0.13, color="ink", width=0.7, fill="accent")
    c.text((tx + 0.1, ty - 0.05), "89.5 °C", pos="right")

    top = y_of(9100)
    c.arrow((SX, y_of(0) - 0.2), (SX, top), color="ink", width=0.9)
    c.text((SX, top), "height", pos="above")
    for name, z in PLACES:
        y = y_of(z)
        c.segment((SX - 0.1, y), (SX + 0.1, y), color="ink", width=0.9)
        c.text((SX - 0.1, y), f"{z:.0f} m", pos="left")
        c.text((SX + 0.1, y), f"{name}, {TB[name]:.1f} °C", pos="right")
    c.point((SX, y_of(3143)), color="accent", r=2.4)
    c.view(-0.6, 10.4, -0.5, 5.3)
