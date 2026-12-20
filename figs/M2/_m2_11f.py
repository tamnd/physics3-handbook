"""M2, Chapter 11, helpers for the lab of a phone on a cord (lab:wsp-doppler-swing) and the misconceptions.

The readings of the lab are simulated readings, not a measurement; a doubt issue asks for a real run. The model:
the reader turns on the spot and holds the cord at the middle of the body, so the phone moves on a horizontal circle
round the vertical axis of the body. The distance from the axis to the middle of the phone, along the cord, is
ELL = 1.50 m. The cord hangs at the angle phi below the horizontal, with sin(phi) = g T^2/(4 pi^2 ELL) (a conical
pendulum with its top on the axis), so the radius of the circle is r = ELL cos(phi) and the speed is u = 2 pi r/T.
The phone plays a tone of F_TRUE = 4000.6 Hz (a tone of 4000 Hz from a phone whose clock is 150 parts per million
fast); a second phone records at the distance D = 4.0 m from the axis, at the height of the circle. Air at 15 C,
v = 340 m/s. The listener is outside the circle, so the line of sight is along the velocity twice in each turn, and
the largest and the smallest frequency are F v/(v - u) and F v/(v + u) exactly.

Three runs with the periods 1.80, 1.45 and 1.20 s. For each run the record holds the time of ten turns (the true
time plus a random error of 0.15 s, one standard deviation, rounded to 0.1 s) and five maxima and five minima of the
frequency read from the graph of the app (the true value plus a random error of 1.5 Hz, rounded to 1 Hz). Seed 11.
"""

import math
import random

import numpy as np

G = 9.81                 # m/s^2
V = 340.0                # m/s, air at 15 C
D_V = 1.2                # m/s, its uncertainty for a reading of the temperature to 2 C
F_TRUE = 4000.6          # Hz, the tone as the recording phone measures it with both phones at rest
F_REST = 4000.6          # Hz, the reading at rest that the record prints
ELL = 1.50               # m, from the axis of the body to the middle of the phone, along the cord
D_ELL = 0.05             # m, its uncertainty (where the axis of the body is)
D_LIS = 4.0              # m, from the axis to the recording phone
T_RUNS = (1.80, 1.45, 1.20)
D_TEN = 0.2              # s, the uncertainty of the time of ten turns (reaction time at start and stop)


def droop(T, ell=ELL):
    """The angle phi of the cord below the horizontal, in rad."""
    return math.asin(G * T * T / (4 * math.pi ** 2 * ell))


def radius(T, ell=ELL):
    return ell * math.cos(droop(T, ell))


def speed(T, ell=ELL):
    return 2 * math.pi * radius(T, ell) / T


def f_heard_max(u, f=F_TRUE):
    return f * V / (V - u)


def f_heard_min(u, f=F_TRUE):
    return f * V / (V + u)


def heard(T, t, r=None, d=D_LIS, f=F_TRUE, phase=0.0):
    """The frequency heard at the times t (array) for the period T and the radius r (from the model if None), with
    the delay of the sound. The phone is at the angle omega t_e + phase on the circle at the emission time t_e, and
    moves the positive way round; the listener is at (d, 0). Gives the frequency and the distance at emission."""
    r = radius(T) if r is None else r
    w = 2 * math.pi / T
    te = np.linspace(t[0] - 0.05, t[-1] + 0.01, 20001)
    x, y = r * np.cos(w * te + phase), r * np.sin(w * te + phase)
    dist = np.hypot(d - x, y)
    ta = te + dist / V
    vx, vy = -r * w * np.sin(w * te + phase), r * w * np.cos(w * te + phase)
    vrad = (vx * (d - x) + vy * (0 - y)) / dist          # the part of the velocity toward the listener
    fh = f * V / (V - vrad)
    return np.interp(t, ta, fh), np.interp(t, ta, dist)


