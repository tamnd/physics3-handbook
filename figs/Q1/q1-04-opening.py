"""Q1, Chapter 4, fig:pho-opening. The idea of Millikan's apparatus of 1916, a scheme from the description in his
paper (Phys. Rev. 7, 355), not to scale and not his drawing: a wheel in a vacuum carries cylinders of sodium,
potassium and lithium; a knife, turned from outside by a magnet, cuts a fresh surface; light of one line of a
mercury arc falls on it through a window; a cage of copper gauze collects the electrons; a plate on the other side
measures the contact potential."""

import math

from phb.figlib import FULL, figure, style

ALT = ("A scheme of a vacuum vessel drawn as a large rounded box. In the middle a wheel carries three small "
       "cylinders labelled Na, K and Li. The cylinder on the left faces a window in the left wall, through which "
       "a wavy arrow labelled mercury light enters. A dashed arc around the left cylinder is labelled copper "
       "gauze. Above the left cylinder a small blade labelled knife is joined by a dotted line to a box labelled "
       "magnet outside the top of the vessel. On the right of the wheel a vertical plate is labelled plate for "
       "the contact potential. A pipe at the bottom is labelled to the pump.")

R = 0.75


@figure("q1-04-opening", size=(FULL, 2.9), alt=ALT)
def opening(c):
    c.rounded_rect(-3.4, -1.7, 4.4, 1.7, 0.35, color="ink", width=style.VECTOR)
    c.polygon([(-3.48, -0.3), (-3.32, -0.3), (-3.32, 0.3), (-3.48, 0.3)], fill="accent!15", color="accent",
              width=style.CTRL)
    c.circle((0, 0), R, color="ink", width=style.VECTOR)
    c.circle((0, 0), 0.08, color="ink", fill="ink", width=style.CTRL)
    for a, name in ((180, "Na"), (60, "K"), (300, "Li")):
        x, y = R * math.cos(math.radians(a)), R * math.sin(math.radians(a))
        c.segment((0, 0), (x * 0.7, y * 0.7), color="ink", width=style.CTRL)
        c.circle((x, y), 0.22, color="ink", fill="light", width=style.VECTOR)
        c.label((x, y), rf"\mathrm{{{name}}}", pos="center", size="footnotesize")
    pts = [(-4.6 + 3.3 * s / 80, 0.06 * math.sin(2 * math.pi * 10 * s / 80)) for s in range(81)]
    c.path(pts[:-5], color="accent", width=style.VECTOR)
    c.arrow(pts[-6], (-R - 0.25, 0.0), color="accent", width=style.VECTOR)
    c.text((-4.0, 0.62), "mercury", pos="above", color="accent")
    c.text((-4.0, 0.62), "light", pos="below", color="accent")
    c.arc((-R, 0), 0.75, 95, 265, color="ink", width=style.VECTOR, dash="dashed")
    c.text((-R - 0.6, -0.75), "copper gauze", pos="below left")
    c.polygon([(-0.95, 0.42), (-0.55, 0.42), (-0.75, 0.25)], fill="ink", color="ink", width=style.CTRL)
    c.segment((-0.75, 0.42), (-0.75, 1.7), color="muted", width=style.CTRL, dash="dotted")
    c.text((-0.55, 0.9), "knife", pos="right")
    c.rounded_rect(-1.25, 1.85, -0.25, 2.25, 0.08, color="ink", fill="light", width=style.CTRL)
    c.text((-0.25, 2.05), "magnet", pos="right")
    c.polygon([(1.55, -0.7), (1.7, -0.7), (1.7, 0.7), (1.55, 0.7)], fill="muted", color="ink", width=style.CTRL)
    c.text((1.8, 0.0), "plate for the", pos="above right")
    c.text((1.8, 0.0), "contact potential", pos="below right")
    c.path([(-0.2, -1.7), (-0.2, -2.2)], color="ink", width=style.VECTOR)
    c.path([(0.2, -1.7), (0.2, -2.2)], color="ink", width=style.VECTOR)
    c.text((0.3, -2.0), "to the pump", pos="right")
