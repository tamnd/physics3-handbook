"""Shared helpers for M2, Chapter 9 (Fourier analysis of signals).

The signals of the voice in this chapter come from a model, not from a recording: a train of pulses from the vocal
folds, whose harmonics fall as 1/n, shaped by three resonances of the vocal tract (the formants). The formants of
/a/, /i/ and /u/ are the means for men of Peterson and Barney (1952). The tide record is the data set
data/M1/boston-tide-2025, and its spectrum is computed as the simulation sims/M2/fourier computes it."""

import csv
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TIDE = os.path.join(HERE, "..", "..", "data", "M1", "boston-tide-2025", "extract", "hourly.csv")

# Formant frequencies (Hz) of three vowels, Peterson and Barney 1952, means for men; bandwidths (Hz) of the model.
FORMANTS = {"a": (730, 1090, 2440), "i": (270, 2290, 3010), "u": (300, 870, 2240)}
BANDS = (80, 100, 140)

# The tidal constituents: periods in hours (as in figs/M1/_m1_13.py) and frequencies in cycles per day.
PERIODS = {"O1": 25.81934166, "K1": 23.93447213, "N2": 12.65834751, "M2": 12.4206012, "S2": 12.0}
FREQ = {k: 24 / v for k, v in PERIODS.items()}


def tract(f, formants, bands=BANDS):
    """The gain of the vocal tract at the frequency f: a product of resonances, each 1 at f = 0."""
    f = np.asarray(f, float)
    g = np.ones_like(f)
    for F, B in zip(formants, bands):
        g = g * F ** 2 / np.sqrt((F ** 2 - f ** 2) ** 2 + (B * f) ** 2)
    return g


def vowel_lines(f1, formants, fmax=4000.0):
    """The harmonics n f1 below fmax of a vowel with the pitch f1, and their amplitudes: 1/n from the source times
    the gain of the tract, divided by the largest."""
    n = np.arange(1, int(fmax / f1) + 1)
    a = tract(n * f1, formants) / n
    return n * f1, a / a.max()


def voice(t, f1, formants):
    """A voice signal at the times t (s), with the pitch f1(t) (Hz, an array) and the formants (an array of shape
    len(t) x 3): the sum of the harmonics below 4 kHz, each with the gain of the tract at its frequency."""
    dt = t[1] - t[0]
    phase = 2 * math.pi * np.cumsum(f1) * dt
    x = np.zeros_like(t)
    for n in range(1, 60):
        fn = n * f1
        g = np.ones_like(t)
        for k in range(3):
            F, B = formants[:, k], BANDS[k]
            g = g * F ** 2 / np.sqrt((F ** 2 - fn ** 2) ** 2 + (B * fn) ** 2)
        x += np.where(fn < 4000, g / n, 0.0) * np.sin(n * phase)
    return x


def stft(x, fs, win, hop):
    """The spectrogram of x: Hann windows of `win` samples every `hop` samples. Gives the times (s) of the window
    centres, the frequencies (Hz) and the amplitude in dB below the largest value."""
    w = np.sin(np.pi * np.arange(win) / win) ** 2
    starts = np.arange(0, len(x) - win + 1, hop)
    S = np.array([np.abs(np.fft.rfft(w * x[s:s + win])) for s in starts]).T
    db = 20 * np.log10(np.maximum(S / S.max(), 1e-6))
    return (starts + win / 2) / fs, np.fft.rfftfreq(win, 1 / fs), db


def shade(c, fr, ts, fs, db, levels=(-6, -12, -18, -24, -30, -36), tints=(85, 68, 52, 38, 26, 15, 7), fmax=None):
    """Draw a spectrogram in the frame fr as grey cells, ink!k for each level of dB (the darkest for the loudest).
    Cells of one level that touch along the time axis are merged into one rectangle."""
    dt = ts[1] - ts[0]
    df = fs[1] - fs[0]
    keep = fs <= (fmax if fmax is not None else fs[-1])
    for j in np.nonzero(keep)[0]:
        lev = np.digitize(-db[j], [-v for v in levels])
        i = 0
        while i < len(ts):
            k = lev[i]
            i1 = i
            while i1 + 1 < len(ts) and lev[i1 + 1] == k:
                i1 += 1
            if k < len(tints):
                x0, x1 = ts[i] - dt / 2, ts[i1] + dt / 2
                y0, y1 = max(fs[j] - df / 2, 0.0), fs[j] + df / 2
                c.path([fr(x0, y0), fr(x1, y0), fr(x1, y1), fr(x0, y1)], color=None, closed=True,
                       fill=f"ink!{tints[k]}")
            i = i1 + 1


def tide():
    """The hourly record: the hours from 1 January 2025 00:00 UTC and the heights above mean sea level (m)."""
    with open(TIDE, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    h = np.array([float(r["height_m"]) for r in rows])
    return np.arange(len(h), dtype=float), h


def amplitude(x, dt, f, window="hann"):
    """The one-sided amplitude 2|sum w_n x_n e^{-2 pi i f n dt}| / sum w_n at the frequencies f, as in
    sims/M2/fourier: a tone of amplitude A on a bin gives A with each window."""
    n = np.arange(len(x))
    w = np.sin(np.pi * n / len(x)) ** 2 if window == "hann" else np.ones(len(x))
    f = np.atleast_1d(np.asarray(f, float))
    e = np.exp(-2j * np.pi * np.outer(f, n) * dt)
    return 2 * np.abs(e @ (w * x)) / w.sum()
