"""M2, Chapter 9, fig:fou-dft-comb. The DFT |X_j|/N of N = 16 samples of cos(2 pi 3n/16) + 0.5 cos(2 pi 5n/16), for
j = 0 to 15. Bin j is the frequency j delta f = j f_s/N. The bins above N/2 (the Nyquist frequency f_s/2) repeat the
bins below it: X_{N-j} is the complex conjugate of X_j for real samples, so they stand for the negative
frequencies -(N-j) delta f."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Sixteen bars for the bins 0 to 15 of a DFT of 16 samples. There are bars of height 0.5 at bins 3 and 13 and "
       "bars of height 0.25 at bins 5 and 11, and nothing elsewhere. A dashed line at bin 8 marks the Nyquist "
       "frequency, half the sampling rate. The bins above 8 mirror the bins below it and stand for negative "
       "frequencies.")

N = 16


@figure("m2-09-dft-comb", size=(FULL, 2.0), alt=ALT)
def comb(c):
    n = np.arange(N)
    x = np.cos(2 * np.pi * 3 * n / N) + 0.5 * np.cos(2 * np.pi * 5 * n / N)
    X = np.fft.fft(x)
    a = np.abs(X) / N
    assert np.allclose(a[[3, 13, 5, 11]], [0.5, 0.5, 0.25, 0.25]) and np.allclose(X[1:], np.conj(X[1:][::-1]))
    fr = ph.Frame(c, (-0.7, 15.7), (0, 0.62), box=(0, 0, 12.6, 3.5))
    fr.axes("j", "|X_j|/N", xticks=list(range(16)), yticks=[0, 0.25, 0.5], grid=False, yat=-0.7)
    for j in n:
        if a[j] > 1e-9:
            col = "accent" if j <= N // 2 else "muted"
            c.polygon([fr(j - 0.3, 0), fr(j + 0.3, 0), fr(j + 0.3, a[j]), fr(j - 0.3, a[j])], fill=col, color=None)
    c.segment(fr(8, 0), fr(8, 0.6), color="ink", width=style.CONSTR, dash="dashed")
    c.label(fr(8, 0.6), "f_\\mathrm{s}/2", pos="above", gap=2)
    c.label(fr(3, 0.5), "3\\delta f", pos="above", gap=2, color="accent")
    c.label(fr(13, 0.5), "-3\\delta f", pos="above", gap=2, color="muted")
    c.label(fr(5, 0.25), "5\\delta f", pos="above", gap=2, color="accent")
    c.label(fr(11, 0.25), "-5\\delta f", pos="above", gap=2, color="muted")
