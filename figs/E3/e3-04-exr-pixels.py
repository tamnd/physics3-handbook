"""E3, Chapter 4, fig:opi-exr-pixels (exr:opi-phone-pixels). To scale, in um: the Airy disc of a phone lens at f/1.8
and 550 nm, radius 1.22 x 0.55 x 1.8 = 1.21 um (PHONE_RA, asserted in _e3_04b), on pixels 1.41 um apart (12
megapixels, left) and 0.70 um apart (48 megapixels, right), both on the sensor of 5.68 mm by 4.26 mm. Each grid shows
the same patch, 7.04 um square, with the disc centred on a pixel; the circle is the first dark ring, the tint follows
the Airy pattern. The diameter covers about 1.7 and 3.4 pixels (the answer of the exercise, not shown).
"""

import numpy as np

from _e3_04 import W
from _e3_04b import PHONE_RA, PIX_12, PIX_48, airy_disc, scale_bar
from phb.figlib import figure, style
from phb.figlib import physics as ph

HALF = 2.5 * PIX_12            # the half width of a patch: five pixels of 12 megapixels
GAP = 1.6
CENTRES = [(-HALF - GAP / 2, 0.0), (HALF + GAP / 2, 0.0)]
assert round(2 * HALF, 2) == 7.04 and abs(HALF / PIX_48 - 5.0) < 1e-12
assert round(2 * PHONE_RA / PIX_12, 1) == 1.7 and round(2 * PHONE_RA / PIX_48, 1) == 3.4

ALT = ("Two square patches of a phone sensor, drawn to scale, each about 7 micrometres wide. On the left the pixels "
       "are 1.41 micrometres apart, five across; on the right they are 0.70 micrometres apart, ten across. In the "
       "middle of each lies the same Airy disc of the lens at f/1.8 and 550 nanometres, a round glow with a circle "
       "of radius 1.21 micrometres at its first dark ring. On the left the disc covers little more than one pixel "
       "and its neighbours; on the right it spans several pixels. A scale bar shows 1 micrometre.")


@figure("e3-04-exr-pixels", size=(W(0.8), 2.3), alt=ALT)
def exr_pixels(c):
    for (cx, cy), pitch, text in zip(CENTRES, (PIX_12, PIX_48), (r"1.41\ \text{µm}", r"0.70\ \text{µm}"),
                                     strict=True):
        # the pixel edges at odd multiples of pitch/2 (a pixel centred on the disc), and the border of the patch
        inner = [t for t in (pitch * (k + 0.5) for k in range(-12, 12)) if abs(t) < HALF - 1e-9]
        lines = [-HALF] + inner + [HALF]
        for t in lines:
            w = style.VECTOR if abs(abs(t) - HALF) < 1e-9 else style.CONSTR
            col = "ink" if abs(abs(t) - HALF) < 1e-9 else "muted"
            c.segment((cx + t, cy - HALF), (cx + t, cy + HALF), color=col, width=w)
            c.segment((cx - HALF, cy + t), (cx + HALF, cy + t), color=col, width=w)
        airy_disc(c, (cx, cy), PHONE_RA)
        c.point((cx, cy), r=1.4, color="accent")
        # the pitch, over the first whole pixel of the top row
        x0 = cx + inner[0]
        yd = cy + HALF + 0.45
        for x in (x0, x0 + pitch):
            c.segment((x, cy + HALF), (x, yd + 0.15), color="muted", width=style.CONSTR)
        ph.dimension(c, (x0, yd), (x0 + pitch, yd), text, offset=1e-9, ext=False)
    scale_bar(c, CENTRES[1][0] + HALF - 1.0, -HALF - 0.45, 1.0, r"1\ \text{µm}")
