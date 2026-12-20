"""E1, Chapter 1, fig:chg-contact. Charging by contact, in three steps.

A negative rod comes near a neutral metal sphere on an insulating stand, touches it, and leaves. The signs are counted
so that the total charge stays the same: four extra electrons on the rod at the start, two on the rod and two on the
sphere at the contact and after it. After the rod leaves, the two electrons spread over the surface of the sphere.
"""

import math

from _e1_01 import NEG, rod, sign, sphere

from phb.figlib import FULL, figure, style

R = 0.8
ROD0, ROD1 = 4, 2      # the minus signs on the rod before and after the contact
SPH = ROD0 - ROD1      # the minus signs that move to the sphere
assert ROD1 + SPH == ROD0 and SPH > 0


def stage(c, x0, n_rod, sph=()):
    sphere(c, (0, 0), R, stand=0.9)
    c.path([(-3.3, R + 0.4), (R + 0.05, -R - 0.9)], color=None)   # the same frame in each panel
    rod(c, x0 - 1.7, -0.19, x0, 0.19, -1, n=n_rod)
    for p in sph:
        sign(c, p, -1)


def ring(n, r):
    return [(r * math.cos(math.radians(90 + 360 * k / n)), r * math.sin(math.radians(90 + 360 * k / n)))
            for k in range(n)]


ALT = ("Three panels. A negative rod approaches a neutral metal sphere on an insulating stand. The rod touches the "
       "sphere, and some electrons move from the rod to the sphere. The rod leaves, and the sphere keeps negative "
       "charge spread over its surface.")


@figure("e1-01-contact", size=(FULL, 1.55), panels=3, alt=ALT)
def contact(a, b, c):
    stage(a, -1.25, ROD0)
    a.text((0, R + 0.1), "neutral", pos="above", size="footnotesize")
    a.caption = "rod near"
    stage(b, -R, ROD1, [(-0.45, 0.2), (-0.45, -0.2)])
    b.arrow((-R - 0.35, 0.5), (-R + 0.35, 0.5), color=NEG, width=style.VECTOR)
    b.label((-R, 0.5), "e^-", pos="above", color=NEG, size="footnotesize")
    b.caption = "contact"
    stage(c, -1.6, ROD1, ring(SPH, 0.75 * R))
    c.caption = "rod taken away"
