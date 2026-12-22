"""Q1, Chapter 5, fig:xry-laue. The arrangement of Friedrich, Knipping and Laue (1912), a scheme not to scale: a
narrow beam from the tube through two holes in lead, a crystal, and a photographic plate; on the right a front view of
the plate with the kind of pattern of fourfold symmetry that a cubic crystal gives with its cube axis along the beam."""

import math

from phb.figlib import FULL, figure, style

ALT = ("A scheme in a horizontal line. On the left a box labelled X-ray tube sends a beam to the right through two "
       "small holes in two blocks labelled lead. The beam passes through a small block labelled crystal and goes on "
       "to a flat plate on the right, labelled photographic plate. Several thin lines leave the crystal at small "
       "angles to the beam and end on the plate. On the right of the scheme, a front view of the plate shows a large "
       "central dot labelled direct beam and smaller dots around it in a pattern with fourfold symmetry.")

XC, XP = 3.2, 5.0          # the crystal and the plate
FX, FR = 7.3, 1.0          # the centre and the half side of the front view
# the spots of the front view in one eighth of the plane, (radius, angle in degrees), repeated by the symmetry;
# none on the axes, where the line to the label of the direct beam goes
SPOTS = ((0.4, 45), (0.55, 22), (0.78, 45), (0.8, 30), (0.88, 17))


def spots():
    out = set()
    for r, a in SPOTS:
        for k in range(4):
            for s in (1, -1):
                t = math.radians(90 * k + s * a)
                out.add((round(r * math.cos(t), 4), round(r * math.sin(t), 4)))
    return sorted(out)


@figure("q1-05-laue", size=(FULL, 1.9), alt=ALT)
def laue(c):
    c.rounded_rect(-0.6, -0.4, 0.6, 0.4, 0.1, color="ink", width=style.VECTOR)
    c.text((0.0, -0.4), "X-ray tube", pos="below", gap=4)
    for x in (1.3, 2.1):
        for y0, y1 in ((0.06, 0.5), (-0.5, -0.06)):
            c.region([(x, y0), (x + 0.3, y0), (x + 0.3, y1), (x, y1)], color="ink", k=0.55)
    c.text((1.85, 0.5), "lead", pos="above", gap=3)
    c.segment((0.6, 0.0), (XP, 0.0), color="accent", width=style.VECTOR)
    c.polygon([(XC - 0.12, -0.2), (XC + 0.12, -0.2), (XC + 0.12, 0.2), (XC - 0.12, 0.2)], color="ink",
              width=style.VECTOR, fill="white")
    c.text((XC, -0.2), "crystal", pos="below", gap=4)
    for t in (-0.55, -0.3, 0.3, 0.55, 0.8, -0.8):
        c.segment((XC, 0.0), (XP, t), color="accent", width=style.CTRL)
    c.segment((XP, -1.0), (XP, 1.0), color="ink", width=1.6)
    c.text((XP, -1.0), "photographic plate", pos="below", gap=3)
    c.polygon([(FX - FR, -FR), (FX + FR, -FR), (FX + FR, FR), (FX - FR, FR)], color="ink", width=style.VECTOR)
    c.point((FX, 0.0), color="ink", r=3.2)
    for x, y in spots():
        c.point((FX + x, y), color="ink", r=1.4)
    c.helper((FX, -0.1), (FX, -FR))
    c.text((FX, -FR), "direct beam", pos="below", gap=3)
