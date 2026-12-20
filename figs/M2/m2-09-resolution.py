"""M2, Chapter 9, fig:fou-resolution. The Hann spectra of N = 64 samples of two tones, cos(2 pi 20 n/N) and
r cos(2 pi (20 + d) n/N + pi/2), with the spacing d = 1.1, 2.1 and 3.1 bins. Solid: equal sizes, r = 1. Dashed:
r = 0.15, a line 16.5 dB below the other. The level is in dB below the largest value; the short ticks mark the two
frequencies. The spectrum is computed at any frequency, as in sims/M2/fourier."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_09 import amplitude

ALT = ("Three plots, for two tones 1.1, 2.1 and 3.1 bins apart, of level in decibels from minus 40 to 0 against "
       "frequency in bins. Each plot has two curves. When the tones have equal sizes, they make one broad peak at "
       "1.1 bins and two peaks at 2.1 and 3.1 bins. When the second tone is 16.5 decibels weaker, it makes no peak "
       "of its own at 1.1 bins, a small peak at 2.1 bins and a clear peak at 3.1 bins.")

N = 64
DS = (1.1, 2.1, 3.1)


def spectrum(d, r, f):
    n = np.arange(N)
    x = np.cos(2 * np.pi * 20 * n / N) + r * np.cos(2 * np.pi * (20 + d) * n / N + np.pi / 2)
    a = amplitude(x, 1.0 / N, f)
    return 20 * np.log10(np.maximum(a / a.max(), 1e-3))


def maxima(v):
    return int(np.sum((v[1:-1] > v[:-2]) & (v[1:-1] > v[2:]) & (v[1:-1] > -20)))


@figure("m2-09-resolution", size=(FULL, 2.2), panels=3, share=True, alt=ALT)
def resolution(a, b, c):
    f = np.linspace(16, 26, 1001)
    peaks = {}
    for cv, d in zip((a, b, c), DS):
        fr = ph.Frame(cv, (16, 26), (-40, 8), box=(0, 0, 3.0, 2.8))
        fr.axes("f", "\\text{level}", "\\text{bins}", "dB", xticks=[16, 20, 24], yticks=[-40, -20, 0], grid=True)
        for r, col, dash in ((1.0, "ink", "solid"), (0.15, "accent", "dashed")):
            v = spectrum(d, r, f)
            peaks[(d, r)] = maxima(v)
            fr.curve((f, np.maximum(v, -40)), color=col, width=style.CURVE, dash=dash)
        for x in (20, 20 + d):
            cv.tick(fr(x, -40), (0, 1), length=5, color="ink")
        cv.caption = f"{d} bins apart"
    assert [peaks[(d, 1.0)] for d in DS] == [1, 2, 2], peaks
    assert [peaks[(d, 0.15)] for d in DS] == [1, 2, 2], peaks