def mean_se(xs):
    n = len(xs)
    m = sum(xs) / n
    s = math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1))
    return m, s / math.sqrt(n)


_rng = random.Random(11)
RUNS = []
for _T in T_RUNS:
    _u = speed(_T)
    _ten = round(10 * _T + _rng.gauss(0, 0.15), 1)
    _mx = [round(f_heard_max(_u) + _rng.gauss(0, 1.5)) for _ in range(5)]
    _mn = [round(f_heard_min(_u) + _rng.gauss(0, 1.5)) for _ in range(5)]
    _fmx, _smx = mean_se(_mx)
    _fmn, _smn = mean_se(_mn)
    _ud = V * (_fmx - _fmn) / (_fmx + _fmn)
    _dud = math.hypot(_ud * D_V / V, V * math.hypot(2 * _fmn * _smx, 2 * _fmx * _smn) / (_fmx + _fmn) ** 2)
    _Tm = _ten / 10
    _uc = speed(_Tm)
    # u_c = 2 pi ELL cos(phi)/T; the relative error from ELL and from T, by finite differences
    _due = abs(speed(_Tm, ELL + D_ELL) - speed(_Tm, ELL - D_ELL)) / 2
    _dut = abs(speed(_Tm + D_TEN / 10) - speed(_Tm - D_TEN / 10)) / 2
    RUNS.append({
        "T": _T, "u_true": _u, "ten": _ten, "Tm": _Tm, "max": _mx, "min": _mn,
        "fmax": _fmx, "smax": _smx, "fmin": _fmn, "smin": _smn,
        "f0": 2 * _fmx * _fmn / (_fmx + _fmn),
        "ud": _ud, "dud": _dud, "phi": math.degrees(droop(_Tm)), "r": radius(_Tm),
        "uc": _uc, "duc": math.hypot(_due, _dut),
    })


# the run that the figures of the signal show: run 2, phase chosen so that the first largest frequency comes at
# t = 0.26 s; the app gives one value every 0.04 s with a random error of 1.5 Hz (seed 12)
RUN = RUNS[1]
PHASE = -2.3
T_SHOW = 4.4


def app_trace():
    t = np.arange(0.0, T_SHOW + 1e-9, 0.04)
    fh, _ = heard(RUN["T"], t, phase=PHASE)
    rng = np.random.default_rng(12)
    return t, fh + rng.normal(0.0, 1.5, t.size)


def signal(fs=16000):
    """The simulated sound at the recording phone: the tone with the phase of the emission time, an amplitude that
    falls as 1/distance, and a small noise. Gives (t, s)."""
    t = np.arange(0.0, T_SHOW, 1 / fs)
    T, r, w = RUN["T"], radius(RUN["T"]), 2 * math.pi / RUN["T"]
    te = np.linspace(-0.05, T_SHOW + 0.01, 400001)
    x, y = r * np.cos(w * te + PHASE), r * np.sin(w * te + PHASE)
    dist = np.hypot(D_LIS - x, y)
    ta = te + dist / V
    tem = np.interp(t, ta, te)
    dm = np.interp(t, ta, dist)
    rng = np.random.default_rng(13)
    return t, np.sin(2 * math.pi * F_TRUE * tem) * (D_LIS / dm) + rng.normal(0.0, 0.02, t.size)


def spectrogram(fs=16000, win=2048, hop=640, nfft=4096):
    """Columns of |FFT|^2 in dB (max 0) with a Hann window; gives (times, freqs, dB)."""
    t, s = signal(fs)
    w = np.hanning(win)
    cols, times = [], []
    for i0 in range(0, len(s) - win, hop):
        spec = np.abs(np.fft.rfft(s[i0:i0 + win] * w, nfft)) ** 2
        cols.append(spec)
        times.append((i0 + win / 2) / fs)
    a = np.array(cols)
    db = 10 * np.log10(a / a.max() + 1e-12)
    return np.array(times), np.fft.rfftfreq(nfft, 1 / fs), db
