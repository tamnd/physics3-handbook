"""E3, Chapter 4, fig:opi-opening.
(a) The view in the eyepiece of a telescope of f_o = 900 mm with an eyepiece of f_e = 25 mm (36 times), in apparent
degrees. Jupiter near opposition covers 47 arcsec, so 28 arcmin through the telescope; its four large moons lie in a
line on one possible night, each within its greatest elongation (Io 2.3', Europa 3.7', Ganymede 5.9', Callisto
10.3' as seen from the Earth, times 36), and between 1 and 6 degrees from the planet, as the text says (asserted).
The full Moon as the eye sees it (31') is drawn at the same scale below the field, with a bar of 1 degree.
(b) Not to scale, in drawing units: the objective of f_o = 6 at x = 0 and the eyepiece of f_e = 1.5 at 7.5, so the
small real image of the planet lies in the focal plane at x = 6. A parallel beam from the edge of the planet at the
angle TH meets there at the height -f_o TH, and leaves the eyepiece parallel at the larger angle f_o TH / f_e
(asserted); a beam from the middle of the planet, thin and grey, meets on the axis. Both beams cross at the exit
pupil, where the drawn eye of _e3_04 (scaled) has its pupil; the rays are drawn up to its cornea.
"""

import math

import numpy as np

from _e3_04 import (ELONG, IRIS_X, JUP_APP_ARCMIN, M_OPEN, MOON_ARCMIN, TEL_FE25, TEL_FO, W, axis, cornea_hit, eye,
                    leader, lens, ray, thin_image)
from phb.figlib import figure, style

assert (TEL_FO, TEL_FE25, M_OPEN) == (900, 25, -36)

# (a) apparent degrees through the telescope
R_JUP = JUP_APP_ARCMIN / 60 / 2
R_MOON = MOON_ARCMIN / 60 / 2
assert abs(2 * R_JUP - 0.47) < 0.01 and abs(2 * R_MOON - 0.52) < 0.01
MOONS = {"Io": (-1.20, -0.03), "Europa": (1.92, 0.04), "Ganymede": (-2.94, -0.05), "Callisto": (5.64, 0.07)}
for _n, (_x, _y) in MOONS.items():
    assert math.hypot(_x, _y) * 60 / abs(M_OPEN) < ELONG[_n] and 1.0 <= abs(_x) <= 6.0
FX, FY = 6.9, 0.85                        # the half-width and half-height of the field drawn

# (b) drawing units
FO, FE, TH = 6.0, 1.5, 0.1
XE = FO + FE
XP = XE + thin_image(XE, FE)
TH2 = FO * TH / FE
MP = -(XP - XE) / XE
HO, HE = 1.15, 1.35
X0 = -3.2
S_EYE = 0.1
YS = (0.9, 0.0, -0.9)
assert abs(XP - 9.375) < 1e-12 and abs(TH2 - 0.4) < 1e-12

ALT = ("Two panels. (a) The view in the eyepiece of a small telescope that magnifies 36 times: the disc of Jupiter, "
       "with two dark belts, and its four large moons as small dots nearly in a line, Ganymede and Io on the left, "
       "Europa and Callisto on the right, one to six degrees from the planet. Below the field, the full Moon as the "
       "eye sees it, at the same scale, is about as wide as the disc of Jupiter, and a bar shows 1 degree. (b) The "
       "rays through the telescope, not to scale. Parallel rays from Jupiter come in at a small angle; the objective, "
       "of focal length 900 millimetres, brings them to a small real image of the planet; the eyepiece, of focal "
       "length 25 millimetres, sends them on to the eye at a larger angle.")


def _disc(cx, cy, rx, ry, n=90):
    t = np.linspace(0.0, 2 * math.pi, n, endpoint=False)
    return [(cx + rx * math.cos(a), cy + ry * math.sin(a)) for a in t]


