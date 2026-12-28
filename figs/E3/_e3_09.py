"""E3, Chapter 9: the shared models and numbers of the figures of multiple-beam interference.

- stack(layers, ns, lam, lam0, n0, th0, pol): the reflectance R and the transmittance T of a stack of lossless films
  by the characteristic matrix of each layer, the model of the writer's calc.py and calc3.py (R_stack), here on
  arrays of the wavelength lam (nm). A layer (n, q) is q quarter waves thick at lam0 along the normal, d = q lam0 /
  (4 n); in it the light runs at the angle theta with n sin(theta) = n0 sin(th0), and the layer has the phase
  thickness ph = 2 pi n d cos(theta) / lam and the admittance Y = n cos(theta) (s) or n / cos(theta) (p). Its matrix
  is [[cos ph, i sin ph / Y], [i Y sin ph, cos ph]]; the product M of the layers from the side of the light, with
  (B, C) = M (1, Ys), gives r = (Y0 B - C)/(Y0 B + C), t = 2 Y0/(Y0 B + C), R = |r|^2 and T = (Ys / Y0) |t|^2.
  With no loss R + T = 1 (asserted to 1e-12).
- the interference filter of the chapter: N_H = 2.35 (titanium dioxide), N_L = 1.46 (silica), on glass N_S = 1.52,
  for LAM0 = 532 nm: air | (HL)^5 H | LL | H (LH)^5 | glass, 23 layers (FILTER, asserted). Along the normal its
  peak is at 532 nm with T = 0.957 and the full width at half height is 0.7355 nm, 0.74 nm in the text (asserted
  on a grid of 0.0005 nm, as calc2.py measures it, and by the interpolated width of fwhm).
- coef_F(R) = 4 R / (1 - R)^2, the coefficient of finesse (eq:fpi-airy); airy(delta, R) = 1 / (1 + F sin^2(delta/2)),
  the transmission of two lossless mirrors (eq:fpi-airy-lossless); finesse(R) = pi sqrt(R) / (1 - R)
  (eq:fpi-finesse).
- fwhm(x, y): the full width of the highest peak of y(x) at half its height, from the two crossings of the half
  height found by linear interpolation.
- part 2 (cavities): gain(x, width), the Gaussian gain curve of neon, peak 1 and full width `width` GHz at half
  height (1.5 GHz in the text); mirror(c, x, face, ...), a flat mirror drawn edge on, as in part 1.
"""

from __future__ import annotations

import math

import numpy as np

from _e3_07 import W  # noqa: F401


# ---------------------------------------------------------------------------------------------- the stack
def stack(layers, ns, lam, lam0, n0=1.0, th0=0.0, pol="s"):
    """(R, T) of the lossless stack `layers` [(n, quarter waves), ...] from the side of the light, between n0 and
    the substrate ns, at the wavelengths lam (nm, a number or an array), the angle th0 (radians) in n0."""
    lam = np.atleast_1d(np.asarray(lam, float))
    s0 = n0 * math.sin(th0)

    def adm(n):
        ct = math.sqrt(1 - (s0 / n) ** 2)
        return (n * ct if pol == "s" else n / ct), ct

    m00 = np.ones_like(lam, dtype=complex)
    m01 = np.zeros_like(lam, dtype=complex)
    m10 = np.zeros_like(lam, dtype=complex)
    m11 = np.ones_like(lam, dtype=complex)
    for n, q in layers:
        y, ct = adm(n)
        d = q * lam0 / (4 * n)
        ph = 2 * math.pi * n * d * ct / lam
        c, s = np.cos(ph), np.sin(ph)
        l00, l01, l10, l11 = c, 1j * s / y, 1j * y * s, c
        m00, m01, m10, m11 = (m00 * l00 + m01 * l10, m00 * l01 + m01 * l11,
                              m10 * l00 + m11 * l10, m10 * l01 + m11 * l11)
    ys, _ = adm(ns)
    y0, _ = adm(n0)
    b = m00 + m01 * ys
    cc = m10 + m11 * ys
    r = (y0 * b - cc) / (y0 * b + cc)
    t = 2 * y0 / (y0 * b + cc)
    return np.abs(r) ** 2, (ys / y0) * np.abs(t) ** 2


