"""F2, Chapter 1, fig:msr-kibble. The two modes of a Kibble balance, as a schematic in cross-section.

The magnet is a pot: an inner pole and an outer yoke, with a ring-shaped gap where the field B points radially
outward. The coil sits in the gap, drawn as its two cross-sections. (a) Weighing: the current I runs into the page
on the left and out on the right, and the force B L I on the coil points up and balances the weight m g of the mass
on the pan. (b) Moving: the pan is empty, the coil moves up at the speed v, and the voltage U = B L v appears across
its ends. The program checks the directions: F = I L x B is up for this current and field, and the emf of a coil moving
up in the same field drives a current the same way round, so that U I = m g v (the two modes give m = U I / (g v)).
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint

# the direction of the current on the right cross-section (out of the page, +z) and the field there (+x):
# the force on a current element is I dl x B = z x x = +y, up
assert np.allclose(np.cross((0, 0, 1), (1, 0, 0)), (0, 1, 0))
# moving up at v (+y) in B (+x): the force on a charge, v x B = y x x = -z, into the page on the right
assert np.allclose(np.cross((0, 1, 0), (1, 0, 0)), (0, 0, -1))

ALT = ("Two panels showing a cross-section of a magnet with an inner pole and an outer yoke, and a coil whose two "
       "sides sit in the gaps between them, where arrows labelled B point outward. A frame joins the coil to a pan "
       "above the magnet. (a) A mass sits on the pan; its weight m g is an arrow down. The coil carries the current I, "
       "into the page on one side and out on the other, and an arrow up on the coil is labelled B L I. (b) The pan is "
       "empty, an arrow up on the coil is labelled v, and the ends of the coil are joined to a voltmeter labelled U "
       "= B L v.")

GAP = 0.3                       # the centre of each gap, |x|


def magnet(c):
    grey = tint("muted", 0.75)
    c.polygon([(-0.15, 0.0), (0.15, 0.0), (0.15, 0.8), (-0.15, 0.8)], color="ink", width=style.VECTOR, fill=grey)
    for s in (-1, 1):
        c.polygon([(s * 0.45, 0.0), (s * 0.75, 0.0), (s * 0.75, 0.8), (s * 0.45, 0.8)], color="ink",
                  width=style.VECTOR, fill=grey)
    c.polygon([(-0.75, -0.2), (0.75, -0.2), (0.75, 0.0), (-0.75, 0.0)], color="ink", width=style.VECTOR, fill=grey)
    for s in (-1, 1):
        for y in (0.15, 0.32):
            c.arrow((s * 0.17, y), (s * 0.43, y), color="muted", width=style.CTRL)
    c.label((0.43, 0.15), "B", pos="right", color="mutedtext", gap=1.5)


def coil(c, mark):
    r = 0.07
    for s in (-1, 1):
        c.circle((s * GAP, 0.6), r, color="ink", width=style.VECTOR, fill="white")
        if not mark:
            continue
        if s < 0:          # into the page
            c.segment((s * GAP - 0.045, 0.555), (s * GAP + 0.045, 0.645), color="ink", width=style.AXIS)
            c.segment((s * GAP - 0.045, 0.645), (s * GAP + 0.045, 0.555), color="ink", width=style.AXIS)
        else:              # out of the page
            c.point((s * GAP, 0.6), color="ink", r=1.2)
    # the frame from the coil up to the pan
    c.path([(-GAP, 0.67), (-GAP, 1.05), (GAP, 1.05), (GAP, 0.67)], color="ink", width=style.VECTOR)
    c.segment((0, 1.05), (0, 1.4), color="ink", width=style.VECTOR)
    c.segment((-0.4, 1.4), (0.4, 1.4), color="ink", width=style.CURVE)


@figure("f2-01-kibble", size=(FULL, 2.4), panels=2, alt=ALT)
def kibble(a, b):
    magnet(a)
    coil(a, True)
    a.label((GAP + 0.07, 0.62), "I", pos="right", gap=1.5)
    a.polygon([(-0.22, 1.41), (0.22, 1.41), (0.22, 1.71), (-0.22, 1.71)], color="ink", width=style.VECTOR,
              fill=tint("accent", 0.8))
    a.label((0, 1.56), "m", pos="center")
    a.arrow((-0.5, 1.6), (-0.5, 1.2), color="accent", width=style.VECTOR, label="mg", pos="left")
    a.arrow((-0.95, 0.45), (-0.95, 0.85), color="accent", width=style.VECTOR, label="BLI", pos="left")
    a.segment((-0.95, 0.6), (-GAP - 0.08, 0.6), color="muted", width=style.CONSTR, dash="dotted")
    a.caption = "weighing"
    magnet(b)
    coil(b, False)
    b.arrow((-0.95, 0.45), (-0.95, 0.85), color="accent", width=style.VECTOR, label="v", pos="left")
    b.segment((-0.95, 0.6), (-GAP - 0.08, 0.6), color="muted", width=style.CONSTR, dash="dotted")
    b.path([(0.12, 1.05), (0.12, 1.25), (0.9, 1.25)], color="ink", width=style.AXIS)
    b.path([(0.22, 1.05), (0.22, 1.15), (1.03, 1.15), (1.03, 1.12)], color="ink", width=style.AXIS)
    b.circle((1.03, 1.25), 0.13, color="ink", width=style.VECTOR, fill="white")
    b.label((1.03, 1.25), r"\mathrm{V}", pos="center")
    b.label((1.16, 1.25), "U = BLv", pos="right", gap=2.0)
    b.caption = "moving"
