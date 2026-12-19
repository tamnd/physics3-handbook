"""E1, Chapter 8, fig:bsv-exr-sheet. A flat sheet of current in the plane z = 0 seen edge on, the current K along +x
out of the page (dots along the sheet), the field mu0 K/2 along -y above the sheet and along +y below it, and a
rectangular Amperian loop with two sides of length w parallel to the sheet."""

import numpy as np

from phb.figlib import WIDE, figure, style

ALT = ("A horizontal sheet seen edge on, with a row of dots for a current out of the page. Above the sheet the "
       "field arrows point left, and below it they point right. A rectangle crosses the sheet, with one long side of "
       "length w above and one below, and arrows round it counterclockwise.")


@figure("e1-08-exr-sheet", size=(WIDE * 0.75, 1.9), alt=ALT)
def sheet(c):
    c.segment((-2.2, 0), (2.2, 0), color="ink", width=1.6)
    for x in np.arange(-2.0, 2.05, 0.25):
        c.point((x, 0.0), color="ink", r=1.1)
    c.label((2.2, 0.0), "K", pos="right", gap=3)
    for x in (-1.9, 1.3):
        c.arrow((x + 0.6, 0.85), (x, 0.85), color="accent", width=style.VECTOR)
        c.arrow((x, -0.85), (x + 0.6, -0.85), color="accent", width=style.VECTOR)
    c.label((1.3, 0.85), r"\mathbf{B}", pos="above", color="accent", gap=2)
    c.label((1.9, -0.85), r"\mathbf{B}", pos="below", color="accent", gap=2)
    P = [(-0.6, -0.6), (0.6, -0.6), (0.6, 0.6), (-0.6, 0.6)]
    c.path(P, color="ink", width=style.CURVE, closed=True)
    for k in range(4):
        p, q = np.array(P[k]), np.array(P[(k + 1) % 4])
        m, d = 0.5 * (p + q), (q - p) / np.linalg.norm(q - p)
        c.arrow(m - 0.08 * d, m + 0.1 * d, color="ink", width=style.CURVE)
    c.brace((0.6, 0.6), (-0.6, 0.6), "w")
    c.label((-2.2, 0.55), "z", pos="center", size="small")
    c.arrow((-2.2, 0.15), (-2.2, 0.45), color="muted", width=style.CTRL)
