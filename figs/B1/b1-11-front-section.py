"""B1, Chapter 11, fig:wth-front-section, Section 5 (fronts and storms). A cold front in cross-section, drawn with the
height stretched about 50 times: a wedge of cold air on the left moves to the right and pushes under the warm, damp
air, which rises over it, cools, and forms a cloud with rain above the front. Not to scale."""

import math

from phb.figlib import figure

ALT = ("A drawing, not to scale, of a cold front seen from the side. On the left a shaded wedge of air, labelled cold, "
       "dry air, sits on the ground; its front edge on the right is steep near the ground and slopes back to the "
       "left. An arrow inside it points right. On the right, warm, damp air: a curved arrow runs from the right "
       "along the ground and up over the wedge. A tall puffy cloud stands above the front edge with short lines of "
       "rain under it. The front edge on the ground is labelled front.")

WEDGE = [(0.0, 1.9), (1.5, 1.75), (3.0, 1.45), (4.2, 1.05), (5.0, 0.65), (5.5, 0.3), (5.75, 0.0)]


def cloud(c, x0, x1, base, bumps):
    top = []
    for k in range(81):
        x = x0 + (x1 - x0) * k / 80
        y = base
        for cx, cy, r in bumps:
            if abs(x - cx) < r:
                y = max(y, cy + math.sqrt(r * r - (x - cx) ** 2))
        top.append((x, y))
    c.region([(x0, base), (x1, base)] + top[::-1], color="muted", k=0.85, edge="ink", width=0.6)


@figure("b1-11-front-section", size=(5.0, 2.5), alt=ALT)
def front_section(c):
    c.region([(0.0, 0.0)] + WEDGE[::-1] + [(0.0, 0.0)], color="accent", k=0.75)
    c.curve(WEDGE, color="ink", width=1.0)
    c.segment((-0.1, 0.0), (9.6, 0.0), color="ink", width=1.0)
    c.arrow((1.0, 0.45), (2.6, 0.45), color="ink", width=1.2)
    c.text((1.4, 1.0), "cold, dry air", pos="center")
    c.path([(9.3, 0.3), (7.4, 0.3), (6.3, 0.55), (5.5, 1.3), (5.1, 2.1)], color="accent", width=1.2, arrow="->")
    c.text((8.0, 0.45), "warm, damp air", pos="above", halo=True)
    cloud(c, 3.9, 6.9, 2.25, [(4.5, 2.35, 0.5), (5.3, 2.7, 0.75), (6.2, 2.4, 0.55)])
    for x in (4.1, 4.5, 4.9, 5.85, 6.25):
        c.segment((x, 2.15), (x - 0.12, 1.6), color="accent", width=0.6)
    c.point((5.75, 0.0), r=1.6)
    c.text((5.75, -0.08), "front", pos="below")
    c.text((7.1, 2.9), "cloud and rain", pos="right", halo=True)
    c.view(-0.2, 9.8, -0.5, 3.6)
