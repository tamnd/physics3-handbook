"""E2, Chapter 7: the numbers and tools of the figures of the second half of Noise (sections 5 to 7).

The noise of an amplifier from its data sheet (e_n and i_n of the OPA2134 and the NE5534A), the noise factor, and the
simulated records of the two labs: the band means of lab:nse-johnson-kb and lab:nse-shot-e, made from random.Random
with fixed seeds, so that every figure draws the same numbers as the text. The constants and the Johnson and shot
noise come from _e2_07, which this module leaves as it was.
"""

from __future__ import annotations

import math
import random

from _e2_07 import KB, QE, T_ROOM, johnson, shot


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
