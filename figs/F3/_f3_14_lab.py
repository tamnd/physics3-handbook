"""The simulated readings of lab:fsr-square-wave (F3, Chapter 14), shared by the lab figures.

Phone A plays a square wave of 200 Hz, and phone B, 10 cm away, shows the amplitude spectrum of 4096 samples at
48 kHz (Hann window). The chain from the number in phone A to the number on the screen of phone B is a model: the
speaker of a phone as a second-order high-pass at 650 Hz (Q = 1) and a low-pass at 7 kHz, the microphone as a
first-order high-pass at 80 Hz, a weak second-order distortion of the speaker (0.02 y^2), a gain that changes by 4
percent from one placing of the phones to the next, and noise. Five spectra of the square wave, and five of a sine
of the same setting at each of 200, 600, 1000 and 1400 Hz, give the readings, rounded to three digits as read from
the screen. These are simulated readings, not a measurement.
"""

import math

import numpy as np

FS = 48000          # samples per second
NFFT = 4096         # samples in one spectrum, so the bins are FS/NFFT = 11.7 Hz apart
F0 = 200.0          # the tone, Hz
HS = (1, 3, 5, 7)   # the harmonics that the lab reads
RUNS = 5
SEED = 2052
SCALE = 100.0       # the units of the screen


def chain(f):
    """The size |H| of the response of the speaker and the microphone at the frequency f."""
    f = np.asarray(f, float)
    x, y, z = f / 650.0, f / 7000.0, f / 80.0
    hp = x ** 2 / np.sqrt((1 - x ** 2) ** 2 + x ** 2)
    lp = 1 / np.sqrt((1 - y ** 2) ** 2 + (y / 0.8) ** 2)
    return hp * lp * z / np.sqrt(1 + z ** 2)


def chain_phase(f):
    x = np.asarray(f, float) / 650.0
    return np.angle(-x ** 2 / (1 - x ** 2 + 1j * x))


def received(shape, f, rng=None, gain=1.0, noise=2e-4):
    """The samples at the microphone: a square wave or a sine of frequency f and peak 1, through the chain."""
    t = np.arange(NFFT) / FS
    y = np.zeros(NFFT)
    for n in range(1, int(20000 // f) + 1):
        if shape == "square":
            if n % 2 == 0:
                continue
            b = 4 / (n * math.pi)
        elif n == 1:
            b = 1.0
        else:
            break
        y += b * chain(n * f) * np.sin(2 * math.pi * n * f * t + chain_phase(n * f))
    y = gain * (y + 0.02 * y ** 2)
    if rng is not None:
        y = y + rng.normal(0, noise, NFFT)
    return t, y


def spectrum(y):
    """The amplitude spectrum of the samples, Hann window, in the units of the screen."""
    w = np.hanning(len(y))
    return np.fft.rfftfreq(len(y), 1 / FS), SCALE * np.abs(np.fft.rfft(y * w)) * 2 / w.sum()


def peak(fr, amp, f):
    """The highest point within two bins of f, as read from the screen."""
    k = int(np.argmin(np.abs(fr - f)))
    return float(amp[k - 2:k + 3].max())


def sig3(v):
    return float(f"{v:.3g}")


def simulate(seed=SEED):
    rng = np.random.default_rng(seed)
    sq, even, sq_spec = [], [], None
    for r in range(RUNS):
        _, y = received("square", F0, rng, 1 + rng.normal(0, 0.04))
        fr, amp = spectrum(y)
        if r == 0:
            sq_spec = (fr, amp)
        sq.append([sig3(peak(fr, amp, n * F0)) for n in HS])
        even.append([peak(fr, amp, n * F0) for n in (2, 4, 6)])
    sn = np.zeros((RUNS, len(HS)))
    for r in range(RUNS):
        for i, n in enumerate(HS):
            _, y = received("sine", n * F0, rng, 1 + rng.normal(0, 0.04))
            sn[r, i] = sig3(peak(*spectrum(y), n * F0))
    sq = np.array(sq)
    raw = sq / sq[:, :1]                                   # P_n/P_1 for each spectrum
    r_mean, r_u = raw.mean(0), raw.std(0, ddof=1) / math.sqrt(RUNS)
    h_mean, h_u = sn.mean(0), sn.std(0, ddof=1) / math.sqrt(RUNS)
    p_mean, p_u = sq.mean(0), sq.std(0, ddof=1) / math.sqrt(RUNS)
    corr = r_mean * h_mean[0] / h_mean                     # A_n/A_1 with the chain divided out
    corr_u = corr * np.sqrt((r_u / r_mean) ** 2 + (h_u[0] / h_mean[0]) ** 2 + (h_u / h_mean) ** 2)
    corr_u[0] = 0.0
    c1 = p_mean[0] / h_mean[0]
    c1_u = c1 * math.hypot(p_u[0] / p_mean[0], h_u[0] / h_mean[0])
    return dict(sq=sq, sn=sn, even=np.array(even).mean(0), raw=r_mean, raw_u=r_u, h=h_mean, h_u=h_u, p=p_mean,
                p_u=p_u, corr=corr, corr_u=corr_u, c1=c1, c1_u=c1_u, spec=sq_spec)


LAB = simulate()
