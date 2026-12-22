"""A1, Chapter 5: the shared numbers and tools of the figures of Spectra."""

import csv
import math
import os

import numpy as np

# A1 chapter 5, section 06, the lab (part D)
#
# The model of lab:spc-dvd-spectroscope. A piece of DVD with the track spacing LAB_D stands across the end of a tube;
# the light of the slit meets it at the angle LAB_ALPHA to its normal, and the phone looks straight through it along
# the normal. The camera is the model phone of the lab of chapter 6: a pinhole camera with photos LAB_W pixels wide
# and a focal length of LAB_F pixels. The first order of the wavelength lambda leaves at the angle theta from the
# normal, on the side the light comes from, with lambda = d (sin alpha + sin theta) (eq:spc-lab-oblique), and lands
# at the pixel X = LAB_X0 + LAB_F tan theta.
#
# The readings are simulated: the model pixel of each line plus a reading error drawn from a normal distribution of
# LAB_SIG pixel (numpy default_rng(LAB_SEED), in the order of lab_simulate), rounded to whole pixels.
#
# lab_colour is the colour of a wavelength for the strips of the lab figures. It points at _lab_wl_rgb, a copy of
# wl_rgb of figs/Q1/_q1_01.py; to use one colour helper for the whole chapter, point it at that helper here.

_LAB_ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))

LAB_D = 740.0             # nm, the track spacing of a DVD (as in lab:cri-phone-spectrometer of Q1)
LAB_ALPHA = 45.0          # degrees, the angle of the light from the slit to the normal of the DVD
LAB_F = 3000.0            # px, the focal length of the model camera (as in the lab of chapter 6)
LAB_W = 4000.0            # px, the width of a photo
LAB_X0 = 2000.0           # px, the pixel of the axis of the camera
LAB_FWHM = 4.0            # px, the width of the image of the slit at half its height
LAB_SIG = 1.0             # px, the reading error of a line
LAB_SEED = 2026
LAB_SKY_T = 5800.0        # K, the temperature of the blackbody of the model of the light of the Sun
# The simulated readings (px) of the sample record and of the exercise, from lab_simulate():
HG_READ = (1512, 1643, 2091, 2220, 2228)     # the five mercury lines of LAB_HG
NA_READ = 2268                               # the peak of the low-pressure sodium lamp
LED_READ = 1710                              # the blue peak of the white LED
SKY_READ = {"F": 1850, "b": 1974, "D": 2268, "C": 2549}   # dips of the daylight
HE_READ = (1690, 1912, 2262, 2598)           # the helium lamp of the exercise, lines of LAB_HE


def _lab_rows(*parts) -> list[dict]:
    """The rows of a CSV extract under data/ (comment lines start with #), as dictionaries of strings."""
    with open(os.path.join(_LAB_ROOT, "data", *parts), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(ln for ln in fh if not ln.startswith("#")))


def _lab_lines(spectrum: str) -> list[float]:
    return [float(r["obs_wl_air_nm"]) for r in _lab_rows("A1", "nist-lines", "extract", "lines.csv")
            if r["spectrum"] == spectrum]


# Wavelengths in air (nm) from the NIST ASD: mercury (data/Q1/nist-hg-lines), sodium and helium (data/A1/nist-lines),
# the Balmer lines of hydrogen (data/Q1/nist-h-lines)
LAB_HG = tuple(float(r["obs_wl_air_nm"]) for r in _lab_rows("Q1", "nist-hg-lines", "extract", "hg-lines.csv")
               if r["obs_wl_air_nm"] in ("404.6565", "435.8335", "546.0750", "576.9610", "579.0670"))
LAB_NA = tuple(_lab_lines("Na I"))                       # D2, D1
LAB_HE = tuple(w for w in _lab_lines("He I") if 440 < w < 680)   # 447.1, 501.6, 587.6, 667.8
_BALMER = {int(r["n_upper"]): float(r["obs_wl_nm"]) for r in _lab_rows("Q1", "nist-h-lines", "extract", "h-lines.csv")
           if r["series"] == "Balmer"}
LAB_HALPHA, LAB_HBETA = _BALMER[3], _BALMER[4]
assert [round(w, 2) for w in LAB_HG] == [404.66, 435.83, 546.08, 576.96, 579.07]
assert [round(w, 3) for w in LAB_NA] == [588.995, 589.592] and len(LAB_HE) == 4


def lab_pixel(lam_nm: float, order: int = 1) -> float:
    """The model pixel of a wavelength in the first (or second) order."""
    s = order * lam_nm / LAB_D - math.sin(math.radians(LAB_ALPHA))
    return LAB_X0 + LAB_F * math.tan(math.asin(s))


def lab_lambda(x_px: float) -> float:
    """The wavelength (nm) whose first order lands at the pixel x_px in the model, the inverse of lab_pixel."""
    return LAB_D * (math.sin(math.radians(LAB_ALPHA)) + math.sin(math.atan((x_px - LAB_X0) / LAB_F)))


