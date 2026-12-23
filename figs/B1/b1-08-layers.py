"""B1, Chapter 8, fig:srf-layers, Section 4 (layers that slide). A liquid in the gap d between a plate at rest
(below) and a plate pulled sideways at the speed v with the force F (above), as for eq:srf-viscosity. The arrows
at four heights in the liquid show its speed, growing evenly from zero at the lower plate to v at the upper plate;
the dashed line joins their tips. The drawing is a sketch, in units of the gap."""

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A layer of shaded liquid lies between two plates. The lower plate is labelled at rest. The upper plate is "
       "pulled to the right by an arrow labelled F, and an arrow above it labelled v shows its speed. In the "
       "liquid, four arrows start from a vertical line on the left and point to the right; they grow longer from "
       "the bottom to the top, and a dashed line through their tips runs from the foot of the vertical line to "
       "the upper plate. A double arrow at the left marks the gap d between the plates.")

X0, L = -1.4, 2.0          # the line the arrows start from, and the length of the speed v


@figure("b1-08-layers", size=(3.4, 1.7), alt=ALT)
def layers(c):
    c.region([(-2.0, 0), (2.0, 0), (2.0, 1.0), (-2.0, 1.0)], color="accent", k=0.8)
    c.polygon([(-2.2, -0.2), (2.2, -0.2), (2.2, 0), (-2.2, 0)], fill="light", color="ink", width=0.8)
    c.polygon([(-1.6, 1.0), (1.6, 1.0), (1.6, 1.2), (-1.6, 1.2)], fill="light", color="ink", width=0.8)
    c.text((0, -0.2), "at rest", pos="below")
    c.segment((X0, 0), (X0, 1.0), color="muted", width=0.5)
    for y in (0.2, 0.4, 0.6, 0.8):
        c.arrow((X0, y), (X0 + L * y, y), color="accent", width=1.0)
    c.segment((X0, 0), (X0 + L, 1.0), color="ink", width=0.6, dash="dashed")
    c.arrow((X0, 1.5), (X0 + L, 1.5), color="ink", width=1.0)
    c.label((X0 + L, 1.5), "v", pos="right")
    c.arrow((1.6, 1.1), (2.6, 1.1), color="ink", width=1.4)
    c.label((2.6, 1.1), "F", pos="right")
    ph.dimension(c, (-2.35, 0), (-2.35, 1.0), "d")
    c.view(-2.9, 3.0, -0.6, 1.7)
