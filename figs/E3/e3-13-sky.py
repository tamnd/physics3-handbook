"""E3, Chapter 13, fig:lim-sky. The colours of the sky overhead and of the disc of the Sun in a model of clean air
(_e3_13d): one scattering, the optical depth of der:lim-air with Edlen's index and the factor 1.05 (tau = 0.097 at
550 nm), the air mass of Kasten and Young, and the Sun as a black body at 5772 K. No ozone, dust or multiple
scattering.
(a) The spectrum of the sky overhead, eq:lim-zenith, from 380 to 780 nm, for the Sun 60 degrees (solid, the accent)
and 5 degrees (dashed) above the horizon, each scaled to 1 at its top. Asserted (grid of 1 nm): for 60 degrees the
top lies at the violet end, 380 nm, and the curve stands at 0.38 at 550 nm and 0.12 at 700 nm; for 5 degrees the
top lies at 456 nm, and the curve stands at 0.78 at 550 nm and 0.32 at 700 nm.
(b) Two rows of squares for the heights of the Sun HS = 90, 60, 45, 30, 20, 10, 5, 2 and 0 degrees: the colour of the
sky overhead (upper row) and of the disc of the Sun, S e^(-tau m) (lower row), with sunlight above the air as white
and the largest channel of each square 1 (the same brightness in the sense of HSB), so that only the colour changes.
Asserted, in linear sRGB: the sky is blue (blue the largest channel, red the smallest) from 90 down to 2 degrees,
and pales as the Sun sinks (red/blue grows at every step: 0.26 at 90 degrees, 0.51 at 5, 1.05 at 0); at 0 degrees
it is near white, all channels within 11 % of the largest. The disc is near white at 90 degrees (blue 0.83 of red)
and its green and blue fall at every step; at 5 degrees green is 0.60 and blue 0.13 of red, at 0 degrees green 0.17
and blue below 0 (clipped): orange red.
"""

import numpy as np

from _e3_13 import W
from _e3_13d import LAMS, airmass, colour, disc, hexcol, zenith
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

NM = np.arange(380.0, 781.0, 1.0)


def scaled(h):
    s = zenith(NM, h)
    return s / s.max()


def at(s, nm):
    return round(float(s[NM == nm][0]), 2)


S60, S5 = scaled(60), scaled(5)
assert int(NM[S60.argmax()]) == 380 and int(NM[S5.argmax()]) == 456
assert (at(S60, 550), at(S60, 700)) == (0.38, 0.12) and (at(S5, 550), at(S5, 700)) == (0.78, 0.32)

HS = (90, 60, 45, 30, 20, 10, 5, 2, 0)
SKY = [colour(zenith(LAMS, h)) for h in HS]
SUN = [colour(disc(LAMS, h)) for h in HS]
SKY_HEX = [hexcol(c) for c in SKY]
SUN_HEX = [hexcol(c) for c in SUN]
assert all(c[2] == 1.0 and c[0] < c[1] for c in SKY[:-1])
_rb = [c[0] / c[2] for c in SKY]
assert all(p < q for p, q in zip(_rb, _rb[1:]))
assert [round(_rb[i], 2) for i in (0, 6, 8)] == [0.26, 0.51, 1.05]
assert SKY[-1].min() > 0.89 and SKY[-1][1] == 1.0
assert all(c[0] == 1.0 for c in SUN) and round(SUN[0][2], 2) == 0.83
assert all(p[1] > q[1] and p[2] > q[2] for p, q in zip(SUN, SUN[1:]))
assert (round(SUN[6][1], 2), round(SUN[6][2], 2)) == (0.60, 0.13)
assert round(SUN[-1][1], 2) == 0.17 and SUN[-1][2] < 0
assert round(airmass(0), 1) == 37.9

BOXA = (0.0, 0.0, 2.3, 1.55)

ALT = ("Two panels about the colour of the sky in a model of clean air. (a) A graph of the spectrum of the light of "
       "the sky overhead against the wavelength from 380 to 780 nanometres, each curve scaled to 1 at its top. With "
       "the Sun 60 degrees high the curve is highest at the violet end and falls steeply towards the red, to 0.12 at "
       "700 nanometres. With the Sun 5 degrees high, dashed, the top moves to about 456 nanometres and the red end "
       "stays higher, 0.32 at 700 nanometres. (b) Two rows of coloured squares for the Sun at 90, 60, 45, 30, 20, 10, "
       "5, 2 and 0 degrees above the horizon, all of the same brightness. The upper row, the sky overhead, is blue and "
       "grows paler as the Sun sinks, nearly white at 0 degrees. The lower row, the disc of the Sun, goes from white "
       "through yellow to orange red.")


@figure("e3-13-sky", size=(W(1.0), 1.95), panels=2, share=False, ratios=(1.0, 1.15), alt=ALT)
def sky(a, b):
    f = ph.Frame(a, (380, 780), (0, 1.0), box=BOXA)
    f.axes(r"\lambda", "L", "nm", xticks=[400, 500, 600, 700], yticks=[0, 0.5, 1], grid=False, over=(0.12, 0.1))
    f.curve((NM, S5), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((NM, S60), color="accent", width=style.CURVE)
    a.label(f(600, at(S5, 600)), r"h = 5^\circ", pos="above right", gap=3)
    a.label(f(560, at(S60, 560)), r"h = 60^\circ", pos="below left", gap=3)
    # (b) the squares
    s, g = 0.24, 0.04
    for i, h in enumerate(HS):
        x = i * (s + g)
        for row, col in ((0, SUN_HEX[i]), (1, SKY_HEX[i])):
            y = row * (s + 0.2)
            b.polygon([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color="muted", fill=col, layer=FILL)
        b.label((x + s / 2, 0.0), f"{h}^\\circ", pos="below", gap=2, tick=True)
    xr = len(HS) * (s + g) - g
    b.text((xr / 2, 2 * s + 0.2), "sky overhead", pos="above", gap=3)
    b.text((xr / 2, s), "Sun", pos="above", gap=2)
    b.label((xr / 2, -0.17), "h", pos="below", gap=2)
