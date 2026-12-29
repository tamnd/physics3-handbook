"""E2, Chapter 7: the shared numbers and tools of the figures of Noise.

The circuit parts and the plots (Frame) come from the physics kit, phb.figlib.physics, the ground and the terminal
from the module of Chapter 1 and the log ticks from Chapter 2. This module adds the constants of the chapter, the
Johnson and the shot noise, a symbol for a source of noise, and the simulated records: a white noise in a band, made
from random.Random with a fixed seed (the same numbers on every run), and its spectral density by Welch's method, the
mean of the squared Fourier sizes of segments (numpy.fft), so that every figure draws the same numbers as the text.
"""

from __future__ import annotations

import math
import random

import numpy as np

from _e2_01 import PART

KB = 1.380649e-23                            # J/K, exact in the SI
QE = 1.602176634e-19                         # C, exact in the SI
T_ROOM, T_ICE, T_LN2 = 293.15, 273.15, 77.0  # K
FS = 48000                                   # the samples each second of the sound card


def johnson(r: float, t: float = T_ROOM) -> float:
    """The spectral density 4 k_B T R (V^2/Hz) of the Johnson noise of r (ohm) at t (K)."""
    return 4 * KB * t * r


def shot(i: float) -> float:
    """The spectral density 2 e I (A^2/Hz) of the shot noise of the current i (A)."""
    return 2 * QE * i


# The numbers of the text, checked once here
assert abs(math.sqrt(johnson(1e4)) - 12.72e-9) < 0.01e-9
assert abs(math.sqrt(johnson(1e4, T_ICE)) - 12.28e-9) < 0.01e-9
assert abs(math.sqrt(johnson(1e4, T_LN2)) - 6.52e-9) < 0.01e-9
assert abs(math.sqrt(johnson(1e6) * 19980) - 17.98e-6) < 0.01e-6
assert abs(math.sqrt(johnson(1e5) * 20000) - 5.69e-6) < 0.01e-6
assert abs(math.sqrt(shot(1e-6)) - 0.566e-12) < 0.001e-12
assert abs(2 * KB * T_ROOM / (QE * 1e6) - 50.5e-9) < 0.1e-9
assert abs(math.sqrt(KB * T_ROOM / 10e-9) - 0.636e-6) < 0.001e-6


def white(n: int, seed: int, lo: float = 0.0, hi: float = FS / 2, rms: float = 1.0) -> np.ndarray:
    """n samples at FS of a white noise kept to the band lo..hi (Hz) and scaled to the rms value rms over the
    record: Gaussian numbers from random.Random(seed), with the Fourier bins outside the band set to zero."""
    rng = random.Random(seed)
    x = np.array([rng.gauss(0.0, 1.0) for _ in range(n)])
    if lo > 0 or hi < FS / 2:
        spec = np.fft.rfft(x)
        f = np.fft.rfftfreq(n, 1 / FS)
        spec[(f < lo) | (f > hi)] = 0
        x = np.fft.irfft(spec, n)
    return x * rms / math.sqrt(float(np.mean(x * x)))


