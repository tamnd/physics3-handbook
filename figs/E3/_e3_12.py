"""E3, Chapter 12: the shared models and numbers of the figures of gratings (the writer's calc1.py, calc2.py and
calc3.py, on numpy arrays). No scipy. Wavelengths in nm.

- W(w): the width in inches of a figure at the fraction w of the text block (from _e3_10).
- sinc(b) = sin(b)/b with sinc(0) = 1, and sinc2(b) = sinc(b)^2 (from _e3_10).
- array_factor(phi, N): the factor of N slits, [sin(N phi/2) / (N sin(phi/2))]^2, with its limit 1 at
  phi = 2 pi m (the principal maxima), for a number or an array.
- phasor_sum(phi, N): the length of the sum of N unit phasors, each turned by phi from the one before, eq:grt-sum,
  |sin(N phi/2) / sin(phi/2)|, and N at phi = 2 pi m. Asserted for N = 6: 3.864 at 30 degrees, 0 at 60 degrees,
  1.414 at 90 degrees, and against the sum of the phasors themselves.
- pattern(u, N, a_d): the pattern of eq:grt-pattern, I/I_0, against u = d sin(theta)/lambda (sin theta in units of
  lambda/d), for N slits of width a = a_d d lit square on: sinc^2(pi a_d u) array_factor(2 pi u, N). The orders lie
  at whole u, where the factor of the array is 1 and I/I_0 is the envelope (asserted).
- order_share(m, a_d): the share of the order m of the order 0, eq:grt-order-share, sinc^2(pi m a_d); for a = d/4
  the orders 1, 2, 3 carry 0.81, 0.41 and 0.090, and the order 4 is missing (asserted).
- grating_sin(m, lam, d, theta_i): sin(theta_m) = sin(theta_i) + m lam/d, from eq:grt-equation (angles in
  degrees from the normal, positive towards +x).
- grating_angle(m, lam, d, theta_i): theta_m in degrees, or None when |sin(theta_m)| > 1 (no such order).
- orders(lam, d, theta_i): the list of (m, theta_m) of the orders that exist, m increasing.
  For 600 lines/mm and 632.8 nm (ex:grt-orders-600), asserted: square on 0, +-22.31, +-49.41 degrees and no third
  order; at 30 degrees the orders -3 to 1 at -39.72, -15.03, 6.91, 30.00, 61.60 degrees.
- D600 = 1e6/600 nm, the period of 600 lines/mm; HENE = 632.8 nm.
- D2 = 588.9950 nm and D1 = 589.5924 nm, the sodium D lines in air (calc1.py), 0.597 nm apart, with the weights
  W_D2 = 2 and W_D1 = 1 (D2 twice as bright as D1). NA_MID = 589.29 nm their mean; NA_R = mid/step = 986, so a
  grating needs N >= 987 lit lines in the first order (asserted).
- line(lam, lam0, R): the shape of one line through a grating of resolving power R (for the first order R = N),
  sinc^2(u) with u = pi R (lam - lam0)/lam0: its first zero lies lam0/R from the top.
- sodium(lam, R): the two D lines through that grating, 2 line(D2) + line(D1), in units of the D1 peak.
- gauss_line(lam, lam0, fwhm): a Gaussian of full width fwhm at half height, peak 1. GAUSS_AREA = the area under it
  for fwhm = 1, sqrt(pi/(4 ln 2)) = 1.0645; the area under line() is lam0/R.
- maxima(y): the indices of the local maxima of the samples y (strict on the left, a plateau counts once).
- blaze_eta(m, x): the share of the light in the order m of a blazed grating in the picture of one facet as a mirror,
  with x = lambda/lambda_B (alpha = 1/x): sinc^2(pi (m - alpha)). 1 for m = 1 at x = 1, 0 for the other orders
  there; the order 1 falls to one half at x = 0.693 and 1.795, BLAZE_HALF (by bisection, asserted; the text
  rounds them to 0.69 and 1.80).
- wl_lin(nm): a simple colour of a wavelength from 380 to 780 nm, the piecewise linear (r, g, b) of Bruton (1996),
  dimmed to 0.3 towards the ends of the range (from 420 down to 380 nm and from 700 up to 780 nm), black outside.
  wl_rgb(nm) = wl_lin(nm) ** 0.8, each 0..1, the display (sRGB) values of Bruton; wl_hex(nm) as "#RRGGBB".
  mix_rgb(nms, gain): the additive mix of the colours of the wavelengths nms (a list), sum of wl_lin times gain,
  each channel clipped at 1, then ** 0.8.
- SODIUM: the hex colour of 589.3 nm; SODIUM_FILL, a light tint of it (0.55 white), for fills under curves.
- tint_hex(rgb, k): a colour (r, g, b) mixed with white, k the share of white, as "#RRGGBB".
- The instrument kernel of part 2 (the writer's calc9.py). kernel(h, s, z, p, half=3.0): the line shape of a
  spectrometer on a grid of step h (nm), x = k h for |x| <= half: a rectangle of full width s (the image of the slit),
  convolved with a rectangle of full width p (one pixel), convolved with [sin(pi x/z)/(pi x/z)]^2 (the pupil, first
  zero at z), cut at +-half and normalised to area 1 (sum times h = 1). The two rectangles make an exact trapezoid;
  the pupil is convolved on a grid at most 0.0005 nm fine and sampled back at h. Returns (x, k).
  LAB_K = (s, z, p) = (0.222, 0.112, 0.1485) nm, the lab spectrometer; A1_K = (1.047, 0.184, 0.2445) nm, the
  spectroscope of A1. smooth(f, h, s, z, p): the samples f (step h) convolved with the kernel, divided at the ends
  by the part of the kernel that falls inside (as calc9.py), so the caller should pass data that reach about 1.5 nm
  beyond the plotted window. conv_same(a, b): np.convolve(a, b, "same") done by the FFT, for long arrays.
- eq_width(lam, f, a, b): the equivalent width (nm), the area between 1 and the flux f over a <= lam < b, by the
  trapezoids of calc9.py.
- solar(lo, hi, h=0.0005): the residual flux of the Sun on a uniform grid from lo to hi (nm, air) of step h: the full
  0.0005 nm step of windows.csv (window "Na D") from 588.7 to 589.9 nm, and atlas.csv (0.01 nm boxes) linearly
  interpolated outside it (data/A1/solar-spectrum, Kurucz 2005). Returns (lam, f).
- lamp(name): the lines of a lamp from 380 to 700 nm in air, from the NIST tables of data/ (Kramida 2026), as a list
  of (wavelength in nm, intensity): "H" the Balmer lines of Q1/nist-h-lines, "He" and "Na" the He I and Na I lines of
  A1/nist-lines, "Hg" the Hg I lines of Q1/nist-hg-lines (intensity 300 or more). The observed wavelength, or the
  Ritz one where none is observed; the intensity with its letters and stars dropped ("500*" is 500).
"""

