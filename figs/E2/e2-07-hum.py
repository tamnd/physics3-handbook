"""E2, Chapter 7, fig:nse-hum. A simulated record at the input of a sound card: 8 s of white noise of 20 nV/sqrt Hz
(_e2_07.white, seed 31) plus lines of hum at 50 Hz and its multiples, of rms values 1.0, 0.15, 0.5, 0.15 and
0.3 uV at 50, 100, 150, 200 and 250 Hz. Its spectral density by Welch's method (_e2_07.welch) twice: with bins of
10 Hz (segments of 4800 samples) and of 2.5 Hz (19 200 samples). Each line sits whole in one bin, since the segments
hold whole periods of 50 Hz, so its density is (rms)^2 / bin above the floor: it stands twice as high, in the root, for bins four
times narrower, while the floor stays at 20 nV/sqrt Hz. Root of the density in nV/sqrt Hz on a log scale, 0 to 300 Hz.
"""

import math

import numpy as np
from _e2_07 import FS, welch, white

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

FLOOR = 20e-9
LINES = ((50, 1.0e-6), (100, 0.15e-6), (150, 0.5e-6), (200, 0.15e-6), (250, 0.3e-6))
PHASES = (0.3, 1.9, 4.0, 2.6, 5.1)
N = 8 * FS
T = np.arange(N) / FS
X = white(N, 31, rms=FLOOR * math.sqrt(FS / 2))
for (fl, a), ph0 in zip(LINES, PHASES):
    X = X + a * math.sqrt(2) * np.sin(2 * math.pi * fl * T + ph0)
SPECS = []
for seg in (4800, 19200):
    fr, s = welch(X, seg)
    keep = fr <= 300
    fr, s = fr[keep], s[keep]
    b = FS / seg
    for fl, a in LINES:
        k = int(round(fl / b)) - 1
        assert abs(fr[k] - fl) < 1e-9 and abs(math.sqrt(s[k] / (a * a / b + FLOOR ** 2)) - 1) < 0.1, (seg, fl)
    floor = [math.sqrt(v) for f_, v in zip(fr, s) if min(abs(f_ - fl) for fl, _ in LINES) > 1.5 * b]
    assert abs(float(np.median(floor)) / FLOOR - 1) < 0.15, (seg, float(np.median(floor)))
    assert max(math.sqrt(v) for v in s) < 1e-6
    SPECS.append((b, fr, s))

ALT = ("A graph of the noise density at the input of a sound card, in nanovolts per root hertz on a logarithmic "
       "scale from 1 to 1000, against the frequency from 0 to 300 hertz. Two ragged curves lie along a floor near 20 "
       "nanovolts per root hertz. Narrow peaks stand up from both at 50, 100, 150, 200 and 250 hertz, tallest at 50 "
       "and next at 150. The curve made with bins of 2.5 hertz has peaks twice as tall as the curve made with bins "
       "of 10 hertz, while its floor is at the same height.")


@figure("e2-07-hum", size=(FULL, 2.2), alt=ALT)
def hum(c):
    f = ph.Frame(c, (0, 300), (0, 3), box=(0, 0, 3.9, 1.7))
    f.axes("f", r"\sqrt{S_V}", "Hz", r"nV/\sqrt{Hz}", xticks=[0, 50, 100, 150, 200, 250, 300], yticks=[0, 1, 2, 3],
           yticklabels=["1", "10", "100", "1000"], grid=False)
    for (b, fr, s), color, width in zip(SPECS, ("ink", "accent"), (style.CTRL, style.VECTOR)):
        xs = [0.0] + [float(v) for v in fr]
        ys = [math.log10(math.sqrt(float(s[0])) / 1e-9)] + [math.log10(math.sqrt(float(v)) / 1e-9) for v in s]
        f.curve((xs, ys), color=color, width=width)
    c.label(f(300, 2.85), r"\mathrm{bins\ of}\ 2.5\ \mathrm{Hz}", pos="left", size="footnotesize", color="accent")
    c.label(f(300, 2.55), r"\mathrm{bins\ of}\ 10\ \mathrm{Hz}", pos="left", size="footnotesize")
    c.label(f(300, 0.7), r"\mathrm{floor}\ 20\ \mathrm{nV}/\sqrt{\mathrm{Hz}}", pos="left", size="footnotesize")
