"""M1, Chapter 4, fig:amontons-1699. A schematic of the kind of test that showed friction does not depend on the area.

This is a schematic, not a drawing of the apparatus of Amontons: his Memoire of 1699 to the Academie royale des
sciences reports the result, and the figure shows only the idea of the test. One block lies on a level board, first on
its large face and then on its narrow face. A string over a pulley at the end of the board carries a hanging weight.
The weight that just starts the block sliding is the same in both cases, so the friction does not depend on the
apparent area of contact.
"""

from _m1_04 import BODY, FRICTION, TENSION, WEIGHT, block, force, ground, pulley

from phb.figlib import FULL, figure, style, tint

ALT = ("A schematic in two panels. In each, a level board with a pulley at its right end; a block on the board is tied "
       "to a string that runs over the pulley to a hanging weight. On the left the block lies on its large face, on "
       "the right on its narrow face. The hanging weights are the same, and the friction arrows on the two blocks are "
       "the same length.")

R = 0.22


def _setup(c, w, h, tag):
    top = 0.12
    ground(c, -2.2, 1.0, 0)
    c.polygon([(-2.2, 0.0), (1.0, 0.0), (1.0, top), (-2.2, top)], fill=tint("ink", 0.9), color="ink",
              width=style.VECTOR)
    x = -1.0
    y = top + h / 2                       # the string leaves the block at its middle height, level
    centre = (1.0 + R, y - R)             # the pulley sits on a short post at the end of the board
    c.segment((1.0, top), (1.0 + R, top), color="ink", width=style.CTRL)
    c.segment((1.0 + R, top), centre, color="ink", width=style.CTRL)
    pulley(c, centre, R)
    block(c, (x, y), w, h, fill=BODY)
    c.segment((x + w / 2, y), (1.0 + R, y), color="ink", width=style.VECTOR)
    hang = 1.0 + 2 * R
    c.segment((hang, y - R), (hang, -1.0), color="ink", width=style.VECTOR)
    c.polygon([(hang - 0.22, -1.0), (hang + 0.22, -1.0), (hang + 0.22, -1.4), (hang - 0.22, -1.4)],
              fill=tint(WEIGHT, 0.8), color="ink", width=style.VECTOR)
    force(c, (x + w / 2, y), (0.55, 0), "\\mathbf{F}_T", color=TENSION, pos="above")
    force(c, (x - w / 2, top), (-0.55, 0), "\\mathbf{F}_f", color=FRICTION, pos="above", at=0.5)
    c.text((-0.6, -0.75), tag, pos="center", size="footnotesize")


@figure("m1-04-amontons-1699", size=(FULL, 2.2), panels=2, alt=ALT)
def amontons(a, b):
    _setup(a, 1.2, 0.35, "large face")
    _setup(b, 0.35, 1.2, "narrow face")
