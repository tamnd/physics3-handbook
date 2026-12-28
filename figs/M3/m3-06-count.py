"""M3, Chapter 6, fig:sml-count. The nine ways a molecule of CO2 can move, three for each atom, drawn on the line
of the molecule in the plane of the page; a circle with a dot is a step toward the reader and a circle with a cross a
step away. Top row: the three moves (along the line, across it in the page, out of the page). Middle row: the two
turns about axes across the molecule (in the page, the O atoms step up and down; about the upright axis, they step
toward and away from the reader), and, in grey, the turn about the molecule's own axis, which moves no atom. Bottom
row: the four vibrations, the symmetric stretch (-1, 0, 1), the antisymmetric stretch (1, -2 mO/mC, 1), and the two
bends with the same shape across the line, one in the page and one out of it."""

import numpy as np

import _m3_06 as k
from phb.figlib import FULL, figure, style

COLS = (0.0, 3.8, 7.6, 11.4)
ROWS = (0.0, -2.5, -5.0)
MODE_A = (1.0, -2 * k.MO / k.MC, 1.0)
ALT = ("Nine small drawings of a straight molecule O, C, O in three rows, with arrows for the steps of the atoms. Top "
       "row, three moves: all three atoms step right; all step up; all step out of the page. Middle row, two turns: "
       "the left oxygen steps down and the right one up; the left oxygen steps into the page and the right one out of "
       "it. A third, grey drawing shows a turn about the line of the molecule itself, which moves no atom. Bottom row, "
       "four vibrations: the oxygen atoms step outwards; the oxygen atoms step right and the carbon further left; the "
       "oxygen atoms step up and the carbon further down; the oxygen atoms step out of the page and the carbon into "
       "it.")


def dots(c, at, signs):
    for x, s in zip(k.XS, signs):
        if s:
            k.out_of_page(c, (at[0] + x, at[1] + 0.45), toward=s > 0)


@figure("m3-06-count", size=(FULL, 3.1), alt=ALT)
def count(c):
    r0, r1, r2 = ROWS
    c.text((-1.6, r0 + 0.95), "three moves", pos="right")
    k.molecule(c, at=(COLS[0], r0), shift=(1, 1, 1))
    k.molecule(c, at=(COLS[1], r0), shift=(1, 1, 1), across=True)
    k.molecule(c, at=(COLS[2], r0))
    dots(c, (COLS[2], r0), (1, 1, 1))
    c.text((-1.6, r1 + 0.95), "two turns, and a turn about the axis that moves no atom", pos="right")
    k.molecule(c, at=(COLS[0], r1), shift=(-1, 0, 1), across=True)
    k.molecule(c, at=(COLS[1], r1))
    dots(c, (COLS[1], r1), (-1, 0, 1))
    for x0, x1 in ((-1.9, -1.2 - k.RAD[0]), (1.2 + k.RAD[2], 2.2)):
        c.segment((COLS[2] + x0, r1), (COLS[2] + x1, r1), color="muted", width=style.CTRL, dash="dashed")
    k.molecule(c, at=(COLS[2], r1), fill="light", k=0.5, edge="muted")
    t = np.radians(np.linspace(110, 400, 40))
    c.path(np.stack([COLS[2] + 1.95 + 0.1 * np.cos(t), r1 + 0.32 * np.sin(t)], axis=1), color="muted",
           width=style.CTRL, arrow="->")
    c.text((-1.6, r2 + 0.95), "four vibrations", pos="right")
    k.molecule(c, at=(COLS[0], r2), shift=(-1, 0, 1))
    k.molecule(c, at=(COLS[1], r2), shift=MODE_A)
    k.molecule(c, at=(COLS[2], r2), shift=MODE_A, across=True)
    k.molecule(c, at=(COLS[3], r2))
    dots(c, (COLS[3], r2), (1, -1, 1))
    c.view(-1.7, 13.1, -6.1, 1.3)
