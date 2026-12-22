"""A1, Chapter 5, fig:spc-predict. Three spectra from 400 to 700 nm, as strips of colour over one wavelength axis: the
filament of a lamp, a low-pressure sodium lamp, and the Sun.

The filament is a model: a continuous strip in the colour scale of the chapter, with no lines. The sodium lamp is a
model too: the two D lines of Na I at 588.995 and 589.592 nm in air (data/A1/nist-lines, NIST ASD), drawn as bright
lines on a dark strip; at this scale the two lines merge into one. The Sun is the Kitt Peak flux atlas (Kurucz 2005,
data/A1/solar-spectrum) averaged over boxes of 0.2 nm, each box in the colour of its wavelength mixed with black by
1 - F/F_c, as in fig:spc-opening.
"""

import _a1_05 as k
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

X0, X1 = 400.0, 700.0
XS, YS = k.atlas(X0, X1, 0.2)
NA = [w for w, _ in k.element_lines("Na I")]
assert [round(w, 3) for w in NA] == [588.995, 589.592]
H, GAP = 0.34, 0.22
ROWS = (("lamp filament", 2), ("sodium lamp", 1), ("the Sun", 0))

ALT = ("Three spectra from 400 to 700 nm, one above the other, over a wavelength axis. Top, a lamp filament: an "
       "unbroken band of colour from violet to red. Middle, a sodium lamp: a dark strip with one bright yellow line "
       "near 589 nm. Bottom, the Sun: a band of colour crossed by many dark lines, with a dark line near 589 nm at "
       "the place of the bright line of the lamp.")


@figure("a1-05-predict", size=(WIDE, 1.75), alt=ALT)
def predict(c):
    for words, row in ROWS:
        y0 = row * (H + GAP)
        g = ph.Frame(c, (X0, X1), (0, 1), box=(1.05, y0, 4.05, y0 + H))
        if row == 2:
            k.strip_c(c, g, X0, X1, 0, 1, step=1.0)
        elif row == 1:
            k.bright_strip_c(c, g, X0, X1, 0, 1, NA, 1.0)
        else:
            k.atlas_strip_c(c, g, XS, YS, X0, X1, 0.2)
        k.frame_box_c(c, g, X0, X1, 0, 1)
        c.text(g(X0, 0.5), words, pos="left", gap=6)
    g = ph.Frame(c, (X0, X1), (0, 1), box=(1.05, 0.0, 4.05, H))
    k.nm_ticks_c(c, g, [400, 450, 500, 550, 600, 650, 700], 0.0)
    c.label(g(X1, 0) + (0.0, -0.17), r"\lambda\ (\mathrm{nm})", pos="right", gap=4)
