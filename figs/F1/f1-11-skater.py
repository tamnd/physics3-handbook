"""F1, Chapter 11, fig:phe-skater. A cut across one leg of a pond skater on water. The leg presses a dent into the
surface; on each side the surface leaves the leg at an angle and pulls along itself with gamma per length of the leg.
The upward parts of the two pulls carry the weight on the leg. The shape of the dent is drawn by hand.
"""

import math

from phb.figlib import WIDE, figure, style, tint

X0, YS = 2.1, 1.25                     # the middle of the leg across, and the level of the flat surface far away
R = 0.16                               # the radius of the leg
PHI = math.radians(40)                 # the angle of the surface to the horizontal where it leaves the leg
YC = YS - 0.42                         # the centre of the leg
L = 0.35                               # the length over which the dent dies away


def side(sign: float):
    """The surface on one side, from the leg out to the flat water: a curve that leaves the leg at the angle PHI."""
    xc = X0 + sign * R * math.sin(PHI)
    yc = YC + R * math.cos(PHI)
    d = YS - yc
    k = math.tan(PHI) / d                            # the slope at the leg fixes the length of the decay
    pts = []
    for i in range(41):
        s = 2.0 * i / 40 / k
        pts.append((xc + sign * s, YS - d * math.exp(-k * s)))
    pts.append((X0 + sign * 1.8, YS))
    return (xc, yc), pts


ALT = ("A cut across a leg of a pond skater, drawn as a small dark disc, that lies in a dent in the surface of light "
       "blue water, marked water, with air above, marked air, and the disc marked leg. On each side of the leg the "
       "surface rises from the leg to the flat level. Two arrows in the accent, marked gamma, point from the edges of "
       "the leg up and out along the surface. Dashed arrows show their upward parts. A black arrow from the leg "
       "points down, marked weight on the leg.")


@figure("f1-11-skater", size=(WIDE, 2.3), alt=ALT)
def skater(c):
    (pl, left), (pr, right) = side(-1), side(1)
    surface = list(reversed(left)) + [pl]
    arc = [(X0 + R * math.sin(t), YC - R * math.cos(t))
           for t in [-(math.pi - PHI) + (2 * (math.pi - PHI)) * i / 40 for i in range(41)]]
    surface += arc + [pr] + right
    water = surface + [(surface[-1][0], 0.2), (surface[0][0], 0.2)]
    c.polygon(water, fill=tint("series1", 0.78), color=None)
    c.path(surface, color="series1", width=1.0)
    c.circle((X0, YC), R, fill=tint("ink", 0.35), color="ink", width=0.8)
    c.text((X0, YC), "leg", pos="center", color="white")
    c.text((0.5, 0.45), "water", pos="right")
    c.text((0.5, YS + 0.45), "air", pos="right")
    n = 0.62
    for p, sign in ((pl, -1), (pr, 1)):
        q = (p[0] + sign * n * math.cos(PHI), p[1] + n * math.sin(PHI))
        c.arrow(p, q, color="accent", width=1.2)
        c.label(q, r"\gamma", pos="above left" if sign < 0 else "above right", color="accent")
        c.arrow(p, (p[0], q[1]), color="accent", width=style.CTRL, dash="dashed")
    c.arrow((X0, YC), (X0, YC - 0.55), color="ink", width=1.2)
    c.text((X0 + 0.06, YC - 0.5), "weight on the leg", pos="right")
