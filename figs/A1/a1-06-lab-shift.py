"""A1, Chapter 6, fig:dst-lab-shift. The first pair of photos of the sample record of lab:dst-phone-parallax, a strip
of each photo from pixel 1780 to 2120: the notch of the hill and the tower, with the pixels n_A and n_B from the notch to
the tower, and the shift dn = n_A - n_B.

The positions are simulated, not measured: the model phone of _a1_06 (a pinhole camera with a focal length of 3000
pixels in a photo 4000 pixels wide) on a baseline of 6.00 m, a tower 352 m away and a notch of a hill 3.0 km away, with
an error of 1 degree in the pointing of each photo and of 1 pixel in each position (fixed seed). The pointing moves
both the notch and the tower, and leaves n nearly the same.
"""

import _a1_06 as k
from phb.figlib import WIDE, figure

_, ROWS, _ = k.sample()
XTA, XHA, XTB, XHB, NA, NB, DN = ROWS[0]
assert (XTA, XHA, XTB, XHB, NA, NB, DN) == (2017, 1862, 2043, 1935, 155, 108, 47)
X0, X1 = 1780, 2120

ALT = ("Simulated photos, not real ones: two strips of a pair of photos of a tower in front of a far hill, the photo "
       "from end A above the photo from end B, on a scale of pixels from 1780 to 2120. In the photo from A the notch "
       "of the hill is at pixel 1862 and the tower at 2017, 155 pixels to the right. In the photo from B the notch is "
       "at 1935 and the tower at 2043, 108 pixels to the right. The shift of the tower against the hill is 155 minus "
       "108, 47 pixels.")


def strip(c, y0, xh, xt, name, value):
    h = 1.0
    c.path([(X0, y0), (X1, y0), (X1, y0 + h), (X0, y0 + h)], color="ink", width=0.6, closed=True)
    sky = y0 + 0.55
    hill = [(X0, sky + 0.05), (xh - 60, sky + 0.12), (xh - 10, sky + 0.04), (xh, sky - 0.1), (xh + 10, sky + 0.04),
            (xh + 80, sky + 0.15), (X1, sky + 0.06)]
    c.path(hill, color="muted", width=0.8)
    c.path([(xt - 4, y0 + 0.12), (xt - 2.5, y0 + 0.85), (xt + 2.5, y0 + 0.85), (xt + 4, y0 + 0.12)], color="ink",
           width=0.7, fill="ink", closed=True)
    c.path([(xt - 9, y0 + 0.85), (xt + 9, y0 + 0.85)], color="ink", width=0.9)
    c.path([(xh, sky - 0.1), (xh, y0)], color="accent", width=0.5, dash="dashed")
    c.path([(xt, y0 + 0.12), (xt, y0)], color="accent", width=0.5, dash="dashed")
    c.path([(xh, y0 + 0.18), (xt, y0 + 0.18)], color="accent", width=0.6, arrow="<->")
    c.label(((xh + xt) / 2, y0 + 0.18), rf"{name} = {value}", pos="above", gap=2)
    for t in range(1800, 2101, 100):
        c.tick((t, y0), (0, 1))
        c.label((t, y0), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)


@figure("a1-06-lab-shift", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def lab_shift(c):
    strip(c, 1.55, XHA, XTA, r"n_\mathrm{A}", NA)
    strip(c, 0.0, XHB, XTB, r"n_\mathrm{B}", NB)
    c.text((X0, 2.55), "photo from A", pos="above right", gap=2)
    c.text((X0, 1.0), "photo from B", pos="above right", gap=2)
    c.text(((X0 + X1) / 2, 0.0), "pixel from the left edge of the photo", pos="below", gap=12)
    c.label((X1, 1.27), rf"\Delta n = {NA} - {NB} = {DN}", pos="right", gap=6)
