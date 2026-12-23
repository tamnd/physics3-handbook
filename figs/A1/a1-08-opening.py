"""A1, Chapter 8, fig:hrd-gaia-100pc. The Hertzsprung-Russell diagram of the stars within 100 pc from Gaia DR3: the
227 629 sources with a parallax above 10 mas that pass the filters of Gaia Collaboration, Babusiaux and others (2018),
counted in cells 0.05 mag wide in BP-RP and 0.1 mag high in M_G (data/A1/gaia-dr3-100pc, hess-100pc.csv; each cell
of the figure sums 2 x 2 cells of the file). The darker the cell, the more stars: six steps, from 1 star to 100 or
more. M_G = G + 5 log10(parallax / mas) - 10, with no correction for dust.

The labels name the main sequence, the giants (the clump of red giants near BP-RP = 1.2, M_G = 0.5) and the white
dwarfs. The Sun is drawn at BP-RP = 0.82, M_G = 4.64, the values of a G2 V star in the table of Pecaut and Mamajek
(2013); the Sun itself is not in the data.

The program checks what the text says of the counts, with rough borders between the groups: white dwarfs below the
line M_G = 10 + 2.5 (BP-RP), giants brighter than M_G = 2.5 and redder than BP-RP = 0.8, the main sequence the rest.
About 94 percent of the stars are on the main sequence, between 5 and 6 percent are white dwarfs, and fewer than 1
percent are giants.
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

import _a1_07 as s
import _a1_08 as t

XR, YG = (-0.6, 4.6), (-2.5, 16.5)          # BP-RP; M_G of the grid rows, bright to faint
YR = (YG[1], YG[0])                          # the frame: faint at the bottom, bright at the top
DX, DY = 0.05, 0.1
BOX = (0.0, 0.0, 7.6, 4.6)
EDGES = (1, 2, 4, 10, 30, 100)
SHADES = tuple(tint("ink", k) for k in (0.82, 0.68, 0.52, 0.36, 0.18)) + ("ink",)

H = t.hess()
N = sum(n for *_, n in H)
WD = sum(n for x, y, n in H if y > 10 + 2.5 * x)
GIANTS = sum(n for x, y, n in H if y < 2.5 and x > 0.8)
assert N == 227629
assert 0.93 < (N - WD - GIANTS) / N < 0.95 and 0.05 < WD / N < 0.06 and GIANTS / N < 0.01
SUN = t.dwarf("G2V")
assert (SUN["bprp"], SUN["mg"]) == (0.823, 4.635)

GRID = t.hess_grid(DX, DY, XR, YG)
LEV = np.searchsorted(EDGES, GRID, side="right") - 1          # -1 for an empty cell
assert GRID.sum() > 0.998 * N

ALT = ("A diagram of absolute magnitude in the Gaia G band, from minus 2.5 at the top to 16.5 at the bottom, against "
       "the colour BP minus RP from minus 0.6 at the left to 4.6 at the right, with each small cell shaded by the "
       "number of stars in it. A dense dark band, the main sequence, runs from the upper left near colour 0 and "
       "magnitude 1 down to the lower right near colour 4.5 and magnitude 14, darkest between colours 1.5 and 3. "
       "Below it and to the left a thinner grey band, the white dwarfs, runs from colour minus 0.5 at magnitude 10 "
       "to colour 1.5 at magnitude 15.5. Above the main sequence to the right a small grey clump near colour 1.2 "
       "and magnitude 0.5 marks the giants, with a sparse branch up to magnitude minus 2. A ring on the main "
       "sequence at colour 0.82 and magnitude 4.6 marks the Sun.")


@figure("a1-08-opening", size=(FULL, 3.4), aspect="auto", alt=ALT)
def opening(c):
    f = ph.Frame(c, XR, YR, box=BOX)
    for j, i, e, lev in s.runs(LEV):
        y0 = YG[0] + j * DY
        x0 = XR[0] + i * DX
        x1 = XR[0] + (e + 1) * DX
        c.polygon([f(x0, y0), f(x1 + 0.3 * DX, y0), f(x1 + 0.3 * DX, y0 + 1.3 * DY), f(x0, y0 + 1.3 * DY)],
                  fill=SHADES[lev], color=None)
    f.axes(r"G_\mathrm{BP} - G_\mathrm{RP}", r"M_G", "", "", xticks=[0, 1, 2, 3, 4],
           yticks=[0, 4, 8, 12, 16], grid=False, over=(0.2, 0.15))
    c.circle(f(SUN["bprp"], SUN["mg"]), 0.09, color="accent", width=style.VECTOR)
    c.segment(f(SUN["bprp"], SUN["mg"]) + (0.09, 0), f(1.2, SUN["mg"]), color="accent", width=style.CTRL)
    c.text(f(1.2, SUN["mg"]), "Sun", pos="right", gap=1, color="accent", size="footnotesize")
    c.text(f(2.6, 7.6), "main sequence", pos="right", gap=2, size="footnotesize", halo=True)
    c.text(f(1.55, 0.4), "giants", pos="right", gap=2, size="footnotesize", halo=True)
    c.text(f(-0.5, 15.0), "white dwarfs", pos="right", gap=0, size="footnotesize", halo=True)
    for k, n in enumerate(EDGES):
        p = f(3.25 + 0.2 * k, -1.2)
        c.polygon([p + (-0.06, -0.06), p + (0.06, -0.06), p + (0.06, 0.06), p + (-0.06, 0.06)], fill=SHADES[k],
                  color=None)
        c.label(p + (0, -0.06), str(n), pos="below", size="footnotesize", gap=1.5)
    c.text(f(3.25, -1.2) + (-0.1, 0), "stars in a cell", pos="left", gap=2, size="footnotesize")
