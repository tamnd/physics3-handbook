"""B1, Chapter 8, fig:srf-molecules, Section 1 (molecules at the surface). Molecules of water as circles in staggered
rows under a flat surface, not to scale. A molecule inside is pulled by its neighbours on all sides, and the
pulls cancel. A molecule at the surface has no neighbours above it, and the sum of its pulls points into the
liquid."""

import math

from phb.figlib import figure

ALT = ("Water seen from the side, with air above it. Molecules are drawn as small circles in staggered rows, and "
       "the top row lies along the surface. One molecule well inside the water has six short arrows pointing out to its "
       "six neighbours on all sides; it is labelled inside. One molecule in the top row has arrows to its neighbours "
       "at the sides and below it only, and a longer arrow from it points down into the water, labelled net pull. "
       "It is labelled at the surface.")

NX, NY, S, R = 9, 4, 0.6, 0.12
DY = S * math.sqrt(3) / 2
TOPY = (NY - 1) * DY
IN = (1, 1)          # (column, row) of the molecule inside, row 0 at the bottom
SURF = (5, NY - 1)   # the molecule at the surface
SIX = [0, 60, 120, 180, 240, 300]


def xy(i, j):
    return (i * S + (S / 2 if j % 2 else 0.0), j * DY)


def pulls(c, i, j, angles):
    x, y = xy(i, j)
    for a in angles:
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        c.arrow((x + (R + 0.02) * u[0], y + (R + 0.02) * u[1]), (x + 0.4 * u[0], y + 0.4 * u[1]), color="ink",
                width=0.7)


@figure("b1-08-molecules", size=(3.4, 2.2), alt=ALT)
def molecules(c):
    x1 = (NX - 1) * S + S / 2 + 0.3
    c.region([(-0.3, -0.5), (x1, -0.5), (x1, TOPY + R), (-0.3, TOPY + R)], color="accent", k=0.85)
    c.segment((-0.3, TOPY + R), (x1, TOPY + R), color="accent", width=0.8)
    for j in range(NY):
        for i in range(NX):
            c.circle(xy(i, j), R, color="ink", width=0.6, fill="accent" if (i, j) in (IN, SURF) else "white")
    pulls(c, *IN, SIX)
    pulls(c, *SURF, [0, 180, 240, 300])
    sx, sy = xy(*SURF)
    c.arrow((sx, sy - R - 0.02), (sx, sy - 1.62 * DY), color="accent", width=1.4)
    c.text((sx + 0.08, 1.5 * DY), "net pull", pos="right", halo=True)
    ix, iy = xy(*IN)
    c.text((ix + 0.32, 0.5 * DY), "inside", pos="right", halo=True)
    c.text((sx, sy + 0.2), "at the surface", pos="above")
    c.text((0.9, TOPY + 0.55), "air", pos="center")
    c.text((x1 - 0.1, -0.5 + 0.06), "water", pos="above left", halo=True)
    c.view(-0.35, x1 + 0.05, -0.55, TOPY + 0.85)
