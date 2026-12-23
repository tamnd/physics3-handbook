"""E3, Chapter 7, fig:ifr-film-colours. The colours of a soap film (n = 1.333 in air) in white light, computed from the
exact reflectance of the film (film_R and film_rgb of _e3_07: an equal-power source from 380 to 780 nm, the CIE 1931
colour matching functions, sRGB).

(a) The colour against the thickness d from 0 to 1500 nm: black below about 20 nm, then white, yellow, purple, blue,
green and the higher orders, paler and paler, until the film is a pale pink-grey.

(b) R(lambda) for d = 300 nm from 380 to 780 nm: a peak near 533 nm (4 n d / 3 = 533.2 nm) and a dip near 400 nm
(n d = 399.9 nm), with a patch of the colour it gives (a yellowish green).
"""

import numpy as np

from _e3_07 import N_SOAP, W, film_R, film_rgb, hexcol
from phb.figlib import figure, style
from phb.figlib import physics as ph

D_B = 300.0
_lam = np.linspace(380, 780, 4001)
_R = film_R(_lam, D_B, N_SOAP)
assert abs(_lam[np.argmax(_R)] - 533) < 1 and abs(_lam[np.argmin(_R[:1000])] - 400) < 1
assert round(4 * N_SOAP * D_B / 3, 1) == 533.2 and round(N_SOAP * D_B, 1) == 399.9
NSL = 300

ALT = ("Two panels. (a) A strip of colour against the thickness d of a soap film, from 0 to 1500 nanometres. It is "
       "black at the thin end, then white, yellow, purple, blue and green, and repeats in paler and paler bands until "
       "it fades to a pale pinkish grey beyond about 1000 nanometres. (b) The reflectance of a film 300 nanometres "
       "thick against the wavelength, from 380 to 780 nanometres. It is near zero at 400 nanometres, rises to a "
       "peak of about 8 percent near 533 nanometres and falls again toward the red. A small patch shows the "
       "yellowish green colour this film reflects.")


@figure("e3-07-film-colours", size=(W(1.0), 1.9), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def film_colours(a, b):
    # ------------------------------------------------------------------------------------- (a) the strip
    f = ph.Frame(a, (0, 1500), (0, 1), box=(0, 0, 4.2, 1.0))
    edges = np.linspace(0, 1500, NSL + 1)
    for e0, e1 in zip(edges[:-1], edges[1:]):
        x0, x1 = f(e0, 0)[0], f(min(1500.0, e1 + 1.5), 0)[0]
        col = hexcol(film_rgb(0.5 * (e0 + e1), N_SOAP))
        a.path([(x0, 0.0), (x1, 0.0), (x1, 1.0), (x0, 1.0)], color=None, fill=col, closed=True)
    a.path([f(0, 0), f(1500, 0), f(1500, 1), f(0, 1)], color="ink", width=style.CONSTR, closed=True)
    a.path([f(0, 0), f(1500, 0) + (0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    for t in range(0, 1501, 100):
        a.tick(f(t, 0), (0, 1))
        if t % 500 == 0:
            a.label(f(t, 0), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
    a.label(f(1500, 0) + (0.25, 0), r"d\;(\mathrm{nm})", pos="right", gap=3)
    a.caption = "the colour against the thickness"
    # ------------------------------------------------------------------------------------- (b) one film
    g = ph.Frame(b, (380, 780), (0, 0.08), box=(0, 0, 3.0, 2.0))
    g.axes(r"\lambda", r"R", r"\mathrm{nm}", r"\%", xticks=[400, 500, 600, 700], yticks=[0, 0.02, 0.04, 0.06, 0.08],
           yticklabels=["0", "2", "4", "6", "8"])
    g.curve((_lam, _R), color="accent", width=style.CURVE)
    col = hexcol(film_rgb(D_B, N_SOAP))
    p0 = g(780, 0.05) + (0.45, 0.0)                # a patch to the right of the plot
    p1 = p0 + (0.6, 0.6)
    b.path([p0, (p1[0], p0[1]), p1, (p0[0], p1[1])], color="ink", width=style.CONSTR, fill=col, closed=True)
    b.text(((p0[0] + p1[0]) / 2, p0[1]), "colour", pos="below", gap=2)
    b.caption = r"$d = 300\ \mathrm{nm}$"