def lab_fit(xs=HG_READ, ys=LAB_HG) -> dict:
    """The least-squares straight line lambda = a + b X through the readings, with equal weights. It gives back a, b,
    the residuals, s (the standard deviation of the residuals, with n - 2 degrees of freedom) and the covariance
    matrix s^2 (A^T A)^-1 of a and b."""
    x = np.asarray(xs, float)
    y = np.asarray(ys, float)
    m = np.vstack([np.ones_like(x), x]).T
    (a, b), *_ = np.linalg.lstsq(m, y, rcond=None)
    res = y - (a + b * x)
    s2 = float(res @ res) / (len(x) - 2)
    return {"a": float(a), "b": float(b), "res": res, "s": math.sqrt(s2), "cov": s2 * np.linalg.inv(m.T @ m)}


def lab_cal(fit: dict, x_px: float, sig_x: float = LAB_SIG) -> tuple[float, float, float, float]:
    """The calibrated wavelength at x_px and its uncertainties: (lambda, from the fit with the covariance, from the
    fit without it, from the fit with the covariance and the reading error b sig_x in quadrature)."""
    cv = fit["cov"]
    full = math.sqrt(cv[0, 0] + x_px ** 2 * cv[1, 1] + 2 * x_px * cv[0, 1])
    nocov = math.sqrt(cv[0, 0] + x_px ** 2 * cv[1, 1])
    return fit["a"] + fit["b"] * x_px, full, nocov, math.hypot(full, fit["b"] * sig_x)


def _lab_wl_rgb(lam_nm: float) -> str:
    """A copy of wl_rgb of figs/Q1/_q1_01.py: a hex colour that looks like the light of the wavelength lam_nm (380 to
    750 nm), after the usual piecewise approximation of the colours of the spectrum."""
    x = lam_nm
    if x < 440:
        r, g, b = (440 - x) / 60, 0.0, 1.0
    elif x < 490:
        r, g, b = 0.0, (x - 440) / 50, 1.0
    elif x < 510:
        r, g, b = 0.0, 1.0, (510 - x) / 20
    elif x < 580:
        r, g, b = (x - 510) / 70, 1.0, 0.0
    elif x < 645:
        r, g, b = 1.0, (645 - x) / 65, 0.0
    else:
        r, g, b = 1.0, 0.0, 0.0
    f = 0.3 + 0.7 * (x - 380) / 40 if x < 420 else (0.3 + 0.7 * (750 - x) / 50 if x > 700 else 1.0)
    return "#" + "".join(f"{round(255 * min(1.0, max(0.0, v * f))):02X}" for v in (r, g, b))


lab_colour = _lab_wl_rgb   # the one switch for the colour of a wavelength in the lab figures


def lab_dim(hexcol: str, k: float) -> str:
    """The colour hexcol at the brightness k (0 to 1) on white paper: a mix towards white, so that a dark part of a
    photo strip prints pale. Used for strips that show a spectrum as the photo shows it."""
    rgb = [int(hexcol[i:i + 2], 16) for i in (1, 3, 5)]
    k = min(1.0, max(0.0, k))
    return "#" + "".join(f"{round(255 - (255 - v) * k):02X}" for v in rgb)


def camera_response(lam_nm):
    """The model of the relative response of a phone camera of figs/Q1/_q1_01.py: zero below about 390 nm and above
    about 690 nm, where the filter for the infrared cuts. A model for the simulated spectra only."""
    lam = np.asarray(lam_nm, float)
    return 1 / (1 + np.exp(-(lam - 415) / 9)) / (1 + np.exp((lam - 655) / 9))


def _gauss(x, x0, w):
    return np.exp(-4 * math.log(2) * ((np.asarray(x, float) - x0) / w) ** 2)


# The fluorescent tube, as in fig:cri-lab-lamp of Q1: the five mercury lines with model heights, on a phosphor of
# three colours (centre nm, width nm, height)
LAB_HG_H = (0.35, 0.75, 1.0, 0.22, 0.24)
LAB_PHOS = ((450.0, 50.0, 0.10), (487.0, 6.0, 0.22), (543.5, 3.0, 0.55), (587.0, 5.0, 0.12), (611.6, 4.0, 0.85))


def lab_px_width() -> float:
    """The width of a line in nm near the middle of the photo, LAB_FWHM pixels."""
    return LAB_FWHM * LAB_D / LAB_F


def tube(x_px):
    """The simulated row of the photo of a fluorescent tube against the pixel: the mercury lines at the simulated
    readings HG_READ, the phosphor at its model pixels."""
    x = np.asarray(x_px, float)
    lam = np.array([lab_lambda(v) for v in np.atleast_1d(x)])
    s = sum(h * _gauss(x, xr, LAB_FWHM) for xr, h in zip(HG_READ, LAB_HG_H))
    s = s + sum(h * _gauss(lam, w0, math.hypot(fw, lab_px_width())) for w0, fw, h in LAB_PHOS)
    return s


