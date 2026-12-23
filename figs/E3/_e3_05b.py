"""E3, Chapter 5, part 2: the shared models, numbers and drawings of the figures of wave plates and of the sky.

The conventions of the text are those of _e3_05: the receiver looks into the beam, x to the right, y up;
E_x = E0x cos(wt), E_y = E0y cos(wt + delta). A plate with its fast axis along x has the Jones matrix
diag(1, e^{-i Gamma}) (eq:pol-plate-matrix), so for linear light at 45 degrees in front of it the y part lags by
Gamma behind it: delta = -Gamma, left handed (anticlockwise) for 0 < Gamma < 180 degrees.

- receiver_frame(c, ...): the x and y axes of the receiver, with "fast axis" and "slow axis" if asked;
- tip_path(c, delta, ...): the path of the tip for E0x = E0y = 1, with a dot at t = 0 and an arrow head a little
  later that points the way the tip goes (its sense is asserted against sense() of _e3_05); a double arrow line
  for linear light;
- cie(nm): the CIE 1931 2-degree colour matching functions by the analytic multi-lobe Gaussian fit of Wyman, Sloan
  and Shirley (2013), the same fit as _cie of figs/A1/_a1_05.py (copied here, since a figure of E3 imports only
  from figs/E3), good to a few percent: enough for a picture of a colour, not a colorimetric match;
- crossed(R, nm) = sin^2(pi R / lambda), the fraction that a plate of retardance R = |Delta n| d at 45 degrees
  passes between crossed polarizers (eq:pol-crossed-plate with Gamma = 2 pi R / lambda), and 1 - crossed between
  parallel ones;
- plate_rgb(R, parallel): the colour of the light that passes, for a source with equal power at every wavelength:
  the spectrum T(lambda) times the colour matching functions from 380 to 780 nm in steps of 5 nm, XYZ to linear sRGB
  (the matrix of IEC 61966-2-1), each channel divided by its value for T = 1 at every wavelength (so that the
  source itself is white, (1, 1, 1)), clipped to 0..1 and gamma encoded (asserted: black and white at R = 0);
- sky_P(gamma) = sin^2 gamma / (1 + cos^2 gamma), the degree of polarization of light scattered once
  (eq:pol-sky; P(60) = 0.60 and P(90) = 1 asserted), and PUST = 0.66 at 90 degrees, the largest value that
  Pust and Shaw measured at 450 nm [pust2008].
"""

from __future__ import annotations

import math

import numpy as np

from _e3_05 import W, sense, tip, unit  # noqa: F401


# ---------------------------------------------------------------------------------------------- the receiver's view
def receiver_frame(c, lo=-1.3, hx=1.62, hy=1.62, names=True):
    """The axes of the receiver: x to the right up to hx, y up to hy, both from lo. With names, "fast axis" below
    the tip of x and "slow axis" to the left of the tip of y; x then sits above its tip and y to its right."""
    from phb.figlib import style
    c.arrow((lo, 0.0), (hx, 0.0), color="ink", width=style.AXIS)
    c.arrow((0.0, lo), (0.0, hy), color="ink", width=style.AXIS)
    if names:
        c.label((hx, 0.0), "x", pos="above left", gap=2.0)
        c.label((0.0, hy), "y", pos="right", gap=2.5)
        c.text((hx, 0.0), "fast axis", pos="below left", gap=2.5)
        c.text((0.0, hy), "slow axis", pos="left", gap=3.0)
    else:
        c.label((hx, 0.0), "x", pos="below left", gap=2.0)
        c.label((0.0, hy), "y", pos="below right", gap=2.0)


