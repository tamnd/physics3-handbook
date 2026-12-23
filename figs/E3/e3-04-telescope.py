"""E3, Chapter 4, fig:opi-telescope. Not to scale, in drawing units: the objective of f_o = 6 at x = 0, the eyepiece
of f_e = 1.5 at f_o + f_e = 7.5, so the focal planes meet at x = 6.
A parallel beam at the angle theta = 0.12 below the axis (rays at the heights 1, 0 and -1 on the objective) meets in
the focal plane at the height -f_o theta, and leaves the eyepiece parallel at the angle theta' = f_o theta / f_e = 0.48
above the axis (thin lenses, asserted). The beam along the axis (thin, grey) meets at the focal point. Both beams
cross the axis at the exit pupil E, the image of the objective made by the eyepiece, 1.875 behind it (thin_image,
asserted); E is drawn as a short bar of the size of that image.
"""

import numpy as np

from _e3_04 import W, axis, lens, mark, ray, thin_image
from phb.figlib import figure, style

FO, FE, TH = 6.0, 1.5, 0.12
XE = FO + FE
XP = XE + thin_image(XE, FE)
TH2 = FO * TH / FE
MP = -(XP - XE) / XE                      # the magnification of the objective into E
HO, HE = 1.15, 1.4
X0 = -3.0
assert abs(XP - 9.375) < 1e-12 and abs(TH2 - 0.48) < 1e-12

ALT = ("A refracting telescope, not to scale. A parallel beam from a far point comes down at the small angle theta to "
       "the axis. The objective brings it to a point in the focal plane, at the height f o theta below the axis. "
       "The rays spread to the eyepiece, which sends them out parallel again, going up at the larger angle theta "
       "prime. A beam along the axis, drawn thin, meets at the focal point. Both beams cross the axis at the exit "
       "pupil E behind the eyepiece.")


def _after(y, h):
    """The point on the eyepiece of the ray of the beam that meets the objective at y and the focal plane at h."""
    return np.array([XE, h + FE * (h - y) / FO])


@figure("e3-04-telescope", size=(W(1.0), 1.7), alt=ALT)
def telescope(c):
    axis(c, X0 - 0.2, XP + 2.0)
    lens(c, 0.0, HO)
    lens(c, XE, HE)
    c.text((0.0, -HO), "objective", pos="below")
    c.text((XE, -HE), "eyepiece", pos="below")
    c.segment((FO, -1.45), (FO, 1.35), color="muted", width=style.CONSTR, dash="dashed")
    c.text((FO, 1.35), "focal plane", pos="above")
    # the beam along the axis
    for y in (1.0, -1.0):
        q = _after(y, 0.0)
        c.path([(X0, y), (0.0, y), tuple(q), (XP + 0.4, q[1])], color="muted", width=style.CTRL)
        assert abs(q[1] - MP * y) < 1e-12
    # the oblique beam
    h = -FO * TH
    for y in (1.0, 0.0, -1.0):
        q = _after(y, h)
        p_e = q + (XP - XE) * np.array([1.0, TH2])
        assert abs(p_e[1] - MP * y) < 1e-12
        ray(c, (X0, y - X0 * TH), (0.0, y), width=style.VECTOR, at=0.5)
        ray(c, (0.0, y), q, width=style.VECTOR, at=0.35)
        end = q + (XP + 1.6 - XE) * np.array([1.0, TH2])
        ray(c, q, end, width=style.VECTOR, at=0.75)
    # theta at the objective, theta' at E
    r = 60.0
    mark(c, (0.0, 0.0), (-1.0, 0.0), (X0, -X0 * TH), None, r=r)
    s = 1.0 / 0.36                          # drawing units per inch, about
    c.label((-r / 72.0 * s, r / 72.0 * s * TH), r"\theta", pos="above right")
    mark(c, (XP, 0.0), (XP + 1.0, 0.0), (XP + 1.0, TH2), r"\theta'", r=26.0)
    # f_o theta in the focal plane
    c.arrow((FO, 0.0), (FO, h), color="ink", width=style.CTRL, both=True)
    c.label((FO, h / 2), r"f_\mathrm{o}\theta", pos="right")
    # the exit pupil
    c.segment((XP, MP), (XP, -MP), color="ink", width=2.0)
    c.label((XP, -MP + 0.05), "E", pos="above left", math=True)
