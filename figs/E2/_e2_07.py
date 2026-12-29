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


# ---------------------------------------------------------------------------------------------- the noise of an amplifier
T0 = 290.0                                   # K, the standard temperature of a noise figure
OPA = (8e-9, 3e-15)                          # e_n (V/sqrt Hz) and i_n (A/sqrt Hz) of the OPA2134 at 1 kHz [ti2024opa2134]
NE = (3.5e-9, 0.4e-12)                       # the same for the NE5534A [ti2014ne5534]
EN_CORNER = 90.0                             # Hz, the 1/f corner that fits the e_n curve of the OPA2134
OPA_DOTS = ((1, 80), (10, 25), (100, 12), (1000, 8), (10000, 8))   # (Hz, nV/sqrt Hz) read by eye from its curve


def amp_total(chip, rs: float, t: float = T_ROOM) -> float:
    """eq:nse-amp-total: the spectral density (V^2/Hz) at the input of the chip (e_n, i_n) with a source rs (ohm)."""
    en, i_n = chip
    return en ** 2 + (i_n * rs) ** 2 + johnson(rs, t)


def noise_factor(chip, rs: float) -> float:
    """eq:nse-noise-figure: the noise factor F of the chip with the source rs at T0."""
    en, i_n = chip
    return 1 + (en ** 2 + (i_n * rs) ** 2) / johnson(rs, T0)


def db(x: float) -> float:
    return 10 * math.log10(x)


def r_opt(chip) -> float:
    return chip[0] / chip[1]


assert abs(r_opt(OPA) - 2.667e6) < 0.001e6 and abs(db(noise_factor(OPA, r_opt(OPA))) - 0.013) < 0.001
assert abs(r_opt(NE) - 8.75e3) < 0.01e3 and abs(noise_factor(NE, r_opt(NE)) - 1.175) < 0.001
assert abs(noise_factor(OPA, 1e4) - 1.400) < 0.001 and abs(db(noise_factor(OPA, 1e4)) - 1.46) < 0.005
assert abs(db(noise_factor(NE, 1e4)) - 0.71) < 0.005 and abs(db(noise_factor(NE, 5e3)) - 0.80) < 0.005
assert abs(math.sqrt(johnson(1e4, T0)) - 12.66e-9) < 0.01e-9
assert abs(math.sqrt(amp_total(OPA, 1e5)) - 41.0e-9) < 0.05e-9 and abs(OPA[0] ** 2 / amp_total(OPA, 1e5) - 0.038) < 0.001
assert abs(OPA[0] ** 2 / (4 * KB * T_ROOM) - 3953) < 1 and abs(NE[0] ** 2 / (4 * KB * T_ROOM) - 757) < 1
assert abs(4 * KB * T_ROOM / OPA[1] ** 2 - 1.80e9) < 0.01e9 and abs(4 * KB * T_ROOM / NE[1] ** 2 - 101.2e3) < 0.1e3
assert abs(math.sqrt(2 * QE * 500e-9) - 0.40e-12) < 0.005e-12
assert abs(math.sqrt(OPA[0] ** 2 + johnson(990)) - 8.94e-9) < 0.01e-9
assert abs(math.sqrt(OPA[0] ** 2 + johnson(1e6 / 101)) - 14.98e-9) < 0.01e-9


# ---------------------------------------------------------------------------------------------- the simulated lab records
# lab:nse-johnson-kb and lab:nse-shot-e share one amplifier (two OPA2134 stages, gains 101 and 11), the sound card and
# the program. A record is the spectrum of 60 segments of 1 s: each bin of 1 Hz is the true density times a gamma
# number of shape 60 (the mean of 60 squared Gaussian sizes), from random.Random(seed). The true model holds what the
# reader does not know: the temperature 1.3 K above the thermometer, 0.2 K in the ice, a capacitance of 17 pF where
# the reader takes 15 pF, and a meter that reads the calibration sine 0.6 % high.
GAIN_LAB = 101 * 11
R_PAR = 100e3 * 1e3 / 101e3                  # R_f || R_g of the first stage
CARD = 0.25e-6 / GAIN_LAB                    # the floor of the card, referred to the input (V/sqrt Hz)
C_TRUE, C_EST = 17e-12, 15e-12               # F, at the input: true, and the reader's estimate
CAL = 1.006 ** 2
T_ROOM_TRUE, T_ROOM_READ = 294.45, 294.15    # K
T_ICE_TRUE, T_ICE_READ = 273.35, 273.15
M_LAB = 60
LO_LAB, HI_LAB = 400, 1600
HUM_LAB = {1: 40e-9, 2: 8e-9, 3: 15e-9, 4: 3e-9, 5: 6e-9, 6: 2e-9, 7: 3e-9}   # V rms of the lines at n 50 Hz


def keep(f: int) -> bool:
    """True for a bin of the band of the labs, 400 to 1600 Hz, more than 3 Hz from a multiple of 50 Hz."""
    return LO_LAB <= f <= HI_LAB and min(f % 50, 50 - f % 50) > 3


BAND_LAB = [f for f in range(LO_LAB, HI_LAB + 1) if keep(f)]
assert len(BAND_LAB) == 1032


def hum(f: int) -> float:
    """The mean square (V^2) of the line of hum in the bin at f (Hz): HUM_LAB, and 7 nV/n for n > 7."""
    if f % 50:
        return 0.0
    n = f // 50
    a = HUM_LAB.get(n, 1e-9 * 7 / n)
    return a * a


