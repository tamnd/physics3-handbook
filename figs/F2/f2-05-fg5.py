"""F2, Chapter 5, fig:bdg-fg5. A schematic of an FG5 absolute gravimeter, not to scale, drawn as a Michelson
interferometer. At the top, a vacuum chamber in which a corner cube falls freely. Below it, a laser beam meets a beam
splitter: one part goes up to the falling corner cube and back, the other goes across to a second corner cube held
still on a long soft spring. The two returning beams meet at the splitter and go down to a detector, which counts
the fringes; a rubidium clock, wired to the detector, times them. The beams are drawn in the accent colour. (In the
real instrument the reference cube sits under the splitter in the same arm; the schematic keeps the two arms apart.)
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("A schematic. At the top a tall rounded box labelled vacuum chamber holds a triangle labelled, by a thin leader "
       "line, falling corner cube, with a small downward arrow. At the lower left a box labelled laser sends a beam to the right into a "
       "small square labelled beam splitter. From the splitter a pair of beam lines goes up into the chamber to the "
       "falling cube, and another pair goes right to a triangle hanging from a long spring under a hatched support, "
       "labelled reference corner cube on a soft spring. Below the splitter a beam goes down to a box labelled "
       "detector, which is wired to a box on its right labelled rubidium clock.")

BEAM = dict(color="accent", width=style.VECTOR)
SX, SY = 3.0, 2.0          # beam splitter
G = 0.09                   # half the spacing of the outgoing and returning beams


def box(c, x0, y0, x1, y1, words):
    c.rounded_rect(x0, y0, x1, y1, 0.08, color="ink", width=style.CTRL, fill="white")
    c.text(((x0 + x1) / 2, (y0 + y1) / 2), words)


@figure("f2-05-fg5", size=(4.75, 3.3), alt=ALT)
def fg5(c):
    # vacuum chamber and the falling corner cube (open face down)
    c.rounded_rect(1.9, 5.0, 4.1, 9.0, 0.2, color="ink", width=style.CTRL, fill="light")
    c.text((4.1, 8.5), "vacuum chamber", pos="right", gap=4)
    c.polygon([(2.55, 7.0), (3.45, 7.0), (3.0, 7.55)], color="ink", width=style.CTRL, fill="white")
    c.segment((3.3, 7.25), (4.25, 7.25), color="muted", width=style.CONSTR)
    c.text((4.25, 7.25), "falling corner cube", pos="right", gap=3)
    c.arrow((2.3, 7.7), (2.3, 6.9), color="ink", width=style.VECTOR)
    # laser to splitter
    box(c, -0.6, SY - 0.3, 1.2, SY + 0.3, "laser")
    c.arrow((1.2, SY), (SX - 0.16, SY), **BEAM)
    c.polygon([(SX - 0.16, SY - 0.16), (SX + 0.16, SY - 0.16), (SX + 0.16, SY + 0.16), (SX - 0.16, SY + 0.16)],
              color="ink", width=style.CTRL, fill="white")
    c.segment((SX - 0.16, SY - 0.16), (SX + 0.16, SY + 0.16), color="ink", width=style.CTRL)
    c.text((SX - 0.16, SY + 0.16), "beam splitter", pos="above left", gap=2)
    # test arm: up to the falling cube and back
    c.arrow((SX - G, SY + 0.16), (SX - G, 7.0), **BEAM)
    c.arrow((SX + G, 7.0), (SX + G, SY + 0.16), **BEAM)
    # reference arm: across to the cube on the spring and back
    rx = 6.3
    c.arrow((SX + 0.16, SY + G), (rx, SY + G), **BEAM)
    c.arrow((rx, SY - G), (SX + 0.16, SY - G), **BEAM)
    c.polygon([(rx, SY - 0.45), (rx, SY + 0.45), (rx + 0.55, SY)], color="ink", width=style.CTRL, fill="white")
    ph.ceiling(c, rx - 0.3, rx + 0.85, 5.0)
    ph.spring(c, (rx + 0.27, 5.0), (rx + 0.27, SY + 0.32), coils=9, width=0.2)
    c.text((rx + 0.6, 3.7), "reference corner cube", pos="right", gap=4)
    c.text((rx + 0.6, 3.25), "on a soft spring", pos="right", gap=4)
    # recombined beams down to the detector; the clock times the fringes
    c.arrow((SX, SY - 0.16), (SX, 0.75), **BEAM)
    box(c, 2.2, 0.15, 3.8, 0.75, "detector")
    box(c, 5.2, 0.15, 7.6, 0.75, "rubidium clock")
    c.segment((3.8, 0.45), (5.2, 0.45), color="ink", width=style.CTRL)
