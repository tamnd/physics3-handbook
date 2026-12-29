"""E2, Chapter 7, fig:nse-johnson. The Johnson noise of 100 kohm at 293.15 K, 40.2 nV/sqrt Hz, simulated in a band
from 0 to 20 kHz (_e2_07.band_noise: 16 384 samples at 48 000 each second from the generator of the chapter, the
bins above the band set to zero). (a) The first 5 ms, 5.7 uV rms in theory, sqrt(4 k_B T R B), and within 3 % in the
record (checked below). (b) The root of its spectral density by Welch's method in segments of 512 samples (bins of
93.75 Hz, 32 segments), flat at 40 nV/sqrt Hz to the edge of the band. The moving figure nse-johnson draws the same
with R, T and the band as inputs.
"""

import math

import numpy as np
from _e2_07 import FS, SEG_J, band_noise, johnson, welch

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R, B = 1e5, 20000.0
SV = johnson(R)
X = band_noise(SV, B)
RMS = math.sqrt(SV * B)
REC = math.sqrt(float(np.mean(X * X)))
F, S = welch(X, SEG_J)
FLAT = float(np.mean(S[F < B - 200]))
N5 = int(0.005 * FS)
assert abs(math.sqrt(SV) - 40.2e-9) < 0.05e-9 and abs(RMS - 5.69e-6) < 0.01e-6 and abs(REC / RMS - 1) < 0.03
assert abs(math.sqrt(FLAT / SV) - 1) < 0.03 and max(abs(X[:N5 + 1])) < 20e-6

ALT = ("Two graphs. The first shows a ragged noise voltage against time from 0 to 5 milliseconds, on a scale from "
       "minus 20 to 20 microvolts, marked 5.7 microvolts rms. The second shows the root of its spectral density "
       "against the frequency from 0 to 24 kilohertz: a jagged line that scatters about a flat dashed level at 40 "
       "nanovolts per root hertz up to 20 kilohertz, the edge of the band, and drops to zero above it.")


@figure("e2-07-johnson", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def johnson_fig(a, b):
    f = ph.Frame(a, (0, 5), (-20, 20), box=(0, 0, 2.2, 1.5))
    f.axes("t", "v", "ms", "µV", xticks=[0, 1, 2, 3, 4, 5], yticks=[-20, -10, 0, 10, 20], grid=False, xat=-20)
    a.path([f(0, 0), f(5, 0)], color="muted", width=style.CONSTR)
    f.curve(([k / FS * 1e3 for k in range(N5 + 1)], list(X[:N5 + 1] / 1e-6)), color="accent", width=style.VECTOR)
    a.label(f(5, 24), r"5.7\ \mu\mathrm{V\ rms}", pos="left", size="footnotesize", gap=2)
    a.caption = "the trace"
    g = ph.Frame(b, (0, 24), (0, 80), box=(0, 0, 2.2, 1.5))
    g.axes("f", r"\sqrt{S_V}", "kHz", r"nV/\sqrt{Hz}", xticks=[0, 5, 10, 15, 20], yticks=[0, 20, 40, 60, 80],
           grid=False)
    g.curve((list(F / 1000), list(np.sqrt(S) / 1e-9)), color="accent", width=0.6)
    b.path([g(0, math.sqrt(SV) / 1e-9), g(B / 1000, math.sqrt(SV) / 1e-9)], color="ink", dash="dashed",
           width=style.VECTOR)
    b.caption = "its spectral density"
