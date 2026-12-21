"""M2, Chapter 9, fig:fou-exr-two-bins. The DFT with no window of 0.5 s of a tone of 0.80 V at 440.6 Hz, sampled at
8 kHz, for exr:fou-two-bins: the amplitude 2|X_j|/N on the bins from 428 to 452 Hz (2 Hz apart), with the values of
the two largest bins."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Thirteen bars, one every 2 hertz from 428 to 452 hertz. The two tallest are at 440 hertz, 0.687 volts, and "
       "at 442 hertz, 0.294 volts. The others are much shorter and fall off on both sides.")

RATE, N, F, A = 8000.0, 4000, 440.6, 0.80


def bins():
    n = np.arange(N)
    X = np.fft.rfft(A * np.cos(2 * math.pi * F * n / RATE))
    f = np.fft.rfftfreq(N, 1 / RATE)
    keep = (f >= 427) & (f <= 453)
    return f[keep], 2 * np.abs(X[keep]) / N


@figure("m2-09-exr-two-bins", size=(FULL, 2.2), alt=ALT)
def exr_two_bins(c):
    f, a = bins()
    i = int(np.argmax(a))
    assert abs(f[i] - 440) < 1e-9 and abs(a[i] - 0.687) < 1e-3 and abs(a[i + 1] - 0.294) < 2e-3
    fr = ph.Frame(c, (426, 454), (0, 0.8), box=(0, 0, 8.0, 3.0))
    fr.axes("f", "\\text{amplitude}", "Hz", "V", xticks=[428, 432, 436, 440, 444, 448, 452],
            yticks=[0, 0.2, 0.4, 0.6, 0.8], grid=True)
    for ff, v in zip(f, a):
        c.segment(fr(ff, 0), fr(ff, v), color="accent", width=style.VECTOR * 2.2)
    for k in (i, i + 1):
        c.label(fr(f[k], a[k]), f"{a[k]:.3f}", pos="above", gap=2)
