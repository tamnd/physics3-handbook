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


# The lab (lab:fou-voice-spectrum). The simulated readings come from a model reader, not from a recording: the voice
# above with the pitch and the formants below, recorded at 48 kHz, and a piece of 0.25 s from 0.25 s analysed with the
# Hann window as the program sims/M2/fourier -wav does. The formants of the reader are 2 to 7 percent above the means
# for men of Peterson and Barney; the pitch wobbles by 0.4 percent at 3 Hz, as a held note does.
LAB_RATE = 48000.0
LAB_VOWELS = {"hod": (122.0, (760, 1150, 2500), 0.3), "head": (125.0, (560, 1880, 2550), 1.1),
              "heed": (129.0, (290, 2350, 3050), 2.0), "hawed": (123.0, (590, 880, 2500), 2.9),
              "who'd": (128.0, (320, 920, 2300), 4.2)}
LAB_PIECE = (12000, 12000)  # the first sample and the number of samples of the piece


def lab_vowel(word):
    """The model recording of the vowel of `word`, 0.5 s at 48 kHz: the times (s) and the signal."""
    p, F, ph = LAB_VOWELS[word]
    t = np.arange(24000) / LAB_RATE
    f1 = p * (1 + 0.004 * np.sin(2 * math.pi * 3 * t + ph))
    return t, voice(t, f1, np.tile(np.array(F, float), (len(t), 1)))


def hann_spectrum(x, rate):
    """The one-sided Hann amplitude 2|X_k|/sum(w) on the bins, as sims/M2/fourier: the frequencies and the amplitudes."""
    w = np.sin(np.pi * np.arange(len(x)) / len(x)) ** 2
    return np.fft.rfftfreq(len(x), 1 / rate), 2 * np.abs(np.fft.rfft(w * x)) / w.sum()


def peaks(f, a, low):
    """The local maxima of a above low, refined by a parabola through three points, as Peaks in sims/M2/fourier."""
    out = []
    for i in range(1, len(a) - 1):
        if a[i] > a[i - 1] and a[i] >= a[i + 1] and a[i] > low:
            d = 0.5 * (a[i - 1] - a[i + 1]) / (a[i - 1] - 2 * a[i] + a[i + 1])
            out.append((f[i] + d * (f[i + 1] - f[i]), a[i] - 0.25 * (a[i - 1] - a[i + 1]) * d))
    return out


def lab_lines(word):
    """The lines of the piece of the vowel below 4 kHz: a dict from the harmonic number n to (the frequency in Hz,
    the level in dB below the strongest line)."""
    t, x = lab_vowel(word)
    n0, n = LAB_PIECE
    f, a = hann_spectrum(x[n0:n0 + n], LAB_RATE)
    pk = [(ff, aa) for ff, aa in peaks(f, a, a.max() * 1e-3) if ff < 4000]
    top = max(aa for _, aa in pk)
    p = LAB_VOWELS[word][0]
    out = {}
    for ff, aa in pk:
        k = round(ff / p)
        if k >= 1 and abs(ff / p - k) < 0.15:
            out[k] = (ff, 20 * math.log10(aa / top))
    return out


def lab_reading(word):
    """The readings of the lab for a vowel: the frequency of the line 10, and (n, frequency) of the strongest line in
    the first two humps of the spectrum, the fundamental left out."""
    lv = lab_lines(word)
    mx = [k for k in sorted(lv) if k > 1 and lv.get(k - 1, (0, -99))[1] < lv[k][1] >= lv.get(k + 1, (0, -99))[1]]
    return lv[10][0], (mx[0], lv[mx[0]][0]), (mx[1], lv[mx[1]][0])


def lab_whistle(t):
    """The model whistle of the lab: 1500 Hz that wanders by 3 Hz at 0.8 Hz, with a second harmonic 34 dB lower."""
    ph = 2 * math.pi * (1500 * t - 3 / (2 * math.pi * 0.8) * (np.cos(2 * math.pi * 0.8 * t + 0.5) - math.cos(0.5)))
    return np.sin(ph) + 0.02 * np.sin(2 * ph)


def lab_width(tw):
    """The full width at half height (Hz) of the Hann peak of the whistle, for a piece of tw seconds from 0.2 s."""
    n0, n = int(0.2 * LAB_RATE), int(round(tw * LAB_RATE))
    x = lab_whistle(np.arange(n0, n0 + n) / LAB_RATE)
    w = np.sin(np.pi * np.arange(n) / n) ** 2
    f = np.linspace(1500 - 3 / tw, 1500 + 3 / tw, 1201)
    a = 2 * np.abs(np.exp(-2j * np.pi * np.outer(f, np.arange(n)) / LAB_RATE) @ (w * x)) / w.sum()
    half = a.max() / 2
    up = np.nonzero(a >= half)[0]
    lo, hi = up[0], up[-1]
    flo = f[lo - 1] + (half - a[lo - 1]) / (a[lo] - a[lo - 1]) * (f[lo] - f[lo - 1])
    fhi = f[hi] + (half - a[hi]) / (a[hi + 1] - a[hi]) * (f[hi + 1] - f[hi])
    return fhi - flo


LAB_WINDOWS = (0.02, 0.05, 0.1, 0.2, 0.5)

# The string of the lab: an A string (110 Hz) plucked at 0.245 of its length from the bridge. The ideal levels
# |sin(n pi beta)|/n, with a colouring of the body of up to 2.5 dB, in dB below the strongest line.
LAB_BETA = 0.245
LAB_BODY = (1.5, -2.0, 0.5, 2.5, -1.0, -2.5, 1.0, 0.0, 2.0, -1.5)


def lab_string():
    """The levels (dB below the strongest) of the harmonics 1 to 10 of the plucked string of the lab."""
    v = [20 * math.log10(abs(math.sin(n * math.pi * LAB_BETA)) / n) + LAB_BODY[n - 1] for n in range(1, 11)]
    return [round(x - max(v), 1) for x in v]
