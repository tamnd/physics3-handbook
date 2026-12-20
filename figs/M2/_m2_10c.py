"""Shared helpers for M2, Chapter 10 (Dispersion), Section 10.5, Swell and wakes (worker C).

Deep water: omega^2 = g k, so v_p = g/omega = g T/(2 pi) and v_g = d omega/dk = g/(2 omega) = g T/(4 pi) = v_p/2.
Swell from a storm at the distance D: the period T arrives at t - t0 = D/v_g = 4 pi D/(g T), so the frequency at the
buoy rises on the straight line f = g (t - t0)/(4 pi D). The slope m = df/dt gives D = g/(4 pi m).

The buoy data: NDBC station 46086, San Clemente Basin, 26 to 30 November 2024 (data/M2/ndbc-spectra). The ridge is
the frequency of the peak of the spectrum in the swell band, from 0.045 Hz to 0.080 Hz: the mean frequency of the
peak band and its two neighbours, weighted by the density. A straight line is fitted to the ridge from 36 h to
102 h after 26 November 00:00 UTC. The fits on the 20 windows with the start at 30, 33, 36, 39 or 42 h and the end
at 90, 96, 102 or 108 h give the spread of D.

The Kelvin wake: a body at speed U on deep water. A wave that keeps its place in the pattern has v_p = U cos(theta),
and its energy moves at v_g = v_p/2. The half-angle of the wake is arcsin(1/3) = 19.47 deg for every U.
The asserts check the numbers that the text prints."""

import csv
import math
import os
from datetime import datetime, timedelta

import numpy as np

G = 9.81                     # m/s^2, \const{g} of the text
HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "..", "..", "data", "M2", "ndbc-spectra", "extract")


def vp_deep(T):
    return G * np.asarray(T, float) / (2 * math.pi)


def vg_deep(T):
    return G * np.asarray(T, float) / (4 * math.pi)


def arrival_h(T, D):
    """The time in hours from the storm to the arrival of the period T (s) at the distance D (m)."""
    return D / vg_deep(T) / 3600.0


# ---------------------------------------------------------------------------------------------- deep water, T = 10 s
_w = 2 * math.pi / 10
assert f"{_w:.3f}" == "0.628" and f"{_w ** 2 / G:.4f}" == "0.0402"
assert f"{2 * math.pi * G / _w ** 2:.0f}" == "156" and f"{G / _w:.1f}" == "15.6" and f"{G / (2 * _w):.1f}" == "7.8"

# ---------------------------------------------------------------------------------------------- the worked example
D_EX = 3.0e6
assert f"{vg_deep(20):.2f}" == "15.61" and f"{vg_deep(14):.2f}" == "10.93"
assert f"{arrival_h(20, D_EX):.1f}" == "53.4" and f"{arrival_h(14, D_EX):.1f}" == "76.2"
assert f"{arrival_h(14, D_EX) - arrival_h(20, D_EX):.1f}" == "22.9"
assert f"{G * 3600 / (4 * math.pi * D_EX) * 24:.4f}" == "0.0225"     # the slope df/dt in Hz per day

# ---------------------------------------------------------------------------------------------- the buoy data
T_REF = datetime(2024, 11, 26)          # the hours of the data count from 26 November 2024, 00:00 UTC
BAND = (0.045, 0.080)
WINDOW = (36.0, 102.0)
STARTS = (30.0, 33.0, 36.0, 39.0, 42.0)
ENDS = (90.0, 96.0, 102.0, 108.0)


def _hours(stamp):
    t = datetime.strptime(stamp, "%Y-%m-%dT%H:%MZ")
    return (t - T_REF).total_seconds() / 3600.0


def read_spectra():
    """The extract as (hours, freqs, S): S[i, j] is the density in m^2/Hz at the time hours[i] and freqs[j]."""
    with open(os.path.join(EXTRACT, "spectra.csv"), newline="") as fh:
        rows = list(csv.DictReader(fh))
    times = sorted({r["time_utc"] for r in rows})
    freqs = sorted({float(r["freq_hz"]) for r in rows})
    S = np.zeros((len(times), len(freqs)))
    it = {t: i for i, t in enumerate(times)}
    jf = {f: j for j, f in enumerate(freqs)}
    for r in rows:
        S[it[r["time_utc"]], jf[float(r["freq_hz"])]] = float(r["density_m2_per_hz"])
    return np.array([_hours(t) for t in times]), np.array(freqs), S


def read_directions():
    """The mean direction (deg from north, where the waves come from) as a map (hours, freq) -> degrees."""
    with open(os.path.join(EXTRACT, "direction.csv"), newline="") as fh:
        return {(round(_hours(r["time_utc"]), 3), float(r["freq_hz"])): float(r["direction_deg"])
                for r in csv.DictReader(fh)}


def ridge(hours, freqs, S):
    """The ridge frequency at each time and the index of the peak band."""
    band = np.where((freqs >= BAND[0] - 1e-9) & (freqs <= BAND[1] + 1e-9))[0]
    fr, jpk = [], []
    for s in S:
        j = band[np.argmax(s[band])]
        ks = [k for k in (j - 1, j, j + 1) if k in band]
        w = s[ks].sum()
        fr.append(float((s[ks] * freqs[ks]).sum() / w) if w > 0 else float("nan"))
        jpk.append(int(j))
    return np.array(fr), np.array(jpk)