from __future__ import annotations

import math
from pathlib import Path

import numpy as np

from _e3_07 import hexcol
from _e3_10 import W, root, sinc, sinc2  # noqa: F401

D600 = 1e6 / 600
HENE = 632.8
D2, D1 = 588.9950, 589.5924
W_D2, W_D1 = 2.0, 1.0
NA_MID = (D1 + D2) / 2
NA_STEP = D1 - D2
NA_R = NA_MID / NA_STEP
GAUSS_AREA = math.sqrt(math.pi / (4 * math.log(2)))


def array_factor(phi, N):
    """[sin(N phi/2)/(N sin(phi/2))]^2, 1 at phi = 2 pi m."""
    phi = np.asarray(phi, float)
    den = N * np.sin(phi / 2)
    near = np.abs(den) < 1e-9
    out = np.ones_like(phi)
    out[~near] = (np.sin(N * phi[~near] / 2) / den[~near]) ** 2
    return out if out.ndim else float(out)


def phasor_sum(phi, N):
    """|sin(N phi/2)/sin(phi/2)|, N at phi = 2 pi m."""
    return N * math.sqrt(float(array_factor(phi, N)))


def pattern(u, N, a_d):
    """I/I_0 of eq:grt-pattern at u = d sin(theta)/lambda, for N slits of width a_d d."""
    u = np.asarray(u, float)
    out = sinc2(np.pi * a_d * u) * array_factor(2 * np.pi * u, N)
    return out if np.ndim(out) else float(out)


