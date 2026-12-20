"""E1, Chapter 13, fig:emw-fdtd. A pulse computed with the method of Yee meets a slab with eps = 4 eps0.

The grid has 1600 cells (c = 1, a cell of length 1, a time step of half a cell, so c dt / dz = 1/2). The slab fills
the cells from 900 on. The pulse starts at cell 300, with a width of about 30 cells, and moves along +z. The snapshots are at the steps 600, 1260 and
2400. The checks: the pulse that goes back has the height -1/3 = (1 - 2)/(1 + 2), the pulse in the slab has the
height 2/3 = 2/(1 + 2) and half the width, as the formulas of optics (E3) say for a refractive index of 2.
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph
from _e1_13 import yee

N, SLAB = 1600, 900
STEPS = (600, 1260, 2400)
Z, SNAP = yee(n=N, eps_r=lambda i: 4.0 if i >= SLAB else 1.0, z0=300.0, courant=0.5, times=STEPS,
             pulse=lambda s: np.exp(-(s / 30.0) ** 2))


def width(z, e):
    """The full width at half height of the bump of |e|."""
    a = np.abs(e)
    m = a.max()
    inside = z[a >= m / 2]
    return inside.max() - inside.min()


last = SNAP[STEPS[-1]]
back, slab = last[:SLAB], last[SLAB:]
assert abs(back.min() + 1 / 3) < 0.01, back.min()
assert abs(slab.max() - 2 / 3) < 0.01, slab.max()
w0 = width(Z, SNAP[STEPS[0]])
assert abs(width(Z[SLAB:], slab) / w0 - 0.5) < 0.06

ALT = ("Three graphs, one above the other, of the field E x against z. On the right of each graph a grey band marks "
       "a slab with epsilon equal to 4 epsilon 0. In the first graph a bump of height 1 moves toward the slab. In "
       "the second the bump has reached the face of the slab. In the third, a bump of height minus one third, upside "
       "down, moves back to the left, and a narrower bump of height two thirds moves on inside the slab.")


@figure("e1-13-fdtd", size=(FULL, 3.6), panels=3, cols=1, aspect="auto", alt=ALT)
def fdtd(a, b, c):
    for k, (cv, s) in enumerate(zip((a, b, c), STEPS, strict=True)):
        fr = ph.Frame(cv, (0, N), (-0.5, 1.1), box=(0, 0, 9, 2.2))
        cv.region([fr(SLAB, -0.5), fr(N, -0.5), fr(N, 1.1), fr(SLAB, 1.1)], color="muted", k=0.85)
        fr.axes("z", "E_x", "", "", xticks=(), yticks=(-1 / 3, 0, 2 / 3),
                yticklabels=("-1/3", "0", "2/3"), grid=False)
        for y in (-1 / 3, 2 / 3):
            cv.segment(fr(0, y), fr(N, y), color="light", width=style.GRID)
        fr.curve((Z, SNAP[s]), color="ink")
        if k == 0:
            cv.label(fr((SLAB + N) / 2, 0.85), "\\varepsilon = 4\\varepsilon_0", pos="center", size="small")