def _band(rx, ry, y0, y1, n=20):
    """The part of the ellipse x^2/rx^2 + y^2/ry^2 <= 1 between the heights y0 and y1."""
    ys = np.linspace(y0, y1, n)
    right = [(rx * math.sqrt(max(0.0, 1 - (y / ry) ** 2)), y) for y in ys]
    return right + [(-x, y) for x, y in right[::-1]]


def _view(c):
    c.polygon([(-FX, -FY), (FX, -FY), (FX, FY), (-FX, FY)], color="ink", width=style.CTRL)
    ry = 0.935 * R_JUP                    # Jupiter is flattened at the poles
    c.region(_disc(0.0, 0.0, R_JUP, ry), color="muted", k=0.85)
    for y0, y1 in ((0.05, 0.11), (-0.12, -0.05)):
        c.region(_band(R_JUP, ry, y0, y1), color="muted", k=0.5)
    c.polygon(_disc(0.0, 0.0, R_JUP, ry), color="ink", width=style.CTRL)
    c.text((0.0, -ry), "Jupiter", pos="below")
    for name, (x, y) in MOONS.items():
        c.point((x, y), r=1.7)
        c.text((x, y + 0.05), name, pos="above")
    # below the field: the full Moon to the eye, and a bar of 1 degree
    ym = -FY - 0.25 - R_MOON
    c.region(_disc(-FX + 0.3 + R_MOON, ym, R_MOON, R_MOON), color="muted", k=0.85)
    c.polygon(_disc(-FX + 0.3 + R_MOON, ym, R_MOON, R_MOON), color="ink", width=style.CTRL)
    c.text((-FX + 0.45 + 2 * R_MOON, ym), "the full Moon to the eye", pos="right")
    c.arrow((FX - 1.3, ym), (FX - 0.3, ym), color="ink", width=style.CTRL, both=True)
    c.label((FX - 1.3, ym), r"1^\circ", pos="left")


def _after(y, h):
    """The point on the eyepiece of the ray of the beam that meets the objective at y and the focal plane at h."""
    return np.array([XE, h + FE * (h - y) / FO])


def _rays(c):
    axis(c, X0 - 0.2, XP + 2.6)
    lens(c, 0.0, HO)
    lens(c, XE, HE)
    c.text((0.0, -HO), "objective", pos="below")
    c.text((XE, -HE), "eyepiece", pos="below")
    c.label((0.0, HO), r"f = 900\ \mathrm{mm}", pos="above")
    c.label((XE, HE), r"f = 25\ \mathrm{mm}", pos="above")
    x_eye = XP - IRIS_X * S_EYE
    P = eye(c, x0=x_eye, s=S_EYE)

    def to_eye(q, u):
        hit = cornea_hit(((q[0] - x_eye) / S_EYE, q[1] / S_EYE), u)
        return np.array(P(*hit))

    # the beam from the middle of the planet
    for y in (YS[0], YS[-1]):
        q = _after(y, 0.0)
        assert abs(q[1] - MP * y) < 1e-12            # it leaves parallel to the axis
        c.path([(X0, y), (0.0, y), tuple(q), tuple(to_eye(q, 0.0))], color="muted", width=style.CTRL)
    # the beam from the edge of the planet
    h = -FO * TH
    for y in YS:
        q = _after(y, h)
        assert abs(q[1] + (XP - XE) * TH2 - MP * y) < 1e-12
        ray(c, (X0, y - X0 * TH), (0.0, y), width=style.VECTOR, at=0.5)
        ray(c, (0.0, y), q, width=style.VECTOR, at=0.35)
        ray(c, q, to_eye(q, TH2), width=style.VECTOR, at=0.6)
    # the small real image in the focal plane
    c.arrow((FO, 0.0), (FO, h), color="ink", width=style.VECTOR)
    leader(c, (FO - 0.05, h - 0.05), (4.8, -1.3), "real image", "below")


@figure("e3-04-opening", size=(W(1.0), 3.4), panels=2, cols=1, share=False, alt=ALT)
def opening(a, b):
    _view(a)
    a.caption = "the view in the eyepiece"
    _rays(b)
    b.caption = "the rays in the telescope, not to scale"