def order_share(m, a_d):
    return float(sinc2(math.pi * m * a_d))


def grating_sin(m, lam, d, theta_i=0.0):
    return math.sin(math.radians(theta_i)) + m * lam / d


def grating_angle(m, lam, d, theta_i=0.0):
    """theta_m in degrees by eq:grt-equation, or None when |sin theta_m| > 1."""
    s = grating_sin(m, lam, d, theta_i)
    if abs(s) > 1:
        return None
    return math.degrees(math.asin(s))


def orders(lam, d, theta_i=0.0):
    out = []
    top = int(2 * d / lam) + 2
    for m in range(-top, top + 1):
        t = grating_angle(m, lam, d, theta_i)
        if t is not None:
            out.append((m, t))
    return out


def line(lam, lam0, R):
    return sinc2(np.pi * R * (np.asarray(lam, float) - lam0) / lam0)


def sodium(lam, R):
    return W_D2 * line(lam, D2, R) + W_D1 * line(lam, D1, R)


def gauss_line(lam, lam0, fwhm):
    s = fwhm / (2 * math.sqrt(2 * math.log(2)))
    return np.exp(-((np.asarray(lam, float) - lam0) / s) ** 2 / 2)


def maxima(y):
    y = np.asarray(y, float)
    return list(np.where((y[1:-1] > y[:-2]) & (y[1:-1] >= y[2:]))[0] + 1)


def blaze_eta(m, x):
    """The share of the order m at x = lambda/lambda_B, sinc^2(pi (m - 1/x))."""
    return sinc2(np.pi * (m - 1 / np.asarray(x, float)))


# ---------------------------------------------------------------------------------------------- colour
def wl_lin(nm):
    """The (r, g, b) of Bruton (1996) before his gamma, dimmed towards the ends; black outside 380 to 780 nm."""
    w = float(nm)
    if w < 380 or w > 780:
        return (0.0, 0.0, 0.0)
    if w < 440:
        r, g, b = (440 - w) / 60, 0.0, 1.0
    elif w < 490:
        r, g, b = 0.0, (w - 440) / 50, 1.0
    elif w < 510:
        r, g, b = 0.0, 1.0, (510 - w) / 20
    elif w < 580:
        r, g, b = (w - 510) / 70, 1.0, 0.0
    elif w < 645:
        r, g, b = 1.0, (645 - w) / 65, 0.0
    else:
        r, g, b = 1.0, 0.0, 0.0
    if w < 420:
        k = 0.3 + 0.7 * (w - 380) / 40
    elif w > 700:
        k = 0.3 + 0.7 * (780 - w) / 80
    else:
        k = 1.0
    return (k * r, k * g, k * b)


def wl_rgb(nm):
    return tuple(v ** 0.8 for v in wl_lin(nm))


def wl_hex(nm):
    return hexcol(wl_rgb(nm))


def mix_rgb(nms, gain=1.0):
    s = np.zeros(3)
    for w in nms:
        s += np.asarray(wl_lin(w))
    s = np.clip(gain * s, 0.0, 1.0)
    return tuple(float(v) ** 0.8 for v in s)


def tint_hex(rgb, k):
    return hexcol(tuple(v + (1 - v) * k for v in rgb))


SODIUM = wl_hex(NA_MID)
SODIUM_FILL = tint_hex(wl_rgb(NA_MID), 0.55)

LAB_K = (0.222, 0.112, 0.1485)
A1_K = (1.047, 0.184, 0.2445)
SOLAR = Path(__file__).resolve().parents[2] / "data" / "A1" / "solar-spectrum" / "extract"


