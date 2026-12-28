"""B2, Chapter 1, fig:enu-ex-roof, exr:enu-solar-roof. A home with 20 m^2 of solar panels on its roof, not to scale:
sunlight of 1330 kWh per square metre a year in Hanoi (refs/gsa2026), panels that pass on 20 percent and an inverter
that passes on 85 percent, both model values of the exercise."""

import math

from phb.figlib import figure  # noqa: E402

assert round(20 * 1330 * 0.20 * 0.85) == 4522

ALT = ("A drawing, not to scale. A house with a sloping roof carries a row of solar panels, labelled panels, 20 square "
       "metres and 20 percent. A sun at the upper left sends arrows to the panels, labelled 1330 kW h per square "
       "metre a "
       "year. A wire runs from the panels to a box on the wall labelled inverter 85 percent, and an arrow goes from "
       "the box into the house.")


@figure("b2-01-ex-roof", size=(3.4, 2.4), aspect="equal", alt=ALT)
def ex_roof(c):
    c.path([(1.0, 0), (3.0, 0), (3.0, 1.0), (1.0, 1.0), (1.0, 0)], color="ink", width=0.9)
    c.path([(0.8, 1.0), (2.0, 1.8), (3.2, 1.0)], color="ink", width=0.9)
    du, dn = (1.2 / math.hypot(1.2, 0.8), 0.8 / math.hypot(1.2, 0.8)), (-0.8 / 1.44, 1.2 / 1.44)
    p0 = (1.05 + 0.03 * dn[0], 1.17 + 0.03 * dn[1])
    for i in range(3):
        a = (p0[0] + du[0] * 0.3 * i, p0[1] + du[1] * 0.3 * i)
        b = (a[0] + du[0] * 0.27, a[1] + du[1] * 0.27)
        pts = [a, b, (b[0] + 0.1 * dn[0], b[1] + 0.1 * dn[1]), (a[0] + 0.1 * dn[0], a[1] + 0.1 * dn[1])]
        c.region(pts, color="series1", k=0.3, edge="series1", width=0.5)
    sun = [(0.22 * math.cos(t), 2.3 + 0.22 * math.sin(t)) for t in [2 * math.pi * i / 48 for i in range(48)]]
    c.region(sun, color="series2", k=0.6, edge="series2", width=0.8)
    for q in ((1.15, 1.45), (1.45, 1.65)):
        c.arrow((0.25, 2.15), q, color="series2", width=0.7)
    c.text((0.3, 2.38), "1330 kW h/m$^2$ a year", pos="right")
    c.text((2.3, 1.72), "panels: 20 m$^2$, 20\\,\\%", pos="above right")
    c.path([(1.12, 1.25), (0.7, 1.25), (0.7, 0.65)], color="ink", width=0.6)
    c.rounded_rect(0.6, 0.35, 1.0, 0.65, 0.04, color="ink", width=0.7)
    c.text((0.6, 0.5), "inverter 85\\,\\%", pos="left")
    c.arrow((1.0, 0.5), (1.5, 0.5), color="ink", width=0.7)
    c.text((2.0, 0.5), "home", pos="center")
