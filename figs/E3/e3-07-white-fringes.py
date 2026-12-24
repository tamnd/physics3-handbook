"""E3, Chapter 7, fig:ifr-white-fringes. Young's fringes on the screen for d = 0.25 mm and L = 2.0 m, y from -24 to
24 mm, as strips of computed colour.

(a) Light of 632.8 nm: I = cos^2(pi y d / (lambda L)), shown as the colour of that light (its CIE 1931 colour in
sRGB, the brightest channel 1 at the peaks) times I.

(b) White light, equal power from 380 to 780 nm: each wavelength makes its own fringes, cos^2(pi y d / (lambda L)),
and the strip shows the colour of their sum (spectrum_rgb of _e3_07, white where all are in step). Only the central
fringe, m = 0, is white for every wavelength; the next ones have coloured edges, and a few fringes out the colours
wash out to an even pale grey. Over +-24 mm the path difference y d / L reaches 3.0 um, past the 2.7 um
where the film colours of e3-07-film-colours (a) (d = 1000 nm) have gone pale; both use spectrum_rgb with each
wavelength peaking at 1, so the two strips share one normalisation.
"""

import math

import numpy as np

from _e3_07 import CMF, LAM_HENE, LAMS, XYZ_TO_RGB, YOUNG_D, YOUNG_L, W, _encode, cie, hexcol, spectrum_rgb
from phb.figlib import figure, style
from phb.figlib import physics as ph

NSL = 960
YM = 24.0
H = 0.6                     # the drawn height of a strip

_lin = XYZ_TO_RGB @ cie(LAM_HENE)
_lin = np.clip(_lin, 0, None) / np.clip(_lin, 0, None).max()
assert _lin[0] == 1.0 and _lin[1] < 0.2


def mono(y):
    v = math.cos(math.pi * y * YOUNG_D / (LAM_HENE * 1e-6 * YOUNG_L)) ** 2
    return hexcol(tuple(_encode(v * c) for c in _lin))


def white(y):
    return hexcol(spectrum_rgb(np.cos(math.pi * y * YOUNG_D / (LAMS * 1e-6 * YOUNG_L)) ** 2))


assert white(0.0) == "#FFFFFF" and len(CMF) == len(LAMS)

ALT = ("Two strips of colour, the fringes on a screen from minus 24 to 24 millimetres. (a) In red laser light of "
       "632.8 nanometres: evenly spaced red fringes, all equally bright, with black between them. (b) In white light: "
       "the central fringe, marked m = 0, is white. On each side come a dark band and fringes with blue inner and "
       "red outer edges; farther out the colours fade into an even pale grey.")


@figure("e3-07-white-fringes", size=(W(1.0), 2.75), panels=2, cols=1, share=True, alt=ALT)
def white_fringes(a, b):
    for c, fn in ((a, mono), (b, white)):
        f = ph.Frame(c, (-YM, YM), (0, 1), box=(0, 0, 6.4, H))
        edges = np.linspace(-YM, YM, NSL + 1)
        for e0, e1 in zip(edges[:-1], edges[1:]):
            x0, x1 = f(e0, 0)[0], f(min(YM, e1 + 0.06), 0)[0]
            c.path([(x0, 0), (x1, 0), (x1, H), (x0, H)], color=None, fill=fn(0.5 * (e0 + e1)), closed=True)
        c.path([f(-YM, 0), f(YM, 0), f(YM, 1), f(-YM, 1)], color="ink", width=style.CONSTR, closed=True)
        c.path([f(-YM, 0), f(YM, 0) + (0.25, 0)], color="ink", width=style.AXIS, arrow="->")
        for t in range(-24, 25, 4):
            c.tick(f(t, 0), (0, 1))
            if t % 8 == 0:
                c.label(f(t, 0), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
        c.label(f(YM, 0) + (0.25, 0), r"y\;(\mathrm{mm})", pos="right", gap=3)
    b.segment(f(0, 1) + (0, 0.04), f(0, 1) + (0, 0.2), color="ink", width=style.VECTOR)
    b.label(f(0, 1) + (0, 0.2), "m = 0", pos="above", gap=2)
    a.caption = r"$632.8\ \mathrm{nm}$"
    b.caption = "white light"