def conv_same(a, b):
    """np.convolve(a, b, mode="same") by the FFT (b of odd length, centred)."""
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    n = len(a) + len(b) - 1
    m = 1 << (n - 1).bit_length()
    full = np.fft.irfft(np.fft.rfft(a, m) * np.fft.rfft(b, m), m)[:n]
    c = (len(b) - 1) // 2
    return full[c:c + len(a)]


def kernel(h, s, z, p, half=3.0):
    """The instrument kernel on the grid x = k h, |x| <= half: rect(s) * rect(p) * sinc^2(pi x/z), area 1."""
    m = max(1, math.ceil(h / 0.0005 - 1e-9))
    hf = h / m
    n = int(round(half / h)) * m
    xf = np.arange(-n, n + 1) * hf
    lo, hi = abs(s - p) / 2, (s + p) / 2
    ax = np.abs(xf)
    trap = np.where(ax <= lo, min(s, p), np.clip(hi - ax, 0.0, None))
    pup = sinc2(np.pi * xf / z)
    kf = conv_same(trap, pup)
    x, k = xf[::m], kf[::m]
    return x, k / (np.sum(k) * h)


def smooth(f, h, s, z, p, half=3.0):
    """The samples f (step h) through the kernel, normalised at the ends by the part of the kernel inside."""
    _, k = kernel(h, s, z, p, half)
    f = np.asarray(f, dtype=float)
    return conv_same(f, k) / conv_same(np.ones_like(f), k)


def eq_width(lam, f, a, b):
    """The area between 1 and f over a <= lam < b (nm), trapezoids."""
    lam, f = np.asarray(lam), np.asarray(f)
    w = (lam[:-1] >= a) & (lam[:-1] < b)
    return float(np.sum((1 - (f[:-1] + f[1:]) / 2)[w] * np.diff(lam)[w]))


def _rows(path):
    """The rows of a csv of data/, without the comment lines and the header."""
    with open(path, encoding="utf-8") as fh:
        rows = [ln.strip().split(",") for ln in fh if ln.strip() and not ln.startswith("#")]
    return rows[1:]


def solar(lo, hi, h=0.0005):
    """The residual flux of the Sun from lo to hi (nm) at the step h: windows.csv (Na D) inside 588.7 to 589.9,
    atlas.csv interpolated outside."""
    at = np.array([(float(r[0]), float(r[1])) for r in _rows(SOLAR / "atlas.csv")])
    wi = np.array([(float(r[1]), float(r[2])) for r in _rows(SOLAR / "windows.csv") if r[0] == "Na D"])
    n = int(round((hi - lo) / h))
    lam = lo + h * np.arange(n + 1)
    f = np.interp(lam, at[:, 0], at[:, 1])
    inside = (lam >= wi[0, 0] - 1e-9) & (lam <= wi[-1, 0] + 1e-9)
    f[inside] = np.interp(lam[inside], wi[:, 0], wi[:, 1])
    return lam, f


DATA = Path(__file__).resolve().parents[2] / "data"
_LAMPS = {"H": ("Q1/nist-h-lines/extract/h-lines.csv", 3, 5, 7), "He": ("A1/nist-lines/extract/lines.csv", 1, 3, 4),
          "Na": ("A1/nist-lines/extract/lines.csv", 1, 3, 4), "Hg": ("Q1/nist-hg-lines/extract/hg-lines.csv", 0, 2, 3)}


def lamp(name):
    """The lines (nm in air, intensity) of the lamp `name` from 380 to 700 nm, from the NIST tables of data/."""
    rel, iw, ir, ii = _LAMPS[name]
    out = []
    for r in _rows(DATA / rel):
        if (name == "H" and (r[0] != "Balmer" or r[6] != "air")) or (name in ("He", "Na") and r[0] != name + " I"):
            continue
        wl = float(r[iw] or r[ir])
        digits = "".join(ch for ch in r[ii] if ch.isdigit())
        if 380.0 <= wl <= 700.0 and digits:
            out.append((wl, float(digits)))
    return sorted(out)


