"""M2, Chapter 10, fig:dsp-exr-shelf. A tsunami crosses 3000 km of ocean 4000 m deep and then a shelf 200 km wide and
100 m deep before it reaches the coast. A section, not to scale."""

import math

from phb.figlib import FULL, figure, style, tint

ALT = ("A section through the sea, not to scale. On the left a source sends out a wave. The wave crosses deep ocean, "
       "4000 metres deep and 3000 kilometres wide, then a slope up to a shelf 100 metres deep and 200 kilometres "
       "wide, and then reaches the coast on the right.")


@figure("m2-10-exr-shelf", size=(FULL, 1.8), alt=ALT)
def shelf(c):
    floor = [(0, -2.0), (6.0, -2.0), (6.6, -0.35), (8.6, -0.35), (8.9, 0.25), (9.3, 0.4)]
    c.path(floor + [(9.3, -2.4), (0, -2.4)], closed=True, color="ink", width=style.VECTOR, fill=tint("muted", 0.75))
    c.path([(0, 0), (8.85, 0)], color="accent", width=style.VECTOR)
    c.path([(0.6 + 0.05 * i, 0.12 * math.exp(-((i - 10) / 4) ** 2)) for i in range(21)],
           color="accent", width=style.CURVE)
    c.arrow((1.8, 0.25), (2.8, 0.25), color="ink")
    c.label((0.9, 0.15), "\\text{source}", pos="above", gap=4)
    c.label((3.0, -1.0), "h = 4000\\ \\mathrm{m}", pos="center")
    c.label((7.6, -0.35), "h = 100\\ \\mathrm{m}", pos="below", gap=6)
    c.label((9.1, 0.4), "\\text{coast}", pos="above", gap=3)
    for xa, xb, lab in ((0, 6.0, "3000\\ \\mathrm{km}"), (6.6, 8.6, "200\\ \\mathrm{km}")):
        c.arrow((xa, -2.65), (xb, -2.65), color="ink", width=style.CTRL, both=True)
        c.label(((xa + xb) / 2, -2.65), lab, pos="below", gap=3)
