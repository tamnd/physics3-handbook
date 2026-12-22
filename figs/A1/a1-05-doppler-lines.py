"""A1, Chapter 5, fig:spc-doppler-lines. The line H-alpha in three spectra, drawn as strips from 655.5 to 657.1 nm:
a star that comes closer at 100 km/s, the line at rest in the laboratory, and a star that moves away at 100 km/s.

The rest wavelength is 656.28 nm in air (data/Q1/nist-h-lines gives 656.279 nm). By eq:spc-radial-velocity the shift
is 656.28 x 100 / 299 792.458 = 0.219 nm, to the blue for the star that comes closer and to the red for the star that
moves away. The program checks the shift. A dashed line marks the rest wavelength across the three strips. The width
of the dark line (0.06 nm) and the colour of the strips only show where the line is; they are no model of a star.
"""

import _a1_05 as k
from _a1_05 import colour_c as wl_colour  # noqa: F401  (the colour scale of the chapter, through k.WL_COLOUR)
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

L0 = k.H_ALPHA
V = 100.0
DL = k.shifted_c(L0, V) - L0
assert round(DL, 3) == 0.219 and round(k.balmer_c()[3], 2) == L0
X0, X1 = 655.5, 657.1
ROWS = ((-V, "coming closer", 2), (0.0, "at rest", 1), (V, "moving away", 0))
H, GAP = 0.34, 0.26          # the height of a strip and the gap between strips, inches

ALT = ("Three horizontal strips of a red spectrum, one above the other, each with one dark line, over a wavelength "
       "axis from 655.6 to 657.0 nm. The middle strip, at rest, has the line at 656.28 nm, and a dashed vertical "
       "line carries this place through all three strips. In the top strip, a star coming closer at 100 km/s, the "
       "line sits 0.22 nm to the left, towards the blue. In the bottom strip, a star moving away at 100 km/s, it sits "
       "0.22 nm to the right, towards the red. Arrows marked delta lambda show the two shifts.")


@figure("a1-05-doppler-lines", size=(FULL, 2.3), alt=ALT)
def doppler_lines(c):
    f = ph.Frame(c, (X0, X1), (0, 1), box=(1.25, 0.0, 4.15, 1.0))
    for v, words, row in ROWS:
        y0 = row * (H + GAP)
        g = ph.Frame(c, (X0, X1), (0, 1), box=(1.25, y0, 4.15, y0 + H))
        k.strip_c(c, g, X0, X1, 0, 1, step=0.05, light=0.35)
        k.dark_line_c(c, g, k.shifted_c(L0, v), 0.06, 0, 1)
        k.frame_box_c(c, g, X0, X1, 0, 1)
        c.text(g(X0, 0.5), words, pos="left", gap=6)
        lab = r"v_\mathrm{r} = 0" if v == 0 else rf"v_\mathrm{{r}} = {v:+.0f}\ \mathrm{{km/s}}"
        c.label(g(X1, 0.5), lab.replace("+", "+"), pos="right", gap=6)
        if v:
            ya = y0 + H + 0.09
            c.arrow((g(L0, 0)[0], ya), (g(k.shifted_c(L0, v), 0)[0], ya), color="accent", width=0.9)
            c.label(((g(L0, 0)[0] + g(k.shifted_c(L0, v), 0)[0]) / 2, ya), r"\Delta\lambda", pos="above", gap=1.5,
                    size="footnotesize")
    top = 2 * (H + GAP) + H
    c.path([(f(L0, 0)[0], -0.05), (f(L0, 0)[0], top + 0.05)], color="ink", width=0.6, dash="dashed")
    k.nm_ticks_c(c, f, [655.6, 655.8, 656.0, 656.2, 656.4, 656.6, 656.8, 657.0], 0.0, fmt="{:.1f}")
    c.label(f(X1, 0) + (0.0, -0.24), r"\lambda\ (\mathrm{nm})", pos="right", gap=6)