def line_fit(x, y):
    """The least squares line y = a + b x: (a, b, sa, sb), with the uncertainties from the scatter."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    n = len(x)
    mx, my = x.mean(), y.mean()
    sxx = ((x - mx) ** 2).sum()
    b = ((x - mx) * (y - my)).sum() / sxx
    a = my - b * mx
    s2 = ((y - a - b * x) ** 2).sum() / (n - 2)
    return a, b, math.sqrt(s2 * (1 / n + mx * mx / sxx)), math.sqrt(s2 / sxx)


def fit_window(hours, fr, h0, h1):
    """The fit of the ridge from h0 to h1 hours: (a, b) with f = a + b h (f in Hz, h in hours), D in km, and the
    time of the storm (f = 0) in hours."""
    m = (hours >= h0) & (hours <= h1) & np.isfinite(fr)
    a, b, sa, sb = line_fit(hours[m], fr[m])
    D = G / (4 * math.pi * b / 3600.0) / 1e3
    return {"a": a, "b": b, "sb": sb, "D": D, "dD": D * sb / b, "t0": -a / b, "n": int(m.sum())}


HOURS, FREQS, SPEC = read_spectra()
RIDGE, PEAK = ridge(HOURS, FREQS, SPEC)
FIT = fit_window(HOURS, RIDGE, *WINDOW)
FITS = [fit_window(HOURS, RIDGE, s, e) for s in STARTS for e in ENDS]
D_LO, D_HI = min(q["D"] for q in FITS), max(q["D"] for q in FITS)
assert len(HOURS) == 240 and len(FREQS) == 20
assert FIT["n"] == 132 and round(FIT["D"], -1) == 10000 and round(FIT["dD"], -1) == 200
assert round(D_LO, -2) == 9200 and round(D_HI, -2) == 10600      # the window moves D by about 700 km each way
assert f"{FIT['b'] * 24:.4f}" == "0.0067"                         # Hz per day
assert f"{FIT['b'] / 3600:.2e}" == "7.81e-08"                     # Hz per second
T0 = T_REF + timedelta(hours=FIT["t0"])
assert round(FIT["t0"]) == -149 and T0.strftime("%d %H") == "19 18"   # the storm: about 19 November, 18 UTC
T0_LO = min(q["t0"] for q in FITS)
T0_HI = max(q["t0"] for q in FITS)
assert round(T0_LO) == -163 and round(T0_HI) == -133

# The ridge on the fitted line at two times, for the exercise: 12:00 UTC on 27 and on 29 November.
F36, F84 = FIT["a"] + FIT["b"] * 36, FIT["a"] + FIT["b"] * 84
assert f"{F36:.4f}" == "0.0521" and f"{F84:.4f}" == "0.0656"

# The direction along the ridge: the circular mean of the direction at the peak band, weighted by the density.
_dirs = read_directions()
_sx = _sy = 0.0
for i, h in enumerate(HOURS):
    if WINDOW[0] <= h <= WINDOW[1]:
        d = _dirs.get((round(h, 3), round(float(FREQS[PEAK[i]]), 4)))
        if d is not None and d <= 360:
            w = SPEC[i, PEAK[i]]
            _sx += w * math.sin(math.radians(d))
            _sy += w * math.cos(math.radians(d))
DIRECTION = math.degrees(math.atan2(_sx, _sy)) % 360
assert f"{DIRECTION:.0f}" == "186", DIRECTION

# ---------------------------------------------------------------------------------------------- the Kelvin wake
HALF_ANGLE = math.degrees(math.asin(1 / 3))
assert f"{HALF_ANGLE:.2f}" == "19.47" and f"{2 * HALF_ANGLE:.1f}" == "38.9"


def wavelength_along(U):
    """The wavelength of the transverse waves, the crests across the track: v_p = U, so lambda = 2 pi U^2/g."""
    return 2 * math.pi * U ** 2 / G


assert f"{wavelength_along(5.0):.1f}" == "16.0" and f"{wavelength_along(10.0):.1f}" == "64.0"


def kelvin_crest(n, lam=1.0, m=241):
    """The crest number n of a Kelvin wake behind a body at the origin that moves toward +x, in units of the
    wavelength along the track lam = 2 pi U^2/g. Stationary phase gives the points
    x = -C cos(psi)(1 + sin^2 psi), y = C cos^2(psi) sin(psi), C = n lam, for psi from -pi/2 to pi/2.
    The cusps (dy/dpsi = 0 with sin^2 psi = 1/3) lie on the lines |y/x| = tan(19.47 deg)."""
    psi = np.linspace(-np.pi / 2, np.pi / 2, m)
    C = n * lam
    return np.stack([-C * np.cos(psi) * (1 + np.sin(psi) ** 2), C * np.cos(psi) ** 2 * np.sin(psi)], axis=1)


_s = math.sqrt(1 / 3)
_c = math.sqrt(2 / 3)
assert abs(math.degrees(math.atan((_c ** 2 * _s) / (_c * (1 + _s ** 2)))) - HALF_ANGLE) < 1e-9

# The exercise of the wake: crests across the track 8.0 m apart.
U_EXR = math.sqrt(G * 8.0 / (2 * math.pi))
assert f"{U_EXR:.2f}" == "3.53" and f"{U_EXR * 3.6:.1f}" == "12.7"

# The exercise of two buoys: the ridge lines f = m (t - t0), t in days, t0 = 0.5 d, m = 0.016 and 0.008 Hz/day.
EXR_T0, EXR_M = 0.5, (0.016, 0.008)
EXR_D = [G / (4 * math.pi * m / 86400) / 1e3 for m in EXR_M]
assert [round(d, -1) for d in EXR_D] == [4220, 8430]

# The exercise of the swell of 16 s from 5000 km.
assert f"{vg_deep(16):.2f}" == "12.49" and f"{arrival_h(16, 5e6):.0f}" == "111"
assert f"{arrival_h(16, 5e6) / 24:.2f}" == "4.63" and f"{G * 16 ** 2 / (2 * math.pi):.0f}" == "400"
