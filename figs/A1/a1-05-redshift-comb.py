"""A1, Chapter 5, fig:spc-redshift-comb. Four Balmer lines of hydrogen at rest and with the redshift z = 0.02, as dark
lines on two strips from 400 to 700 nm.

The rest wavelengths are the air wavelengths of data/Q1/nist-h-lines: H-delta 410.17, H-gamma 434.05, H-beta 486.14 and
H-alpha 656.28 nm. With z = 0.02 each line moves by z lambda_0 (eq:spc-redshift): 8.20, 8.68, 9.72 and 13.13 nm, so
the shift in nm grows with the wavelength while z stays the same. A thin line joins each rest place to its shifted
place. The strips show only where the lines are; the widths of the lines and the colours are no model of a source.
"""

import _a1_05 as k
from _a1_05 import colour_c as wl_colour  # noqa: F401  (the colour scale of the chapter, through k.WL_COLOUR)
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

Z = 0.02
B = k.balmer_c()
LINES = [B[6], B[5], B[4], B[3]]
SHIFT = [Z * x for x in LINES]
assert [round(s, 2) for s in SHIFT] == [8.20, 8.68, 9.72, 13.13]
X0, X1 = 400.0, 700.0
H = 0.32

ALT = ("Two horizontal spectra from 400 to 700 nm, violet on the left to red on the right, over a wavelength axis. "
       "The upper strip, at rest, has four dark lines of hydrogen at 410, 434, 486 and 656 nm. The lower strip, "
       "redshift z = 0.02, has the same four lines, each moved to the right. Thin slanted lines join each line to "
       "its new place, and the shifts are written beside them: 8.2, 8.7, 9.7 and 13.1 nm, larger for the redder "
       "lines.")


@figure("a1-05-redshift-comb", size=(FULL, 1.6), alt=ALT)
def redshift_comb(c):
    box = (0.95, 0.0, 4.75, 1.0)
    top = ph.Frame(c, (X0, X1), (0, 1), box=(box[0], 0.68, box[2], 0.68 + H))
    low = ph.Frame(c, (X0, X1), (0, 1), box=(box[0], 0.0, box[2], H))
    for g, words, zz in ((top, "at rest", 0.0), (low, "z = 0.02", Z)):
        k.strip_c(c, g, X0, X1, 0, 1, step=2.0, light=0.25)
        for x in LINES:
            k.dark_line_c(c, g, x * (1 + zz), 1.4, 0, 1)
        k.frame_box_c(c, g, X0, X1, 0, 1)
    c.text(top(X0, 0.5), "at rest", pos="left", gap=6)
    c.label(low(X0, 0.5), "z = 0.02", pos="left", gap=6)
    for x, s in zip(LINES, SHIFT):
        p, q = top(x, 0), low(x + s, 1)
        c.path([p, q], color="ink", width=0.5)
        c.label((p + q) / 2, f"{s:.1f}", pos="right", gap=2, size="footnotesize")
    k.nm_ticks_c(c, low, [400, 450, 500, 550, 600, 650, 700], 0.0)
    c.label(low(X1, 0) + (0.0, -0.17), r"\lambda\ (\mathrm{nm})", pos="right", gap=4)
