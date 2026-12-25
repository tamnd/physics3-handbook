"""E3, Chapter 8, fig:coh-ftir. The layout of a Fourier transform infrared spectrometer (FTIR), seen from above, not to
scale, drawn in the manner of e3-07-michelson (a).

Light from a hot source (a glowing lamp) spreads to a collimating lens, which sends a parallel beam (the shaded band,
half width 0.25) to the beam splitter, a glass plate at 45 degrees with its metal layer on the face away from the
source. Half goes up to the fixed mirror and half on to the moving mirror (a double arrow marks its move); both come
back to the layer and go down together through the sample to the detector. As in e3-07-michelson, the beams out and
back are drawn a little apart (by 2 E) and the reflections are computed at the plane of the layer, x - y = K.

A small laser (a box above the input beam) sends its beam down to a small mirror in the input beam, which turns it
along the beam (0.17 above its axis) through the same interferometer; the laser beam is dashed. Below the beam
splitter a second small mirror picks the laser beam out to its own small detector, whose fringes count the move of
the mirror. Both detectors are wired to the computer, which turns the interferogram into a spectrum.
"""

import math

import numpy as np

from _e3_06 import lamp
from _e3_07 import W, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

E = 0.06                    # half the drawn gap between a beam out and the same beam back
HB = 0.25                   # the half width of the infrared beam
HP, TP = 0.48, 0.09         # half the length and the thickness of the beam splitter
XS, XL = -3.0, -2.25        # the source and the lens
XM2, YM1 = 1.9, 1.35        # the moving and the fixed mirror
XLZ, YLZ, LZ = -1.45, 0.8, 0.17      # the laser (x, the top of its box) and its offset in the beam
YP, YS, YD = -0.62, -1.02, -1.5      # the pick-off mirror, the sample and the detector
XLD = 1.9                   # the detector of the laser and the computer
NRM = np.array([1.0, -1.0]) / math.sqrt(2)
TAN = np.array([1.0, 1.0]) / math.sqrt(2)
K = TP / 2 * math.sqrt(2)   # the layer is the line x - y = K
assert np.dot(np.array([XS, 0.0]), NRM) < 0     # the source is on the other side of the plate from the layer
# the band fits on the plate: its edges meet the layer at x - K = +-HB, within the half length of the plate
assert HB * math.sqrt(2) < HP


def plate(c, centre):
    centre = np.asarray(centre, float)
    a, b = centre - HP * TAN, centre + HP * TAN
    h = TP / 2 * NRM
    pts = [a - h, b - h, b + h, a + h]
    c.region(pts, color="muted", k=0.7)
    c.polygon(pts, color="ink", width=style.CTRL)
    c.segment(a + h, b + h, color="ink", width=2.0)


def small_mirror(c, p, along):
    """A small flat mirror at p, along the direction `along`."""
    u = np.asarray(along, float) / np.linalg.norm(along)
    p = np.asarray(p, float)
    c.segment(p - 0.09 * u, p + 0.09 * u, color="ink", width=1.6)


def box(c, x0, y0, x1, y1, fill="muted!45"):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.CTRL, fill=fill)


ALT = ("A plan of a Fourier transform infrared spectrometer, not to scale. On the left a hot lamp, the source, sends "
       "light to a lens that makes a parallel beam, drawn as a shaded band. The beam meets the beam splitter, a glass "
       "plate at 45 degrees. Half goes up to the fixed mirror and back; half goes on to the moving mirror on the "
       "right and back, and a double arrow there shows that this mirror moves along the beam. The returning beams "
       "go down together through the sample to the detector. A small laser above the input beam sends a dashed beam "
       "down to a small mirror that turns it into the infrared beam, so that it crosses the same interferometer. "
       "Below the beam splitter a second small mirror sends the laser beam to the right to its own small detector. "
       "Wires join both detectors to a box marked computer.")