def tip_path(c, delta, t_arrow=0.55, dt=0.32, r_dot=2.4):
    """The path of the tip for E0x = E0y = 1 and the phase delta (degrees). An ellipse or a circle gets a dot at
    t = 0 and an arrow head from t_arrow to t_arrow + dt; a line (sense 0) is drawn as a double arrow."""
    from phb.figlib import style
    s = sense(1.0, 1.0, delta)
    if s == 0:
        p = tip(1.0, 1.0, delta, 0.0)
        c.arrow(-p, p, color="accent", width=style.CURVE, both=True)
        return s
    wt = np.linspace(0, 2 * math.pi, 361)
    c.curve(tip(1.0, 1.0, delta, wt), closed=True)
    piece = tip(1.0, 1.0, delta, np.linspace(t_arrow, t_arrow + dt, 12))
    a, b = piece[0], piece[-1]
    assert np.sign(a[0] * b[1] - a[1] * b[0]) == s
    c.path(piece, color="accent", width=style.CURVE, arrow="->")
    c.point(tip(1.0, 1.0, delta, 0.0), r=r_dot, color="accent")
    return s


# ---------------------------------------------------------------------------------------------- colours
def cie(nm):
    """The CIE 1931 2-degree colour matching functions (x, y, z) at nm, by the multi-lobe Gaussian fit of Wyman,
    Sloan and Shirley (2013). Works on arrays."""
    nm = np.asarray(nm, float)

    def g(mu, s1, s2):
        return np.exp(-0.5 * ((nm - mu) / np.where(nm < mu, s1, s2)) ** 2)
    x = 1.056 * g(599.8, 37.9, 31.0) + 0.362 * g(442.0, 16.0, 26.7) - 0.065 * g(501.1, 20.4, 26.2)
    y = 0.821 * g(568.8, 46.9, 40.5) + 0.286 * g(530.9, 16.3, 31.1)
    z = 1.217 * g(437.0, 11.8, 36.0) + 0.681 * g(459.0, 26.0, 13.8)
    return np.stack([x, y, z], axis=-1)


# the peak of y-bar is 1 near 555 nm, as for the tables of the CIE (to the accuracy of the fit)
assert abs(float(cie(555.0)[1]) - 1.0) < 0.01

LAMS = np.arange(380.0, 781.0, 5.0)
CMF = cie(LAMS)
XYZ_TO_RGB = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]])
WHITE = XYZ_TO_RGB @ CMF.sum(axis=0)          # linear sRGB of the equal-power source
assert np.all(WHITE > 0)


def crossed(R, nm):
    """The fraction sin^2(pi R / lambda) that crossed polarizers pass, for a plate of retardance R (nm) at 45 deg."""
    return np.sin(math.pi * R / np.asarray(nm, float)) ** 2


def _encode(v):
    v = min(1.0, max(0.0, float(v)))
    return 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055


def plate_rgb(R, parallel=False):
    """The colour (r, g, b), each 0..1 and gamma encoded, of the light that passes a plate of retardance R (nm) at
    45 degrees between crossed polarizers (or parallel ones), for an equal-power source."""
    t = crossed(R, LAMS)
    if parallel:
        t = 1.0 - t
    lin = (XYZ_TO_RGB @ (CMF * t[:, None]).sum(axis=0)) / WHITE
    return tuple(_encode(v) for v in lin)


def hexcol(rgb):
    return "#" + "".join(f"{round(255 * v):02X}" for v in rgb)


assert plate_rgb(0.0) == (0.0, 0.0, 0.0)
assert all(abs(v - 1.0) < 1e-9 for v in plate_rgb(0.0, parallel=True))
_m, _g = plate_rgb(550.0), plate_rgb(550.0, parallel=True)
assert _m[1] == min(_m) and _g[1] == max(_g)          # magenta-like between crossed, greenish between parallel


# ---------------------------------------------------------------------------------------------- the sky
def sky_P(gamma):
    """The degree of polarization of light scattered once at the angle gamma (degrees), eq:pol-sky."""
    c2 = math.cos(math.radians(gamma)) ** 2
    return (1 - c2) / (1 + c2)


PUST = 0.66                                   # pust2008: the largest P in a clear sky, 450 nm, 90 deg from the Sun
assert round(sky_P(60), 2) == 0.60 and abs(sky_P(90) - 1) < 1e-12 and abs(sky_P(0)) < 1e-12
