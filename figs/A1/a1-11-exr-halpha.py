"""A1, Chapter 11, fig:hub-exr-halpha (exr:hub-read-halpha). The H-alpha line in the SDSS spectra of three galaxies of
lab:hub-sdss, from the data set sdss-galaxies (SDSS DR18, almeida2023): A is NGC 4332, B is PGC 3496225 and C is
PGC 214560. Each panel shows 655 to 700 nm in vacuum, with the flux scaled to the peak of the panel, and a dashed line
at 656.46 nm, H-alpha at rest. The grid of 1 nm lets the reader read each peak to about half a nanometre.

The program checks the centres of the lines with line_centre() of _a1_11, 662.5, 677.8 and 693.7 nm to 0.1 nm, and
that each is the brightest pixel of its panel.
"""

import numpy as np

from phb.figlib import BACK, figure, style
from phb.figlib import physics as ph

from _a1_11 import HA_VAC, lab_galaxies, lab_spectrum, line_centre

PICK = [("A", "NGC4332"), ("B", "3496225"), ("C", "214560")]
G = {g["name"] or str(int(g["pgc"])): g for g in lab_galaxies()}
SPEC = []
for tag, key in PICK:
    w, f = lab_spectrum(G[key])
    cen = line_centre(w, f, HA_VAC * (1 + G[key]["z_sdss"]))
    keep = (w >= 655) & (w <= 700)
    w, f = w[keep], f[keep]
    assert abs(w[np.argmax(f)] - cen) < 0.2
    SPEC.append((tag, w, f / f.max(), cen))
assert [round(s[3], 1) for s in SPEC] == [662.5, 677.8, 693.7]

ALT = ("Three stacked graphs of flux against wavelength from 655 to 700 nanometres, with a fine grid every "
       "nanometre and labels every 5. Each graph, A, B and C, has a dashed line at 656.46, where H-alpha lies at "
       "rest, and one tall narrow peak with two small peaks beside it. The tall peak of A stands near 662.5, that "
       "of B near 677.8 and that of C near 693.7 nanometres.")


@figure("a1-11-exr-halpha", size=(4.25, 3.3), aspect="auto", alt=ALT)
def plot(c):
    h, gap = 0.82, 0.25
    for i, (tag, w, f, cen) in enumerate(SPEC):
        y0 = (2 - i) * (h + gap)
        last = i == 2
        fr = ph.Frame(c, (655.0, 700.0), (0.0, 1.1), box=(0.0, y0, 3.7, y0 + h))
        fr.axes(r"\lambda" if last else "", "F" if i == 0 else "", "nm" if last else "", "",
                xticks=[655, 660, 665, 670, 675, 680, 685, 690, 695, 700], yticks=[],
                xticklabels=None if last else [""] * 10, grid=False, over=(0.12, 0.1))
        for x in range(655, 701):
            c.path([fr(x, 0), fr(x, 1.1)], color="light" if x % 5 else "muted", width=style.GRID, layer=BACK)
        c.path([fr(HA_VAC, 0), fr(HA_VAC, 1.1)], color="ink", width=style.CTRL, dash="dashed")
        c.path(fr.pts(w, f), color="series1", width=style.CURVE)
        c.text(fr(697.0, 0.85), tag, pos="left", size="footnotesize")
