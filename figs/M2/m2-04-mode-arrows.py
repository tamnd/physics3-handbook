"""M2, Chapter 4, fig:cpl-mode-arrows. The two normal modes of mod:cpl-two-masses at one instant. Mode 1 (top): both
blocks displaced by the same distance to the right; the coupling spring keeps its length. Mode 2 (bottom): equal
displacements in opposite directions; the dot marks the centre of the coupling spring, which stays at rest. The
dotted lines are the places of equilibrium, and the arrows the displacements."""

from _m2_04 import blocks
from phb.figlib import FULL, figure

ALT = ("Two rows, each with two blocks between two walls, joined by three springs. Top row, mode 1: both blocks "
       "are moved the same distance to the right, and arrows above them point right; the middle spring has its "
       "length at rest. Bottom row, mode 2: block 1 is moved to the right and block 2 the same distance to the left, "
       "with arrows that point toward each other; a dot marks the middle of the middle spring, which stays fixed.")


@figure("m2-04-mode-arrows", size=(FULL, 2.9), alt=ALT)
def mode_arrows(c):
    c.view(0, 10.6, 0, 5.8)
    d = 0.5
    for y, (d1, d2), name in ((3.3, (d, d), "mode 1"), (0.3, (d, -d), "mode 2")):
        e1, e2 = blocks(c, 0.6, 10.0, y, d1, d2, w=0.8, h=0.6)
        top = y + 0.6 + 0.3
        for e, dd, lab in ((e1, d1, "x_1"), (e2, d2, "x_2")):
            c.arrow((e, top), (e + dd, top), color="ink", width=0.8)
            c.label((e + dd / 2, top), lab, pos="above")
        c.text((0.1, y + 2.25), name, pos="right")
    c.point(((0.6 + 10.0) / 2, 0.3 + 0.3), r=2.4, color="accent")
