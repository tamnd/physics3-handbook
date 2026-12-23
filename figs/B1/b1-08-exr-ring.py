"""B1, Chapter 8, fig:srf-exr-ring, exr:srf-ring. A thin wire ring of radius R hangs flat from a balance by three
threads and is lifted from water, seen a little from above, not to scale. A film of water clings to the ring along
its inner and its outer edge, and as it is about to tear it pulls the ring down with the force F = 2 (2 pi R) gamma."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A ring of wire, seen a little from above as a flat ellipse, hangs on three threads that meet above it at "
       "a rod, which runs up to a box labelled balance. Under the ring the surface of the water, shaded, rises "
       "in a thin wall of water that clings to the ring along its inner and its outer edge; this is labelled "
       "film. An arrow from the ring points down, labelled F. A double arrow from the centre of the ring to its "
       "edge is labelled R.")

R, K, Y = 1.3, 0.28, 0.75          # the radius, the flattening, the height of the ring over the water
LIFT = 0.45                        # how far the film rises above the flat water near the ring


def ell(r, y, a):
    return (r * math.cos(a), y + K * r * math.sin(a))


@figure("b1-08-exr-ring", size=(3.4, 2.5), alt=ALT)
def exr_ring(c):
    c.region([(-2.4, -1.0), (2.4, -1.0), (2.4, 0.0), (-2.4, 0.0)], color="accent", k=0.85)
    c.segment((-2.4, 0.0), (-R - 0.45, 0.0), color="accent", width=0.8)
    c.segment((R + 0.45, 0.0), (2.4, 0.0), color="accent", width=0.8)
    for s in (-1, 1):
        # each side of the film leaves the flat water at a slant and turns up to meet the wire
        outer = [(s * (R + 0.02 + 0.43 * (1 - u) ** 3), Y * u) for u in [k / 40 for k in range(41)]]
        inner = [(s * (R - 0.02 - 0.43 * (1 - u) ** 3), Y * u) for u in [k / 40 for k in range(41)]]
        c.region(outer + inner[::-1], color="accent", k=0.7)
        c.curve(outer, color="accent", width=0.8)
        c.curve(inner, color="accent", width=0.8)
    c.path([ell(R, Y, 2 * math.pi * k / 120) for k in range(121)], color="ink", width=1.8)
    top = (0.0, Y + 1.9)
    for a in (math.radians(220), math.radians(270), math.radians(320)):
        c.segment(ell(R, Y, a), top, color="muted", width=0.6)
    c.segment(top, (0.0, Y + 2.3), color="ink", width=1.0)
    c.rounded_rect(-0.45, Y + 2.3, 0.45, Y + 2.65, 0.08, color="ink", width=0.8, fill="white")
    c.text((0.45, Y + 2.47), "balance", pos="right")
    fx = R - 0.12                  # the pull starts on the front of the ring, just inside its right end
    c.arrow((fx, Y - K * math.sqrt(R * R - fx * fx)), (fx, Y - 0.9), color="accent", width=1.3)
    c.label((fx, Y - 0.9), "F", pos="right")
    ph.dimension(c, (0.0, Y), (R, Y), None)
    c.label((R * 0.45, Y), "R", pos="below")
    c.text((-R - 0.35, 0.4), "film", pos="left")
    c.text((0.0, -0.55), "water", pos="center")
    c.view(-2.5, 2.5, -1.05, Y + 2.75)
