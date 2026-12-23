"""E3, Chapter 7, the opening figure: two everyday films in white light, their colours computed (film_rgb of _e3_07).

(a) A soap film held upright in a round wire loop. It drains, so its thickness grows from the top down as
d = 1200 nm (y/H)^1.5, y the depth below the top and H the height of the loop; n = 1.333 in air. At the top the film
is far thinner than the light and is black (d < 20 nm for y/H < 0.065), then come the colours of the orders, which
grow paler where the film is thick.

(b) A patch of oil (n = 1.47) on the film of water on a wet road (n = 1.333), seen from above: d falls from 600 nm at
the centre to 0 at the edge as 600 nm (1 - s^2), s the fraction of the way out. The two faces reflect very unequal
amounts (r1 = -0.190, r2 = 0.049), so the colours are pale, and at the edge (d = 0) the patch is the grey of the
water surface rather than black. The asphalt round it is a plain dark grey.
"""

import math

import numpy as np

from _e3_07 import N_OIL, N_SOAP, N_WATER, W, film_rgb, hexcol
from phb.figlib import figure, style

RL = 1.0          # the radius of the loop
NS = 240          # the bands of the soap film
D_TOP = 1200.0    # nm, the thickness at the bottom of the loop
D_OIL = 600.0     # nm, the thickness at the centre of the oil
NR = 110          # the rings of the oil

assert abs((20 / D_TOP) ** (2 / 3) - 0.065) < 0.0005


def soap_d(t):
    """The thickness (nm) of the soap film at the fraction t of the height of the loop below its top."""
    return D_TOP * t ** 1.5


def blob(phi):
    """The edge of the oil patch, radius against the polar angle."""
    return 0.85 * (1 + 0.10 * np.sin(2 * phi + 0.6) + 0.06 * np.sin(3 * phi + 2.0) + 0.035 * np.cos(5 * phi + 0.3))


ALT = ("Two panels. (a) A soap film held upright in a round wire loop with a handle. The film drains, so it is "
       "thinnest at the top and thicker downwards. A thin black band runs across the top; below it come bands of "
       "white, yellow, purple, blue, green, magenta and green again, growing paler towards the bottom, the colours "
       "computed for the film. (b) A patch of oil on a wet grey road, seen from above. It shows rings of pale colour, "
       "computed for a layer of oil thickest at the centre and thinning to nothing at the edge.")


@figure("e3-07-opening", size=(W(1.0), 2.3), panels=2, ratios=(1.0, 1.3), share=False, alt=ALT)
def opening(a, b):
    # ------------------------------------------------------------------------------------- (a) the soap film
    def half(y):
        return math.sqrt(max(0.0, RL ** 2 - y ** 2))
    ys = np.linspace(RL, -RL, NS + 1)
    eps = 0.006                                  # each band runs a little under the next, so no seam shows
    for y0, y1 in zip(ys[:-1], ys[1:]):
        t = (RL - 0.5 * (y0 + y1)) / (2 * RL)
        y1e = max(-RL, y1 - eps)
        a.path([(-half(y0), y0), (half(y0), y0), (half(y1e), y1e), (-half(y1e), y1e)], color=None,
               fill=hexcol(film_rgb(soap_d(t), N_SOAP)), closed=True)
    a.circle((0, 0), RL, color="ink", width=1.6)
    a.path([(0, -RL), (0, -RL - 0.75)], color="ink", width=1.6)
    a.segment((0.35, -0.45), (1.2, -1.0), color="muted", width=style.CONSTR)
    a.text((1.2, -1.0), "soap film", pos="right", gap=2)
    a.caption = "a soap film"
    # ------------------------------------------------------------------------------------- (b) the oil
    b.path([(-1.55, -1.15), (1.55, -1.15), (1.55, 1.15), (-1.55, 1.15)], color=None, fill="#5A5A5A", closed=True)
    c0 = np.array([-0.05, 0.0])
    phis = np.linspace(0, 2 * math.pi, 120, endpoint=False)
    rr = blob(phis)
    for k in range(NR):
        s = 1 - k / NR                            # this ring reaches out to s of the edge
        sm = s - 0.5 / NR
        d = D_OIL * (1 - sm ** 2)
        pts = np.stack([c0[0] + s * rr * np.cos(phis), c0[1] + s * rr * np.sin(phis)], axis=1)
        b.path(pts, color=None, fill=hexcol(film_rgb(d, N_OIL, 1.0, N_WATER)), closed=True)
    b.segment(c0 + (0.45, 0.35), (1.85, 0.75), color="muted", width=style.CONSTR)
    b.text((1.85, 0.75), "oil", pos="right", gap=2)
    b.text((1.55, 1.15), "wet road", pos="above left", gap=2)
    b.caption = "oil on a wet road"
