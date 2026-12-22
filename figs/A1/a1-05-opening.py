"""A1, Chapter 5, fig:spc-opening. The spectrum of the Sun from 380 to 700 nm in five rows of 64 nm, drawn as strips
of colour with the dark lines where the light is missing.

The data are the Kitt Peak flux atlas of the Sun seen as a star (Kurucz 2005, data/A1/solar-spectrum, atlas.csv):
the residual flux F/F_c, the flux divided by the continuum, against the wavelength in air, here averaged over boxes of
0.05 nm. Each box is drawn in the colour of its wavelength (WL_COLOUR, the colour scale of the chapter) mixed with
black by 1 - F/F_c, so that a box with no light is black and a box at the continuum has the full colour. To keep the
file small, neighbouring boxes with the same darkness (in steps of 0.05) and the same colour (in steps of 1 nm) are
drawn as one slice (atlas_strip_c). The colours only picture the wavelengths; the brightness of the continuum itself (which falls
towards the blue and the red) is not drawn.

The letters are those of Fraunhofer and their later names, at the lines of data/A1/nist-lines (K, H, b2, E2, D2) and
of data/Q1/nist-h-lines (h, F, C). The band B near 687 nm is a band of the oxygen of the Earth's air, which the atlas
does not remove. The program checks that each letter sits in a line deeper than 0.5 in the boxes of 0.05 nm.
"""

import _a1_05 as k
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

XS, YS = k.atlas(380.0, 700.0, 0.05)
L = k.letters()
HL = {int(r["n_upper"]): r["obs_wl_nm"] for r in k.h_lines("Balmer")}
MARKS = [("K", L["K"]), ("H", L["H"]), ("h", HL[6]), ("F", HL[4]), ("b", L["b2"]), ("E", L["E2"]),
         ("D", L["D2"]), ("C", HL[3]), ("B (air)", 686.9)]
assert all(min(y for x, y in zip(XS, YS) if abs(x - w) < 0.15) < 0.5 for _, w in MARKS)
ROWS = [(380.0 + 64.0 * i, 444.0 + 64.0 * i) for i in range(5)]
W, HS, PITCH = 4.8, 0.36, 0.76          # the width and height of a strip and the distance between rows, inches


ALT = ("The spectrum of the Sun from 380 to 700 nm in five rows, each a strip of colour 64 nm long, violet and blue "
       "in the top row, green and yellow in the middle rows, orange and red in the bottom row, each over a wavelength "
       "axis. Thousands of dark vertical lines cross the strips: many and close together in the blue, fewer in the "
       "red. Letters above the strips mark the darkest lines: K and H at 393 and 397 nm, h at 410 nm, F at 486 nm, "
       "b near 517 nm, E at 527 nm, D at 589 nm, C at 656 nm, and B near 687 nm, a band of the Earth's air.")


@figure("a1-05-opening", size=(FULL, 3.85), alt=ALT)
def opening(c):
    for i, (lo, hi) in enumerate(ROWS):
        y0 = -i * PITCH
        g = ph.Frame(c, (lo, hi), (0, 1), box=(0.0, y0, W, y0 + HS))
        k.atlas_strip_c(c, g, XS, YS, lo, hi, 0.05)
        k.frame_box_c(c, g, lo, hi, 0, 1)
        ticks = range(-int(-lo // 10) * 10, int(hi) + 1, 10)
        for t in range(-int(-lo // 5) * 5, int(hi) + 1, 5):
            c.tick(g(t, 0), (0, -1), length=2.0 if t % 10 else 3.0)
        for t in ticks:
            c.label(g(t, 0), f"{t}", pos="below", size="footnotesize", gap=3.4, tick=True)
        if i == len(ROWS) - 1:
            c.label(g(hi, 0) + (0.0, -0.17), r"\lambda\ (\mathrm{nm})", pos="right", gap=4)
        for name, w in MARKS:
            if lo <= w < hi:
                c.segment(g(w, 1.04), g(w, 1.2), color="accent", width=0.5)
                c.text(g(w, 1.2), name, pos="above", gap=0.5, color="accent", size="footnotesize")
