"""E3, Chapter 1, fig:lit-opening. A beam of light through a gap and a slit, and a pulse to the Moon.

(a) The beam of a red pointer (650 nm) goes through a gap of 5 mm (above) and a slit of 0.10 mm (below) in a card, and
falls on a wall 2.0 m away. The curves on the wall are the irradiance across the wall, from _e3_01.slit: behind the gap
the spot is as wide as the gap; behind the slit the light spreads into a band whose central part is 2 lam L / a = 26 mm
wide (asserted), five times the width of the gap. The drawing is not to scale along the beam.
(b) A pulse of light goes from a telescope on the Earth to a reflector on the Moon, 384 400 km away (the mean distance),
and back: 2 d / c = 2.56 s (asserted).
"""

import numpy as np

from _e3_01 import C, slit
from phb.figlib import FULL, figure, style

LAM, L = 650e-9, 2.0
BAND = 2 * LAM * L / 0.10e-3
assert round(BAND * 1e3) == 26
D_MOON = 384400e3
assert round(2 * D_MOON / C, 2) == 2.56

YS = np.linspace(-0.040, 0.040, 801)          # across the wall, in metres
K_Y = 0.9 / 0.040                             # drawing units per metre across the wall
ROWS = ((1.15, 5e-3, "gap 5 mm"), (-1.15, 0.10e-3, "slit 0.10 mm"))

ALT = ("(a) Two rows. In each, a small laser on the left sends a thin red beam to a card. In the upper row the card "
       "has a gap of 5 millimetres; the beam goes straight on and makes a spot on the wall as wide as the gap. In the "
       "lower row the card has a slit of 0.10 millimetres; behind it the light fans out, and on the wall a curve shows "
       "a wide bright band 26 millimetres across with weaker bands beside it. (b) The Earth on the left and the Moon "
       "on the right, 384 400 kilometres apart. An arrow goes from the Earth to the Moon and another comes back; the "
       "round trip takes 2.56 seconds.")


@figure("e3-01-opening", size=(FULL - 0.1, 2.4), panels=2, ratios=(1.45, 1.0), share=False, alt=ALT)
def opening(a, b):
    a.view(-0.3, 6.2, -2.35, 2.35)
    xw = 4.6
    for y0, w, name in ROWS:
        a.rounded_rect(-0.2, y0 - 0.14, 0.55, y0 + 0.14, 0.04, color="ink", width=style.VECTOR, fill="light")
        hw = max(w * K_Y / 2, 0.03)
        a.segment((1.6, y0 + 0.75), (1.6, y0 + hw), width=1.6)               # the card, with its opening
        a.segment((1.6, y0 - hw), (1.6, y0 - 0.75), width=1.6)
        a.segment((0.55, y0), (1.6, y0), color="accent", width=1.0)
        if w > 1e-3:
            a.region([(1.6, y0 - hw), (xw, y0 - hw), (xw, y0 + hw), (1.6, y0 + hw)], color="accent", k=0.5)
        else:
            a.region([(1.6, y0), (xw, y0 - BAND / 2 * K_Y), (xw, y0 + BAND / 2 * K_Y)], color="accent", k=0.75)
        a.segment((xw, y0 - 0.95), (xw, y0 + 0.95), width=1.0)                # the wall
        irr = slit(YS, w)
        irr = irr / irr.max()
        a.path(np.stack([xw + 0.05 + 1.1 * irr, y0 + YS * K_Y], 1), color="accent", width=style.CURVE)
        a.text((1.6, y0 + 0.75), name, pos="above")
    a.brace((xw + 1.25, -1.15 + BAND / 2 * K_Y), (xw + 1.25, -1.15 - BAND / 2 * K_Y), r"26\,\mathrm{mm}")
    a.text((xw, 1.15 + 0.95), "wall at 2.0 m", pos="above")
    a.caption = "a beam through a gap and a slit"

    b.view(-0.6, 4.6, -1.3, 1.3)
    b.circle((0.0, 0.0), 0.45, color="ink", fill="light")
    b.circle((4.0, 0.0), 0.12, color="ink", fill="light")
    b.text((0.0, -0.45), "Earth", pos="below")
    b.text((4.0, -0.12), "Moon", pos="below")
    b.arrow((0.5, 0.18), (3.85, 0.18), color="accent", width=style.VECTOR)
    b.arrow((3.85, -0.18), (0.5, -0.18), color="accent", width=style.VECTOR)
    b.label((2.2, 0.18), r"384\,400\ \mathrm{km}", pos="above")
    b.label((2.2, -0.18), r"2 d/c = 2.56\ \mathrm{s}", pos="below")
    b.caption = "a pulse to the Moon and back"
