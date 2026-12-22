"""B1, Chapter 2, fig:jmp-exr-arch, for exr:jmp-arch-trunk. A body of length 1.8 m bent into a circular arc with the
half angle alpha = 1.0 rad, as in eq:jmp-arc-gap. The middle half of the arc, |theta| < alpha/2, is the trunk and is
drawn thick; in the exercise it carries 2/3 of the mass. The two marks are the centre of mass of a uniform arc and of
the arc with the heavy trunk. The asserts check the two gaps below the top that the solution prints."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

ELL, ALPHA, TRUNK = 1.8, 1.0, 2 / 3
R = ELL / (2 * ALPHA)
MID = math.sin(ALPHA / 2) / (ALPHA / 2)                         # y/R of the centre of mass of the middle half
OUT = (math.sin(ALPHA) - math.sin(ALPHA / 2)) / (ALPHA / 2)     # y/R of the centre of mass of the two outer quarters
D_UNI = R * (1 - math.sin(ALPHA) / ALPHA)
D_TRUNK = R * (1 - (TRUNK * MID + (1 - TRUNK) * OUT))
assert abs((MID + OUT) / 2 - math.sin(ALPHA) / ALPHA) < 1e-12
assert abs(MID - 0.9589) < 5e-5 and abs(OUT - 0.7241) < 5e-5
assert abs(D_UNI - 0.143) < 5e-4 and abs(D_TRUNK - 0.107) < 5e-4


def arc(a0, a1, n=40):
    return [(R * math.sin(a0 + (a1 - a0) * k / n), R * math.cos(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]


ALT = ("A drawing of a body bent into an arc of a circle, seen from the side, with its top in the middle. The middle "
       "half of the arc is drawn thick and marked trunk; the two outer quarters are thin. A dashed level line passes "
       "through the top of the arc. Two small dots lie on the line of symmetry a little below the top, close "
       "together. A dotted line runs from the upper dot to the right, where a dimension from the top line marks delta "
       "trunk; a dotted line runs from the lower dot to the left, where a dimension marks delta uniform.")


@figure("b1-02-exr-arch", size=(3.4, 1.4), alt=ALT)
def arch(c):
    c.curve(arc(-ALPHA, -ALPHA / 2), color="series1", width=1.4)
    c.curve(arc(ALPHA / 2, ALPHA), color="series1", width=1.4)
    c.curve(arc(-ALPHA / 2, ALPHA / 2), color="series1", width=3.6)
    c.text((0, R), "trunk", pos="above")
    c.segment((-1.05, R), (1.05, R), color="muted", dash="dashed")
    for d, x, name in ((D_UNI, -1.0, "uniform"), (D_TRUNK, 1.0, "trunk")):
        c.segment((0, R - d), (x, R - d), color="muted", dash="dotted")
        c.point((0, R - d), color="ink", r=1.3)
        ph.dimension(c, (x, R), (x, R - d), f"\\delta_\\mathrm{{{name}}}")