# ---------------------------------------------------------------------------------------------- checks
assert abs(array_factor(2 * math.pi * 3, 20) - 1) < 1e-12 and array_factor(0.0, 5) == 1.0
assert [round(phasor_sum(math.radians(p), 6), 3) for p in (0, 30, 60, 90)] == [6.0, 3.864, 0.0, 1.414]
for _p in (30, 60, 90):
    _z = sum(complex(math.cos(math.radians(_p * k)), math.sin(math.radians(_p * k))) for k in range(6))
    assert abs(abs(_z) - phasor_sum(math.radians(_p), 6)) < 1e-12
assert all(abs(pattern(m, 20, 0.25) - order_share(m, 0.25)) < 1e-12 for m in range(-5, 6))
assert [round(order_share(m, 0.25), 2) for m in (1, 2)] == [0.81, 0.41] and round(order_share(3, 0.25), 3) == 0.090
assert order_share(4, 0.25) < 1e-30
assert round(HENE / D600, 5) == 0.37968
assert [(m, round(t, 2)) for m, t in orders(HENE, D600)] == [(-2, -49.41), (-1, -22.31), (0, 0.0), (1, 22.31),
                                                             (2, 49.41)]
assert [(m, round(t, 2)) for m, t in orders(HENE, D600, 30.0)] == [(-3, -39.72), (-2, -15.03), (-1, 6.91),
                                                                   (0, 30.0), (1, 61.6)]
assert grating_angle(3, HENE, D600) is None and grating_angle(2, HENE, D600, 30.0) is None
assert round(NA_STEP, 3) == 0.597 and round(NA_R) == 986 and math.ceil(NA_R) == 987
assert abs(line(D2 + D2 / 2000, D2, 2000)) < 1e-20
_l = np.linspace(D2 - 60, D2 + 60, 2400001)
assert abs(np.sum(line(_l, D2, 2000)) * (_l[1] - _l[0]) - D2 / 2000) < 2e-3 * D2 / 2000
assert abs(np.sum(gauss_line(_l, D2, 1.0)) * (_l[1] - _l[0]) - GAUSS_AREA) < 1e-9
assert abs(blaze_eta(1, 1.0) - 1) < 1e-15 and blaze_eta(0, 1.0) < 1e-30 and blaze_eta(-1, 1.0) < 1e-30
BLAZE_HALF = (root(lambda x: float(blaze_eta(1, x)) - 0.5, 0.5, 1.0),
              root(lambda x: float(blaze_eta(1, x)) - 0.5, 1.0, 2.5))
assert [round(x, 3) for x in BLAZE_HALF] == [0.693, 1.795] and [round(x, 2) for x in BLAZE_HALF] == [0.69, 1.80]
assert maxima([0, 1, 0, 2, 2, 1]) == [1, 3]
assert wl_rgb(600)[0] == 1.0 and 0 < wl_rgb(600)[1] < 1 and wl_rgb(600)[2] == 0.0
assert wl_lin(300) == (0.0, 0.0, 0.0) and wl_rgb(650) == (1.0, 0.0, 0.0)
for _K in (LAB_K, A1_K):
    _x, _k = kernel(0.001, *_K)
    assert abs(np.sum(_k) * 0.001 - 1) < 1e-12 and np.allclose(_k, _k[::-1]) and _k[len(_k) // 2] > 0.999 * _k.max()
    assert abs(np.sum(kernel(0.01, *_K)[1]) * 0.01 - 1) < 1e-12
assert abs(eq_width([0.0, 1.0, 2.0], [0.0, 0.0, 1.0], 0.0, 2.0) - 1.5) < 1e-12
assert np.allclose(conv_same([1.0, 2.0, 3.0, 4.0], [1.0, 0.5, 0.25]), np.convolve([1, 2, 3, 4], [1, 0.5, 0.25], "same"))
