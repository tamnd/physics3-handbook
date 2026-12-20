"""Make the simulated readings of the wine glass lab of M2, Chapter 3 (lab:rsn-glass-resonance).

These are simulated readings, not a measurement. Nothing is fetched: the script computes the readings from a model
of a glass and writes them, so that the analysis of Section 3.7 can be repeated and checked. A real run of the lab
should take their place (see the doubt issue named in README.md).

The model. The rim of the glass rings in its lowest mode with f0 = 810.0 Hz and Q = 900, so its damping rate is
gamma = 2 pi f0 / Q = 5.655 1/s, the full width of its resonance is f0 / Q = 0.900 Hz, and a free ring has the
amplitude envelope exp(-gamma t / 2), with the decay time 2 / gamma = 0.354 s.

The sweep. One phone plays a steady tone at the frequency f, from 808.0 Hz to 812.0 Hz in steps of 0.1 Hz, each
for 3 s; the other phone, close to the rim, reads the amplitude of the sound in the last 2 s of each tone, when the
glass has reached its steady state. The glass radiates in proportion to the velocity of its rim, so its sound has
the complex amplitude A_g H(f), with H = i w gamma / (w0^2 - w^2 + i gamma w), w = 2 pi f, which is 1 at f0. The
microphone also hears the tone itself, the direct sound, taken in step with the force on the glass, with the
amplitude d = 0.030 in the same units as A_g = 1.000. The reading is |A_g H + d|, times (1 + e) with e a random
error of standard deviation 0.015, rounded to 0.001.

The ring-down. A gentle tap at t = 0 starts a free ring with the envelope A_0 exp(-gamma t / 2), A_0 = 1.000 (in
units of its own). The envelope is read every 0.05 s from 0 to 1.50 s. The noise of the room adds to it in
quadrature, sqrt(A^2 + n^2) with n = 0.004, and each reading gets a random error of standard deviation 0.02 times
itself, and is rounded to 0.0001.

The second glass, for exr:rsn-glass-data. A second glass with f0 = 1240.0 Hz and Q = 700 is tapped in the same way;
its envelope is read every 0.05 s from 0 to 0.60 s, with the same noise of the room and the same random error.

The random errors come from Python's random.gauss with the seed 2026: the sweep first, then the ring, then the
second glass.

Run: python fetch.py  (standard library only). It writes extract/sweep.csv (columns f_hz, amplitude),
extract/ring.csv and extract/second.csv (columns t_s, amplitude) and SHA256SUMS. The amplitudes are in arbitrary units:
a phone reports the level of a sound in units of its own.
"""
import cmath
import hashlib
import math
import os
import random

F0, Q = 810.0, 900.0
GAMMA = 2 * math.pi * F0 / Q
A_G, D, SIG_SWEEP = 1.000, 0.030, 0.015
A_0, NOISE, SIG_RING = 1.000, 0.004, 0.02
F2, Q2 = 1240.0, 700.0
GAMMA2 = 2 * math.pi * F2 / Q2
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")


def response(f: float) -> complex:
    """The velocity response of the rim, 1 at f0: i w gamma / (w0^2 - w^2 + i gamma w)."""
    w, w0 = 2 * math.pi * f, 2 * math.pi * F0
    return 1j * w * GAMMA / (w0 * w0 - w * w + 1j * GAMMA * w)


def main() -> None:
    rng = random.Random(2026)
    os.makedirs(OUT, exist_ok=True)
    sweep = ["f_hz,amplitude"]
    for i in range(41):
        f = 808.0 + 0.1 * i
        a = abs(A_G * response(f) + D) * (1 + rng.gauss(0, SIG_SWEEP))
        sweep.append(f"{f:.1f},{a:.3f}")
    ring = ["t_s,amplitude"]
    for i in range(31):
        t = 0.05 * i
        a = math.hypot(A_0 * math.exp(-GAMMA * t / 2), NOISE) * (1 + rng.gauss(0, SIG_RING))
        ring.append(f"{t:.2f},{a:.4f}")
    second = ["t_s,amplitude"]
    for i in range(13):
        t = 0.05 * i
        a = math.hypot(A_0 * math.exp(-GAMMA2 * t / 2), NOISE) * (1 + rng.gauss(0, SIG_RING))
        second.append(f"{t:.2f},{a:.4f}")
    sums = []
    for name, lines in (("ring.csv", ring), ("second.csv", second), ("sweep.csv", sweep)):
        text = "\n".join(lines) + "\n"
        with open(os.path.join(OUT, name), "w", newline="\n") as fh:
            fh.write(text)
        sums.append(f"{hashlib.sha256(text.encode()).hexdigest()}  extract/{name}")
    with open(os.path.join(HERE, "SHA256SUMS"), "w", newline="\n") as fh:
        fh.write("\n".join(sums) + "\n")


assert abs(abs(response(F0)) - 1) < 1e-12 and abs(cmath.phase(response(F0))) < 1e-12
if __name__ == "__main__":
    main()