@figure("e3-08-ftir", size=(W(1.0), 2.85), alt=ALT)
def ftir(c):
    # ------------------------------------------------------------------------------------- the infrared beam
    c.region([(XS + 0.12, 0.0), (XL, HB), (XL, -HB)], color="accent", k=0.8)
    c.region([(XL, -HB), (XM2, -HB), (XM2, HB), (XL, HB)], color="accent", k=0.8)
    c.region([(K - HB, YD + 0.06), (K + HB, YD + 0.06), (K + HB, YM1), (K - HB, YM1)], color="accent", k=0.8)
    xo, xb = E + K, -E + K          # the arm of the fixed mirror: out and back
    ray(c, (XS + 0.18, 0.0), (XL - 0.1, 0.0), at=0.6, width=style.VECTOR)
    ray(c, (XL + 0.1, E), (xo, E), at=0.45, width=style.VECTOR)
    ray(c, (xo, E), (XM2, E), at=0.6, width=style.VECTOR)
    ray(c, (XM2, -E), (xb, -E), at=0.4, width=style.VECTOR)
    ray(c, (xo, E), (xo, YM1), at=0.6, width=style.VECTOR)
    ray(c, (xb, YM1), (xb, -E), at=0.5, width=style.VECTOR)
    ray(c, (xb, -E), (xb, YS + 0.07), at=0.5, width=style.VECTOR)
    ray(c, (xb, YS - 0.07), (xb, YD + 0.06), at=0.6, width=style.VECTOR)
    # ------------------------------------------------------------------------------------- the laser beam
    xl = LZ + K                      # where the laser beam meets the layer
    las = dict(color="ink", width=style.CTRL, dash="dashed")
    c.segment((XLZ, YLZ - 0.42), (XLZ, LZ), **las)
    c.segment((XLZ, LZ), (XM2, LZ), **las)
    c.segment((xl, LZ), (xl, YM1), **las)
    c.segment((xl, LZ), (xl, YP), **las)
    c.segment((xl, YP), (XLD - 0.1, YP), **las)
    small_mirror(c, (XLZ, LZ), (1, -1))
    small_mirror(c, (xl, YP), (1, -1))
    box(c, XLZ - 0.09, YLZ - 0.42, XLZ + 0.09, YLZ, fill="ink!70")
    # ------------------------------------------------------------------------------------- the parts
    lamp(c, (XS, 0.0), s=0.15, up=(0.0, 1.0), fill="accent!45")
    ts = np.linspace(-1, 1, 25)
    lens = [(XL - 0.07 * (1 - t * t), 0.36 * t) for t in ts] + [(XL + 0.07 * (1 - t * t), 0.36 * t) for t in ts[::-1]]
    c.region(lens, color="muted", k=0.6)
    c.polygon(lens, color="ink", width=style.CTRL)
    plate(c, (0.0, 0.0))
    ph.surface(c, (XM2, -0.42), (XM2, 0.42))
    ph.surface(c, (K + 0.42, YM1), (K - 0.42, YM1))
    c.arrow((XM2 + 0.22, 0.0), (XM2 + 0.72, 0.0), width=style.VECTOR, both=True)
    sample = [(K - 0.4, YS - 0.07), (K + 0.4, YS - 0.07), (K + 0.4, YS + 0.07), (K - 0.4, YS + 0.07)]
    c.polygon(sample, color="ink", width=style.CTRL, fill="muted!35")
    box(c, K - 0.3, YD - 0.14, K + 0.3, YD + 0.06, fill="ink!70")
    box(c, XLD - 0.1, YP - 0.1, XLD + 0.1, YP + 0.1, fill="ink!70")
    c.rounded_rect(XLD - 0.55, YD - 0.25, XLD + 0.55, YD + 0.2, 0.06, color="ink", width=style.VECTOR,
                   fill="white")
    c.segment((K + 0.3, YD - 0.04), (XLD - 0.55, YD - 0.04), color="ink", width=style.CTRL)
    c.segment((XLD, YP - 0.1), (XLD, YD + 0.2), color="ink", width=style.CTRL)
    # ------------------------------------------------------------------------------------- the labels
    c.text((XS, -0.28), "source", pos="below", gap=2)
    c.text(-HP * TAN, "beam splitter", pos="below left", gap=1)
    c.text((K + 0.45, YM1), "fixed mirror", pos="right", gap=4)
    c.text((XM2, 0.42), "moving mirror", pos="above", gap=3)
    c.text((XLZ - 0.09, YLZ - 0.21), "laser", pos="left", gap=3)
    c.text((K + 0.4, YS), "sample", pos="right", gap=3)
    c.text((K - 0.3, YD - 0.04), "detector", pos="left", gap=3)
    c.text((XLD, YD - 0.025), "computer", pos="center")