# ---------------------------------------------------------------------------------------------- the filter
N_H, N_L, N_S = 2.35, 1.46, 1.52
LAM0 = 532.0
FILTER = [(N_H, 1), (N_L, 1)] * 5 + [(N_H, 1)] + [(N_L, 2)] + [(N_H, 1)] + [(N_L, 1), (N_H, 1)] * 5
assert len(FILTER) == 23


def filter_T(lam, th0=0.0, pol="s"):
    """The transmission of the filter of the chapter at the wavelengths lam (nm)."""
    return stack(FILTER, N_S, lam, LAM0, th0=th0, pol=pol)[1]


def fwhm(x, y):
    """The full width at half height of the highest peak of y(x), by linear interpolation of the crossings."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    i = int(np.argmax(y))
    h = y[i] / 2
    j = i
    while y[j] >= h:
        j -= 1
    k = i
    while y[k] >= h:
        k += 1
    xl = x[j] + (h - y[j]) * (x[j + 1] - x[j]) / (y[j + 1] - y[j])
    xr = x[k - 1] + (h - y[k - 1]) * (x[k] - x[k - 1]) / (y[k] - y[k - 1])
    return xr - xl


_R, _T = stack(FILTER, N_S, np.linspace(400.0, 700.0, 301), LAM0)
assert np.all(np.abs(_R + _T - 1) < 1e-12)
_X = np.arange(531.0, 533.0 + 1e-9, 0.0005)
_Y = filter_T(_X)
FILTER_PEAK = float(_Y.max())
FILTER_FWHM = fwhm(_X, _Y)
_H = _X[_Y >= FILTER_PEAK / 2]
assert round(FILTER_PEAK, 3) == 0.957 and abs(float(_X[np.argmax(_Y)]) - LAM0) < 1e-6
assert round(float(_H[-1] - _H[0]), 4) == 0.7355 and round(FILTER_FWHM, 2) == 0.74


# ---------------------------------------------------------------------------------------------- two mirrors
def coef_F(R):
    return 4 * R / (1 - R) ** 2


def airy(delta, R):
    """I_t / I_0 of two lossless mirrors of reflectance R at the phase delta of one round trip (radians)."""
    return 1 / (1 + coef_F(R) * np.sin(np.asarray(delta, float) / 2) ** 2)


def finesse(R):
    return math.pi * math.sqrt(R) / (1 - R)


assert round(coef_F(0.04), 2) == 0.17 and round(coef_F(0.50), 1) == 8.0 and round(coef_F(0.90)) == 360
assert round(finesse(0.95), 1) == 61.2


# ---------------------------------------------------------------------------------------------- cavities (part 2)
C = 2.998e8                               # m/s, as in the text


def gain(x, width=1.5):
    """The gain curve of neon: a Gaussian of peak 1 and full width `width` (GHz) at half height, at the offset x
    (GHz) from the centre of the line."""
    return np.exp(-4 * math.log(2) * (np.asarray(x, float) / width) ** 2)


def mirror(c, x, face, mt=0.1, mh=0.9, y0=0.0):
    """A flat mirror seen edge on: a block of glass mt thick and mh high, centred at height y0, with its coated face
    (a thick line) at x, looking right (face = 1) or left (face = -1)."""
    from phb.figlib import style
    x0, x1 = (x - mt, x) if face > 0 else (x, x + mt)
    c.path([(x0, y0 - mh / 2), (x1, y0 - mh / 2), (x1, y0 + mh / 2), (x0, y0 + mh / 2)], color="ink",
           width=style.CTRL, fill="muted!30", closed=True)
    c.segment((x, y0 - mh / 2), (x, y0 + mh / 2), color="ink", width=2.0)


assert abs(float(gain(0.75)) - 0.5) < 1e-12