def sodium_low(lam_nm):
    """A low-pressure sodium lamp as the phone sees it: the two D lines, D2 with twice the height of D1 as in the
    intensities of the NIST ASD, each the width of the image of the slit."""
    w = lab_px_width()
    return _gauss(lam_nm, LAB_NA[0], w) + 0.5 * _gauss(lam_nm, LAB_NA[1], w)


def sodium_high(lam_nm):
    """A model of a high-pressure sodium lamp after Fig. 2 of He and Bruening (1988): a D line broadened to about
    30 nm whose middle the cooler sodium near the wall absorbs, leaving a blue and a red wing, on a weak continuum,
    with the lines of sodium near 568.8 nm and 616 nm. Shape and heights are a model."""
    lam = np.asarray(lam_nm, float)
    w = lab_px_width()
    wings = 1.0 / (1 + ((lam - 589.3) / 9.0) ** 2) * (1 - 0.92 * _gauss(lam, 589.3, 7.0))
    return (1.9 * wings + 0.75 * _gauss(lam, 568.8, 1.5 * w) + 0.55 * _gauss(lam, 615.8, 2.0 * w)
            + 0.05 * _gauss(lam, 600, 120))


def led(lam_nm):
    """The model of a white LED of Q1: the blue chip at 452 nm (FWHM 22 nm) and the phosphor near 560 nm (FWHM
    120 nm). Relative units."""
    return _gauss(lam_nm, 452, 22) + 0.42 * _gauss(lam_nm, 560, 120)


def _planck(lam_nm, t):
    lam = np.asarray(lam_nm, float) * 1e-9
    return 1 / lam ** 5 / np.expm1(1.438776877e-2 / (lam * t))


def sky_atlas() -> tuple[np.ndarray, np.ndarray]:
    """The residual flux of the Sun (data/A1/solar-spectrum, 380 to 700 nm at 0.01 nm), air wavelengths."""
    r = _lab_rows("A1", "solar-spectrum", "extract", "atlas.csv")
    return np.array([float(v["wl_air_nm"]) for v in r]), np.array([float(v["residual_flux"]) for v in r])


def sky(lam_out=None):
    """The daylight of the blue sky as the phone sees it: the residual flux of the atlas times a blackbody at
    LAB_SKY_T times lambda^-4 for the blue of the sky, times the camera response, smoothed to the width of a line.
    Gives back (wavelengths, brightness) on a step of 0.05 nm from 385 to 695 nm, or at lam_out."""
    wl, fx = sky_atlas()
    y = fx * _planck(wl, LAB_SKY_T) * wl ** -4.0
    sig = lab_px_width() / (2 * math.sqrt(2 * math.log(2))) / 0.01   # the width of the smoothing in steps of 0.01 nm
    k = np.arange(-int(5 * sig), int(5 * sig) + 1)
    ker = np.exp(-0.5 * (k / sig) ** 2)
    ys = np.convolve(y, ker / ker.sum(), mode="same")
    out = np.arange(385.0, 695.0001, 0.05) if lam_out is None else np.asarray(lam_out, float)
    v = np.interp(out, wl, ys) * camera_response(out)
    return out, v / v.max()


def lab_simulate() -> dict:
    """The simulated readings: the model pixels plus the reading error, rounded. The order of the draws: the five
    mercury lines, the sodium peak, the blue peak of the LED, the four dips of the daylight, the four helium lines.
    The model pixel of a peak or a dip is where the model spectrum has its maximum or minimum."""
    rng = np.random.default_rng(LAB_SEED)
    out = {"hg": tuple(round(lab_pixel(w) + rng.normal(0, LAB_SIG)) for w in LAB_HG)}
    xs = np.arange(1400.0, 2800.0, 0.05)
    lam = np.array([lab_lambda(x) for x in xs])

    def peak(f, lo, hi, sign=1):
        m = (lam > lo) & (lam < hi)
        y = sign * np.asarray(f(lam[m]))
        return xs[m][int(np.argmax(y))]

    out["na"] = round(peak(sodium_low, 585, 593) + rng.normal(0, LAB_SIG))
    out["led"] = round(peak(led, 430, 480) + rng.normal(0, LAB_SIG))
    out["sky"] = {}
    for name, lo, hi in (("F", 485, 487.5), ("b", 515.5, 519.5), ("D", 588, 590.5), ("C", 655.5, 657)):
        out["sky"][name] = round(peak(lambda v: sky(v)[1], lo, hi, sign=-1) + rng.normal(0, LAB_SIG))
    out["he"] = tuple(round(lab_pixel(w) + rng.normal(0, LAB_SIG)) for w in LAB_HE)
    return out
