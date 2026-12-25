"""B1, Chapter 12, fig:saf-helmet-section, Section 3 (helmets). A bicycle helmet cut through, on a head that hits the
road with its side, not to scale: the head (a circle), soft pads, a liner of rigid foam and a thin shell outside it.
Where the helmet meets the road the liner is crushed flat over a patch."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

HEAD, PAD, LINER, SHELL = 1.0, 1.06, 1.36, 1.375  # radii of the drawing; the liner is drawn about 25 mm thick
CY = SHELL - 0.12  # the centre of the head above the road: the helmet has sunk 0.12 into its liner
A0, A1 = 150.0, 330.0  # the helmet covers the left and lower side, from A0 to A1 degrees (counterclockwise)
assert CY < SHELL and LINER - PAD > 4 * (SHELL - LINER)

ALT = ("A sketch of a head seen in section, as a circle, lying on its side on a road at the bottom. A helmet "
       "covers the left and lower half of the head. From the inside out it has a thin layer of pads, a thick "
       "shaded layer of foam labelled liner, and a thin dark line labelled shell. At the bottom, where the helmet "
       "touches the road, the shell and the liner are pressed flat over a short patch, labelled crushed foam.")


def ring(r, a0, a1, n=90):
    """The points of the circle of radius r about the head, from a0 to a1 degrees, cut flat at the road."""
    pts = []
    for k in range(n + 1):
        t = math.radians(a0 + (a1 - a0) * k / n)
        pts.append((r * math.cos(t), max(CY + r * math.sin(t), 0.0)))
    return pts


@figure("b1-12-helmet-section", size=(4.25, 2.9), aspect="equal", alt=ALT)
def helmet_section(c):
    ph.ground(c, -2.2, 2.2, 0.0)
    c.region(ring(LINER, A0, A1) + list(reversed(ring(PAD, A0, A1))), color="accent", k=0.6, edge="ink",
             width=0.5)
    c.region(ring(PAD, A0, A1) + list(reversed(ring(HEAD, A0, A1))), color="muted", k=0.8)
    c.path(ring(SHELL, A0, A1), color="ink", width=1.6)
    c.circle((0.0, CY), HEAD, color="ink", width=0.9, fill="white")
    c.text((0.0, CY), "head", pos="center")
    x, y = 1.2 * math.cos(math.radians(A1 - 8)), CY + 1.2 * math.sin(math.radians(A1 - 8))
    c.segment((x, y), (1.85, 1.0), color="ink", width=0.4)
    c.text((1.85, 1.0), "liner (foam)", pos="right")
    x, y = SHELL * math.cos(math.radians(160)), CY + SHELL * math.sin(math.radians(160))
    c.segment((x, y), (-1.8, 2.15), color="ink", width=0.4)
    c.text((-1.8, 2.15), "shell", pos="above")
    x, y = 1.03 * math.cos(math.radians(200)), CY + 1.03 * math.sin(math.radians(200))
    c.segment((x, y), (-1.9, 0.75), color="ink", width=0.4)
    c.text((-1.9, 0.75), "pad", pos="left")
    c.segment((0.35, 0.06), (1.75, 0.3), color="ink", width=0.4)
    c.text((1.75, 0.3), "crushed foam", pos="right")
    c.view(-2.6, 2.6, -0.5, 2.5)
