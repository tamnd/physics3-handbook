"""E1, Chapter 9, fig:mmt-loop-bar. The field lines of B in a plane through the axis, computed from the vector
potential (_e1_09.psi_loop, psi_cyl). (a) A circular current loop of radius a, cut by the plane: the current comes
out of the page on the left and goes in on the right, so B points up through the loop. (b) A bar magnet of radius a
and length 4a, magnetized upward: a sheet of bound current on its side. The lines are the curves rho A_phi = const;
the levels are chosen so that the lines cross the middle plane at even steps inside the loop or the magnet. Far
away both patterns are the field of a dipole; near the source they differ. Inside the magnet B points from S to
N, and the lines close through the magnet. The lines of (a) and (b) leave through the top in the same pattern (the
check compares psi of each with the dipole psi at r = 8a, within 3 percent for the loop and 5 percent for the
magnet, whose moment is set equal)."""

import numpy as np
from _e1_09 import b_heads, clip_box, into, magnet, outof, psi_cyl, psi_dipole, psi_lines, psi_loop

from phb.figlib import FULL, figure, style

BOX = (-2.6, 2.6, -2.9, 2.9)
H = 4.0 * 0.5        # the magnet: radius 0.5, length 2.0 in units where the loop has a = 1
RM = 0.5


def loop(r, z):
    return psi_loop(r, z, 1.0)


def bar(r, z):
    return psi_cyl(r, z, RM, H, n=40)


# the far fields: compare at r = 8 with the dipole of the same moment (the bar has m = M pi a^2 h, so scale)
for ang in (0.4, 1.0, 1.4):
    rr, zz = 8 * np.sin(ang), 8 * np.cos(ang)
    assert abs(loop(rr, zz) / psi_dipole(rr, zz, 1.0) - 1) < 0.03
    dip_bar = (RM**2 * H) / 4 * rr**2 / 8.0**3
    assert abs(bar(rr, zz) / dip_bar - 1) < 0.05

ALT = ("Field lines in a plane through the axis, drawn in the accent colour. (a) A current loop cut by the plane: "
       "a dot in a circle on the left and a cross in a circle on the right. The lines circle each wire, pass up "
       "through the loop and spread out around it. (b) A bar magnet, north end up. The lines go up inside the "
       "magnet, leave through the north end, curve round outside and enter again at the south end. Far from both "
       "sources the two patterns look alike.")


def levels(psi, radius, n):
    return [float(psi(radius * (i + 0.5) / n, 0.0)) for i in range(n)]


@figure("e1-09-loop-bar", size=(FULL, 2.9), panels=2, alt=ALT)
def loopbar(a, b):
    for c, psi, levs, title in ((a, loop, levels(loop, 1.0, 6), "a current loop"),
                                (b, bar, levels(bar, RM, 5), "a bar magnet")):
        c.view(*BOX)
        if psi is bar:
            magnet(c, -RM, -H / 2, RM, H / 2, north_up=True, labels=False, layer=1, k=0.75)
            c.label((RM + 0.05, H / 2 - 0.25), "N", pos="right", math=False)
            c.label((RM + 0.05, -H / 2 + 0.25), "S", pos="right", math=False)
        for pts in psi_lines(psi, levs, (0, BOX[1] + 0.2), (BOX[2] - 0.2, BOX[3] + 0.2), n=(130, 170)):
            for piece in clip_box(pts, BOX):
                c.path(piece, color="accent", width=style.VECTOR)
            b_heads(c, pts, psi, fracs=(0.25, 0.75), box=BOX)
        if psi is loop:
            outof(a, (-1.0, 0.0), r=0.12)
            into(a, (1.0, 0.0), r=0.12)
            a.label((1.0, 0.0), "I", pos="below right", gap=6)
        c.caption = title
