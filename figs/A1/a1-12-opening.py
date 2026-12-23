"""A1, Chapter 12, fig:bbg-opening. The oldest light: the whole sky in the cosmic microwave background as Planck saw
it, in Galactic coordinates (Mollweide, l = 0 in the middle and l growing to the left; the plane of the Milky Way
runs across the middle, where the light of the Galaxy has been taken away).

Data: data/A1/cmb-maps, extract/planck-mollweide.csv: the image "Planck CMB" of ESA (21 March 2013; planck2014), in
cells of 1.5 degrees, here averaged by area onto cells of 2 degrees (90 x 180), with the middle band as the fill of
the oval, so that TeX can hold the drawing (at 1.5 degrees it runs out of memory). Credit: ESA and the Planck
Collaboration, CC BY-SA 3.0 IGO. This figure and its SVG files are an adaptation of the image and are under the same
licence (data/A1/cmb-maps/LICENSE.md). The image has no scale; its
colour index g becomes the temperature less the mean by the fit T = -185.6 + 1.629 g uK to the WMAP map
(images.csv; residual 25 uK), so the key is approximate, and it says "about". The colours are those of the image
(extract/planck-colours.csv), in 13 bands of 25 uK, the same as in fig:bbg-maps.

Numbers checked below: the scale of images.csv; 99 percent of the cells between -150 and +150 uK.
"""

import math

import numpy as np
from phb.figlib import FULL, figure, style

import _a1_12 as s

NB, BW = 13, 25.0
FILLS = s.esa_fills(NB)
A, B = s.planck_scale()
assert abs(A + 185.6) < 0.05 and abs(B - 1.629) < 0.001, (A, B)
T = s.microkelvin("planck-mollweide")
assert T.shape == (120, 240)
_ok = T[~np.isnan(T)]
assert np.mean(np.abs(_ok) <= 150) > 0.99, np.mean(np.abs(_ok) <= 150)
W = 9.0
T2 = s.rebin(T, (90, 180))                  # cells of 2 degrees
assert np.isnan(T2[45, 1:-1]).sum() == 0 and np.isnan(T2[30:60, 60:120]).sum() == 0

ALT = ("An oval map of the whole sky, mottled all over with small blue, cream, orange and red blotches: the cosmic "
       "microwave background as the Planck satellite saw it, its cold spots blue and its warm spots red. A key "
       "below runs from about minus 150 to plus 150 microkelvin around the mean of 2.7 K. A note credits the map "
       "to ESA and the Planck Collaboration.")


@figure("a1-12-opening", size=(FULL, 3.35), alt=ALT)
def opening(c):
    sc = W / (4 * math.sqrt(2))
    # the middle band fills the oval first, and its cells are then left out: fewer shapes for TeX to hold
    c.path([(sc * x, sc * y) for x, y in s.ellipse()], color=None, closed=True, fill=FILLS[NB // 2])
    s.draw_cells(c, s.bands(T2, BW, NB), FILLS, -W / 2, W / 4, W / 180, skip=NB // 2)
    s.mask_outside(c, 0.0, sc, 2.5 * W / 180)
    c.path([(sc * x, sc * y) for x, y in s.ellipse()], color="ink", width=style.AXIS, closed=True)
    kx, ky, kw, kh = -2.0, -W / 4 - 0.45, 4.0, 0.16
    s.colour_key(c, kx, ky, kw, kh, FILLS)
    for v in (-150, -75, 0, 75, 150):
        x = kx + kw * (v + NB / 2 * BW) / (NB * BW)
        c.tick((x, ky), (0, -1), length=2.5)
        c.label((x, ky), ("+" if v > 0 else "") + str(v), pos="below", size="footnotesize", gap=3.5)
    c.text((kx - 0.12, ky + kh / 2), "about", pos="left", size="footnotesize")
    c.label((kx + kw + 0.1, ky + kh / 2), r"\Delta T\;(\mu\mathrm{K})", pos="right", size="footnotesize")
    c.text((W / 2, ky - 0.5), "ESA and the Planck Collaboration, CC BY-SA 3.0 IGO", pos="left",
           size="footnotesize", color="muted")