def lab_model(f: int, r: float, t: float, i: float = 0.0) -> float:
    """The true spectral density at the input (V^2/Hz) at f with a source r (ohm) at t (K) carrying a current i (A)."""
    amp = OPA[0] ** 2 * (1 + EN_CORNER / f) + 4 * KB * T_ROOM_TRUE * R_PAR + CARD ** 2
    src = (johnson(r, t) + shot(i) * r * r) / (1 + (2 * math.pi * f * r * C_TRUE) ** 2)
    return amp + src + (OPA[1] * r) ** 2 + hum(f)


def lab_spectrum(r: float, t: float, seed: int, i: float = 0.0, fmax: int = HI_LAB) -> list[float]:
    """One record as the program gives it, referred to the input with the reader's calibration: the bins of 1 Hz
    from 1 Hz to fmax (V^2/Hz)."""
    rng = random.Random(seed)
    return [lab_model(f, r, t, i) * rng.gammavariate(M_LAB, 1.0 / M_LAB) * CAL for f in range(1, fmax + 1)]


def band_mean(s: list[float]) -> float:
    return sum(s[f - 1] for f in BAND_LAB) / len(BAND_LAB)


def hmean(r: float, c: float = C_EST) -> float:
    """The mean over the band of |H|^2 = 1/(1 + (2 pi f r c)^2), the loss of the source noise to the capacitance."""
    return sum(1 / (1 + (2 * math.pi * f * r * c) ** 2) for f in BAND_LAB) / len(BAND_LAB)


JOHNSON_RUNS = [  # (name, R as measured, true T, read T, seed)
    ("wire", 0.0, T_ROOM_TRUE, T_ROOM_READ, 101),
    ("10k", 10.02e3, T_ROOM_TRUE, T_ROOM_READ, 102),
    ("47k", 46.9e3, T_ROOM_TRUE, T_ROOM_READ, 103),
    ("100k", 99.7e3, T_ROOM_TRUE, T_ROOM_READ, 104),
    ("220k", 219.4e3, T_ROOM_TRUE, T_ROOM_READ, 105),
    ("470k", 468.5e3, T_ROOM_TRUE, T_ROOM_READ, 106),
    ("1M", 996.2e3, T_ROOM_TRUE, T_ROOM_READ, 107),
    ("470k ice", 468.5e3, T_ICE_TRUE, T_ICE_READ, 108),
    ("1M ice", 996.2e3, T_ICE_TRUE, T_ICE_READ, 109),
    ("wire end", 0.0, T_ROOM_TRUE, T_ROOM_READ, 110),
]


def johnson_record() -> dict:
    """The analysis of the sample record of lab:nse-johnson-kb, as the text gives it: the band means S (V^2/Hz) by
    run, S0 from the two runs of the wire, the excess (S - S0)/hmean by run, and the fits through the origin of the
    excess against R at room temperature and in ice, with k_B = slope/(4 T_read)."""
    means = {name: band_mean(lab_spectrum(r, t, seed)) for name, r, t, _, seed in JOHNSON_RUNS}
    s0 = (means["wire"] + means["wire end"]) / 2
    excess = {name: (means[name] - s0) / hmean(r) for name, r, _, _, _ in JOHNSON_RUNS if r > 0}
    room = [(r, excess[n]) for n, r, _, _, _ in JOHNSON_RUNS if r > 0 and "ice" not in n]
    ice = [(r, excess[n]) for n, r, _, _, _ in JOHNSON_RUNS if "ice" in n]
    sl = sum(x * y for x, y in room) / sum(x * x for x, _ in room)
    sli = sum(x * y for x, y in ice) / sum(x * x for x, _ in ice)
    return {"means": means, "s0": s0, "excess": excess, "slope": sl, "slope_ice": sli,
            "k": sl / (4 * T_ROOM_READ), "k_ice": sli / (4 * T_ICE_READ)}


RL_TRUE, RL_READ = 10.03e3, 9.98e3           # ohm, the load of the photodiode: true, and as the meter reads it
SHOT_RUNS = [("dark", 0.0, 251), ("2", 2.1e-6, 252), ("5", 5.2e-6, 253), ("10", 10.4e-6, 254), ("20", 19.8e-6, 255),
             ("35", 35.3e-6, 256), ("50", 49.6e-6, 257)]   # (name, true current, seed)


def shot_record() -> dict:
    """The analysis of the sample record of lab:nse-shot-e: by run the DC voltage on R_L as read (0.1 mV), the current
    V/RL_READ and the band mean S; the straight line S = a + b I by least squares, b with its standard error, and
    e = b/(2 RL_READ^2)."""
    rows = []
    for name, i, seed in SHOT_RUNS:
        v = round(i * RL_TRUE * 1e3, 1) / 1e3
        rows.append((name, v, v / RL_READ, band_mean(lab_spectrum(RL_TRUE, T_ROOM_TRUE, seed, i=i))))
    xs, ys = [x[2] for x in rows], [x[3] for x in rows]
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    a = my - b * mx
    sb = math.sqrt(sum((y - a - b * x) ** 2 for x, y in zip(xs, ys)) / (n - 2) / sxx)
    return {"rows": rows, "a": a, "b": b, "sb": sb, "e": b / (2 * RL_READ ** 2)}
