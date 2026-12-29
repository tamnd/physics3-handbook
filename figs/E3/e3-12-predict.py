"""E3, Chapter 12, fig:grt-predict. A grating spectrometer looks at a sodium lamp; a card can cover part of the grating.

A top view, not to scale, in arbitrary units. The sodium lamp (lamp of _e3_06, filled with the yellow SODIUM of
_e3_12) at (0, 0) lights a slit at x = 0.9; a lens at x = 2.0 (lens of _e3_03, half-height 0.42) makes the light
from the slit a parallel beam of half-width 0.3, which falls square on a transmission grating at x = 3.0
(half-height 0.55, drawn as a bar with short lines). The first order leaves at 30 degrees below the axis, a parallel
beam, into a camera: its lens 1.5 from the grating along the beam, the sensor 0.55 behind the lens, where the beam
comes to a point. A card (a grey plate) stands at the upper end of the grating, outside the beam, with a double
arrow along the grating: it can slide across the grating and cover part of its lines.
The picture the camera records, in an inset: the two D lines, D2 at 588.995 nm with the weight 2 and D1 at
589.592 nm with the weight 1, each with the shape sinc^2 of a grating that resolves lambda/R, R = 1400 (line,
sodium of _e3_12), from 588.3 to 590.3 nm: two peaks with a dip between them (two maxima, and the dip between
0.2 and 0.8 of the D1 top, asserted). The inset has a wavelength axis only, with no numbers.
"""

import math

import numpy as np

from _e3_03 import lens
from _e3_06 import lamp
from _e3_12 import D1, D2, SODIUM, SODIUM_FILL, W, maxima, sodium
from phb.figlib import FILL, figure, style
from phb.figlib import physics as ph

R = 1400
LS = np.linspace(588.3, 590.3, 2001)
SPEC = sodium(LS, R)
_mx = [i for i in maxima(SPEC) if SPEC[i] > 0.1]
assert len(_mx) == 2
_dip = float(SPEC[_mx[0]:_mx[1]].min())
assert 0.2 < _dip / float(SPEC[_mx[1]]) < 0.8 and SPEC[_mx[0]] > SPEC[_mx[1]]

SX, LX, GX = 0.9, 2.0, 3.0          # slit, lens, grating
HB, HG = 0.3, 0.55                   # half-width of the beam, half-height of the grating
TH = math.radians(-30.0)
U = np.array([math.cos(TH), math.sin(TH)])
N = np.array([-U[1], U[0]])
G = np.array([GX, 0.0])
CL = G + 1.5 * U                     # the lens of the camera
F = CL + 0.55 * U                    # the sensor
BEAM = "#FFE866"

ALT = ("A sketch from above, not to scale. A sodium lamp at the left lights a narrow slit. A lens makes the light "
       "a parallel beam that falls square on a grating. The first order leaves the grating at an angle, downwards "
       "to the right, into a camera, whose lens brings the beam to a point on the sensor. An inset shows what the "
       "camera records: two yellow peaks, the D2 line higher than the D1 line, with a dip between them. At the upper "
       "end of the grating, outside the beam, stands a grey card with a double arrow along the grating: it can slide "
       "across the grating and cover part of its lines.")


