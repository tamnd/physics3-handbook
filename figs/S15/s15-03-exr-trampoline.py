"""S15, Chapter 3, fig:kpe-exr-trampoline (exr:kpe-trampoline). Duc on a trampoline, one unit of the drawing for each
metre (TR_* of _s15_03c.py). Left, "start": the bed flat on its frame 1.0 m above the ground, and Duc at rest with his
feet 1.5 m above it. Right, "lowest point": the bed pressed down 0.50 m in a V, with his feet at its lowest point; a
dashed grey line keeps the level of the flat bed. No levels of zero and no bars (the reader draws those).
"""

from _s15_03a import person
from _s15_03c import TR_H, TR_X

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (TR_H, TR_X) == (1.5, 0.50)

ALT = ("Two views of a trampoline whose bed is 1.0 m above the ground. Left, headed start: the bed is flat, and a "
       "person with his arms out is at rest in the air, his feet 1.5 m above the bed. Right, headed lowest point: the "
       "bed is pressed down into a V, 0.50 m below a dashed line at the level of the flat bed, and the person stands "
       "at its lowest point.")

BED, HALF, PH = 1.0, 1.2, 1.7    # the height of the flat bed, half its width, the height of Duc


def frame(c, x):
    for s in (-1, 1):
        c.path([(x + s * HALF, 0.0), (x + s * HALF, BED)], color="ink", width=style.VECTOR)


@figure("s15-03-exr-trampoline", size=(4.4, 3.0), alt=ALT)
def trampoline(c):
    xa, xb = 0.0, 3.8
    ph.ground(c, xa - HALF - 0.5, xb + HALF + 1.1, 0.0)
    frame(c, xa)
    frame(c, xb)
    c.path([(xa - HALF, BED), (xa + HALF, BED)], color="ink", width=2.0)
    person(c, (xa, BED + TR_H), PH, arm=35.0, back=145.0, stride=0.05)
    ph.dimension(c, (xa + HALF + 0.25, BED), (xa + HALF + 0.25, BED + TR_H), r"1.5\,\mathrm{m}", offset=0.0)
    c.path([(xa + 0.2, BED + TR_H), (xa + HALF + 0.4, BED + TR_H)], color="muted", width=style.CONSTR,
           dash="dashed")
    low = BED - TR_X
    c.path([(xb - HALF, BED), (xb, low), (xb + HALF, BED)], color="ink", width=2.0)
    c.path([(xb - HALF, BED), (xb + HALF + 0.6, BED)], color="muted", width=style.CONSTR, dash="dashed")
    person(c, (xb, low), PH, arm=35.0, back=145.0, stride=0.05)
    c.path([(xb + 0.2, low), (xb + HALF + 0.6, low)], color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(c, (xb + HALF + 0.45, BED), (xb + HALF + 0.45, low), r"0.50\,\mathrm{m}")
    c.text((xa, -0.3), "start", pos="below")
    c.text((xb, -0.3), "lowest point", pos="below")
