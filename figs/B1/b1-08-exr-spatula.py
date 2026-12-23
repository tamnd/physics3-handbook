"""B1, Chapter 8, fig:srf-exr-spatula, exr:srf-honey-plate. A flat spatula with a face of area A slides at the
speed v over a layer of honey of thickness d spread on a slice of bread, as in eq:srf-viscosity. The arrows in the
honey show its speed, from zero at the bread to v at the spatula. Not to scale: the honey is drawn far thicker than
1.0 mm."""

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A slice of bread seen from the side, with a shaded layer of honey on top. A flat spatula lies on the honey, "
       "with its handle rising to the upper left; its face is labelled area A, and an arrow labelled v points to "
       "the right from it. In the honey, three arrows start from a vertical line and point to the right, growing "
       "longer from the bread up to the spatula. A double arrow at the right marks the thickness d of the honey.")

X0, L = -0.9, 1.6          # the line the arrows start from, and the length of the speed v


@figure("b1-08-exr-spatula", size=(3.4, 1.8), alt=ALT)
def exr_spatula(c):
    c.polygon([(-2.4, -0.7), (2.4, -0.7), (2.4, 0), (-2.4, 0)], fill="light", color="ink", width=0.8)
    c.text((0, -0.35), "bread", pos="center")
    c.region([(-2.2, 0), (2.2, 0), (2.2, 0.8), (-2.2, 0.8)], color="accent", k=0.8)
    c.segment((-2.2, 0.8), (2.2, 0.8), color="accent", width=0.6)
    c.polygon([(-1.3, 0.8), (1.3, 0.8), (1.3, 0.95), (-1.3, 0.95)], fill="white", color="ink", width=1.0)
    c.polygon([(-1.3, 0.95), (-1.15, 0.95), (-2.15, 1.75), (-2.3, 1.75)], fill="white", color="ink", width=1.0)
    c.text((0.0, 0.95), "area $A$", pos="above")
    c.segment((X0, 0), (X0, 0.8), color="muted", width=0.5)
    for y in (0.2, 0.4, 0.6):
        c.arrow((X0, y), (X0 + L * y / 0.8, y), color="accent", width=1.0)
    c.arrow((1.3, 0.875), (2.1, 0.875), color="ink", width=1.3)
    c.label((2.1, 0.875), "v", pos="right")
    ph.dimension(c, (2.55, 0), (2.55, 0.8), "d", ext=False)
    c.view(-2.6, 3.0, -0.75, 1.85)