@figure("e3-12-predict", size=(W(0.8), 2.0), alt=ALT)
def predict(c):
    # the light: lamp to slit, slit to lens, parallel to the grating, then the first order into the camera
    c.polygon([(0.0, 0.0), (SX, 0.04), (SX, -0.04)], fill=BEAM, color=None, opacity=0.6, layer=FILL)
    c.polygon([(SX, 0.0), (LX, HB), (LX, -HB)], fill=BEAM, color=None, opacity=0.6, layer=FILL)
    c.polygon([(LX, HB), (GX, HB), (GX, -HB), (LX, -HB)], fill=BEAM, color=None, opacity=0.6, layer=FILL)
    a1, a2 = (GX, HB), (GX, -HB)
    b1 = CL + HB * math.cos(TH) * N
    b2 = CL - HB * math.cos(TH) * N
    c.polygon([a1, b1, F, b2, a2], fill=BEAM, color=None, opacity=0.6, layer=FILL)
    for y in (HB, -HB):
        c.segment((SX, 0.0), (LX, y), color="ink", width=style.CTRL)
        c.segment((LX, y), (GX, y), color="ink", width=style.CTRL)
    for a, b in ((a1, b1), (a2, b2)):
        c.segment(a, b, color="ink", width=style.CTRL)
        c.segment(b, F, color="ink", width=style.CTRL)
    c.arrow((LX + 0.25, 0.0), (LX + 0.6, 0.0), color="ink", width=style.CTRL)
    c.arrow(G + 0.45 * U, G + 0.8 * U, color="ink", width=style.CTRL)
    # the lamp and the slit
    lamp(c, (-0.05, 0.0), s=0.2, fill=SODIUM)
    for s in (1, -1):
        c.segment((SX, s * 0.05), (SX, s * 0.38), color="ink", width=2.0)
    c.text((-0.05, -0.32), "sodium lamp", pos="below", gap=1)
    c.text((SX, 0.38), "slit", pos="above", gap=2)
    # the lens
    lens(c, LX, 0.42)
    c.text((LX, 0.42), "lens", pos="above", gap=2)
    # the grating
    c.polygon([(GX - 0.035, -HG), (GX + 0.035, -HG), (GX + 0.035, HG), (GX - 0.035, HG)], fill="light",
              color="ink", width=style.CTRL)
    for y in np.linspace(-HG + 0.05, HG - 0.05, 12):
        c.segment((GX - 0.035, y), (GX + 0.035, y), color="ink", width=style.CONSTR)
    c.text((GX, -HG), "grating", pos="below", gap=2)
    # the card, outside the beam, and the way it slides
    c.polygon([(GX - 0.13, 0.36), (GX - 0.07, 0.36), (GX - 0.07, 0.95), (GX - 0.13, 0.95)], fill="muted!45",
              color="ink", width=style.CTRL)
    c.arrow((GX - 0.32, 0.45), (GX - 0.32, 0.9), color="ink", width=style.CTRL, both=True)
    c.text((GX - 0.1, 0.95), "card", pos="above", gap=2)
    # the camera: a body, its lens across the beam, the sensor
    def q(s, t):
        return CL + s * U + t * N
    c.polygon([q(-0.05, 0.42), q(0.7, 0.42), q(0.7, -0.42), q(-0.05, -0.42)], fill=None, color="ink",
              width=style.VECTOR)
    ts = np.linspace(-0.34, 0.34, 31)
    shape = [q(0.05 * (1 - (t / 0.34) ** 2) + 0.01, t) for t in ts] + \
            [q(-0.05 * (1 - (t / 0.34) ** 2) - 0.01, t) for t in ts[::-1]]
    c.polygon(shape, fill="#DCEBF5", color="ink", width=style.VECTOR)
    c.segment(q(0.55, 0.3), q(0.55, -0.3), color="ink", width=2.0)
    c.text(q(0.7, -0.42), "camera", pos="below", gap=2)
    # the inset: what the camera records
    fr = ph.Frame(c, (LS[0], LS[-1]), (0.0, 2.2), box=(4.15, 0.15, 5.55, 0.85))
    pts = fr.pts(LS, SPEC)
    c.path([fr(LS[0], 0), *pts, fr(LS[-1], 0)], color=None, closed=True, fill=SODIUM_FILL, layer=FILL)
    c.curve(pts, color="accent", width=style.CURVE)
    c.arrow(fr(LS[0], 0), fr(LS[-1], 0) + (0.12, 0), color="ink", width=style.AXIS)
    c.label(fr(LS[-1], 0) + (0.12, 0), r"\lambda", pos="right", gap=2)
    c.label(fr(D2, float(SPEC[_mx[0]])), r"\mathrm{D}_2", pos="above", gap=2)
    c.label(fr(D1, float(SPEC[_mx[1]])), r"\mathrm{D}_1", pos="above", gap=2)
    c.arrow(q(0.75, 0.0) + (0.05, 0.12), (4.55, 0.08), color="ink", width=style.CTRL, dash="dashed")
    c.text((0.6, -1.25), "not to scale", pos="right")