def welch(x: np.ndarray, seg: int) -> tuple[np.ndarray, np.ndarray]:
    """The one-sided spectral density of x (units^2/Hz) by Welch's method: segments of seg samples, no window and no
    overlap, the mean of |FFT|^2 2/(FS seg) over the segments. Gives back the frequencies and the densities, without
    the bin at zero."""
    m = len(x) // seg
    acc = np.zeros(seg // 2 + 1)
    for k in range(m):
        acc += np.abs(np.fft.rfft(x[k * seg:(k + 1) * seg])) ** 2
    s = acc * 2 / (FS * seg * m)
    f = np.fft.rfftfreq(seg, 1 / FS)
    return f[1:], s[1:]


def noise_source(c, p, q, label: str | None = None, r: float = 0.2, current: bool = False, color: str = "ink",
                 side: int = 1):
    """A source of noise from p to q: a circle with a short ragged trace inside, its leads, and its label on the left
    side (side=1) or the right (side=-1). current=True adds an arrow beside the circle, pointing from p to q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    u = d / float(np.hypot(*d))
    n = np.array([-u[1], u[0]])
    m = (p + q) / 2
    c.path([p, m - r * u], color=color, width=PART)
    c.path([m + r * u, q], color=color, width=PART)
    c.circle(m, r, color=color, width=PART)
    ys = (0.0, 0.5, -0.3, 0.7, -0.6, 0.2, -0.4, 0.55, -0.15, 0.0)
    c.path([m + 0.62 * r * (2 * k / (len(ys) - 1) - 1) * n + 0.45 * r * y * u for k, y in enumerate(ys)],
           color=color, width=PART)
    if current:
        c.path([m - 0.7 * r * u - side * (r + 0.09) * n, m + 0.7 * r * u - side * (r + 0.09) * n], color=color,
               width=PART, arrow="->")
    if label:
        c.label(m + side * (r + 0.04) * n, label, pos=math.degrees(math.atan2(side * n[1], side * n[0])),
                color=color)


def amplifier(c, at, s: float = 0.7, color: str = "ink"):
    """An amplifier: a triangle of height s whose left side is centred on `at`, pointing right. Gives back the points
    of its input and its output leads."""
    x, y = float(at[0]), float(at[1])
    h, w = s / 2, 0.9 * s
    c.path([(x, y + h), (x + w, y), (x, y - h)], color=color, width=PART, closed=True)
    return (x, y), (x + w, y)


# ---------------------------------------------------------------------------------------------- the opening record
SEED_OPEN = 7
GAIN_OPEN = 1000
LO_OPEN, HI_OPEN = 20.0, 20000.0
RMS_OPEN = GAIN_OPEN * math.sqrt(johnson(1e6) * (HI_OPEN - LO_OPEN))   # V at the output
N_OPEN = 2 * FS                                                         # a record of 2 s
assert abs(RMS_OPEN - 17.98e-3) < 0.01e-3


def opening_record() -> np.ndarray:
    """The output of fig:nse-opening, in mV: 2 s of the noise of 1 Mohm times 1000, in 20 Hz to 20 kHz."""
    return white(N_OPEN, SEED_OPEN, LO_OPEN, HI_OPEN, RMS_OPEN * 1e3)


# ---------------------------------------------------------------------------------------------- 1/f noise and hum
E_W, F_CORNER = 8e-9, 100.0                  # the white floor (V/sqrt Hz) and the corner of fig:nse-flicker


def flicker(f: float) -> float:
    """The spectral density (V^2/Hz) of eq:nse-flicker for E_W and F_CORNER."""
    return E_W ** 2 * (1 + F_CORNER / f)


PER_DECADE = math.sqrt(E_W ** 2 * F_CORNER * math.log(10))
assert abs(PER_DECADE - 121.4e-9) < 0.1e-9
assert abs(math.sqrt(E_W ** 2 * (19980 + F_CORNER * math.log(1000))) - 1.150e-6) < 0.001e-6
assert abs(math.sqrt(E_W ** 2 * 19980) - 1.131e-6) < 0.001e-6
assert abs(math.sqrt(E_W ** 2 * F_CORNER * math.log(100)) - 171.7e-9) < 0.1e-9
assert abs(math.sqrt(E_W ** 2 * 9.9) - 25.2e-9) < 0.1e-9
assert abs(2 * math.pi * 50 * 1e-6 * 10e-4 - 0.314e-6) < 0.001e-6
assert abs(2 * math.pi * 50 * 1e-12 * 230 - 72.3e-9) < 0.1e-9


# ---------------------------------------------------------------------------------------------- the moving figure nse-johnson
N_J, SEG_J = 16384, 512                      # the samples of the record (0.34 s) and of each segment of its spectrum


def lcg_gauss(n: int, seed: int = 12345) -> list[float]:
    """n numbers of unit spread, the same on every run: each is the sum of 12 uniform numbers less 6, from the linear
    congruential generator s -> (1664525 s + 1013904223) mod 2^32, started at seed, as _e2_06.noise. The moving
    figures of the chapter make the same numbers."""
    s, out = seed, []
    for _ in range(n):
        acc = 0.0
        for _ in range(12):
            s = (1664525 * s + 1013904223) % 4294967296
            acc += (s + 0.5) / 4294967296
        out.append(acc - 6.0)
    return out


def band_noise(sv: float, band: float, n: int = N_J, seed: int = 12345) -> np.ndarray:
    """n samples at FS of a white noise of the spectral density sv (V^2/Hz) kept to 0..band (Hz): lcg_gauss scaled to
    the rms value sqrt(sv FS/2) of the full band, with the Fourier bins above band set to zero (n a power of 2)."""
    x = np.array(lcg_gauss(n, seed)) * math.sqrt(sv * FS / 2)
    spec = np.fft.rfft(x)
    spec[np.fft.rfftfreq(n, 1 / FS) > band] = 0
    return np.fft.irfft(spec, n)
