"""Make the simulated readings of the glass lab of F6, Chapter 3 (lab:nlf-glass).

These are simulated readings, not a measurement. Nothing is fetched: the script computes the readings from a model
of a tapped glass and of the spectrum that a phone shows, and writes them, so that the analysis of Section 3.6 can be
repeated and checked. A real run of the lab should take their place.

The sound. A tap at t0 = 0.0200 s starts a free ring of the rim, the pressure p(t) = A exp(-(t - t0)/tau)
sin(2 pi f0 (t - t0)) for t >= t0 and 0 before. Its power spectrum is the resonance curve of eq:nlf-lorentz with the
full width Gamma = 1/(pi tau), and its amplitude spectrum is the square root of that curve.

- The glass held by its bowl, which the hand damps: f0 = 784.0 Hz, Gamma = 12.0 Hz, so tau = 26.5 ms and
  Q = f0/Gamma = 65.3; A = 0.30.
- The same glass held by its stem, which rings freely: f0 = 790.0 Hz, Gamma = 0.80 Hz, so tau = 0.398 s and
  Q = 988; A = 0.30.

The room adds white noise of standard deviation 0.020 to each sample (the full scale of the microphone is 1).

The phone. An app such as phyphox (Audio Spectrum) samples the sound at fs = 48 000 Hz, takes a block of N = 16 384
samples (0.341 s), and shows the magnitude of its discrete Fourier transform at the frequencies k fs/N, 2.930 Hz
apart. The model takes the block with no window, starting at t = 0, and reports the amplitude 2000 |X_k| / N in the
units of the app, rounded to 0.001. The extract keeps the frequencies from 600 to 1000 Hz (bins 205 to 341).

The random numbers come from Python's random.gauss with the seed 2026: the samples of the held glass first, then
those of the free glass.

Run: python fetch.py  (standard library only). It writes extract/held.csv and extract/free.csv (columns f_hz,
amplitude) and SHA256SUMS. python fetch.py --check checks the extract against SHA256SUMS.
"""
import cmath
import hashlib
import math
import os
import random
import sys

FS, N, T0, NOISE = 48000.0, 16384, 0.0200, 0.020
GLASSES = (("held.csv", 784.0, 12.0, 0.30), ("free.csv", 790.0, 0.80, 0.30))
K_LO, K_HI = 205, 341
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")


def samples(f0: float, gamma: float, a: float, rng: random.Random) -> list[float]:
    """The N samples of one block: the ring that starts at T0, plus the noise of the room."""
    tau = 1 / (math.pi * gamma)
    out = []
    for n in range(N):
        t = n / FS
        p = a * math.exp(-(t - T0) / tau) * math.sin(2 * math.pi * f0 * (t - T0)) if t >= T0 else 0.0
        out.append(p + rng.gauss(0, NOISE))
    return out


def spectrum(x: list[float]) -> list[str]:
    """The rows f_hz, amplitude of the bins K_LO to K_HI: 2000 |X_k| / N, with X_k = sum x_n exp(-2 pi i k n / N)."""
    rows = ["f_hz,amplitude"]
    for k in range(K_LO, K_HI + 1):
        w = cmath.exp(-2j * math.pi * k / N)
        z, s = 1 + 0j, 0j
        for v in x:
            s += v * z
            z *= w
        rows.append(f"{k * FS / N:.3f},{2000 * abs(s) / N:.3f}")
    return rows


def main() -> None:
    rng = random.Random(2026)
    os.makedirs(OUT, exist_ok=True)
    sums = []
    for name, f0, gamma, a in GLASSES:
        text = "\n".join(spectrum(samples(f0, gamma, a, rng))) + "\n"
        with open(os.path.join(OUT, name), "w", newline="\n") as fh:
            fh.write(text)
        sums.append(f"{hashlib.sha256(text.encode()).hexdigest()}  extract/{name}")
    with open(os.path.join(HERE, "SHA256SUMS"), "w", newline="\n") as fh:
        fh.write("\n".join(sorted(sums, key=lambda s: s.split()[1])) + "\n")


def check() -> None:
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as fh:
        for line in fh:
            want, name = line.split()
            with open(os.path.join(HERE, name), "rb") as g:
                got = hashlib.sha256(g.read()).hexdigest()
            if got != want:
                sys.exit(f"{name}: SHA-256 differs from SHA256SUMS")
    print("extract matches SHA256SUMS")


if __name__ == "__main__":
    check() if sys.argv[1:] == ["--check"] else main()
