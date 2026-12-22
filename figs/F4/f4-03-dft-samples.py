"""F4, Chapter 3, fig:ftr-dft-samples. The discrete transform of a Gaussian pulse samples its transform.

sigma = 1.0 ms, T_s = 0.5 ms, N = 32 samples at t_n = n T_s for n from -16 to 15 (the record from -8 ms to 7.5 ms).
F_k = sum f_n e^(-2 pi i k n/N) for k = 0..31; T_s F_k is real to 1e-12 (asserted). (a) The pulse e^(-t^2/2 sigma^2)
(dashed) and its samples (dots), against t in ms from -8 to 8. (b) T_s F_k/(sigma sqrt(2 pi)) (dots) at nu_k = k/(N
T_s) = k x 62.5 Hz, with k > 16 drawn at nu_k - 2 kHz, on e^(-(2 pi sigma nu)^2/2) (accent), against nu in kHz from -1
to 1; every dot lies within 1e-8 of the curve (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SIG, TS, N = 1.0, 0.5, 32
NN = np.arange(-16, 16)
FN = np.exp(-(NN * TS) ** 2 / (2 * SIG ** 2))
K = np.arange(N)
FK = TS * (FN[None, :] * np.exp(-2j * math.pi * np.outer(K, NN) / N)).sum(axis=1)
assert np.max(abs(FK.imag)) < 1e-12
NU = K / (N * TS)
NU = np.where(K > 16, NU - 1 / TS, NU)
VAL = FK.real / (SIG * math.sqrt(2 * math.pi))
TRUE = np.exp(-(2 * math.pi * SIG * NU) ** 2 / 2)
assert np.max(abs(VAL - TRUE)) < 1e-8 and abs(NU[16] - 1.0) < 1e-12

ALT = ("(a) A graph against the time from minus 8 to 8 milliseconds: a dashed bell of height 1 and 32 dots on it, "
       "half a millisecond apart. (b) A graph against the frequency from minus 1 to 1 kilohertz: a coloured bell of "
       "height 1 with 32 dots on it, 62.5 hertz apart.")


@figure("f4-03-dft-samples", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def dft_samples(a, b):
    f = ph.Frame(a, (-8, 8), (0, 1.1), box=(0, 0, 2.3, 1.6))
    f.axes("t", "", "ms", "", xticks=[-8, -4, 0, 4, 8], yticks=[0, 0.5, 1], grid=False)
    t = np.linspace(-8, 8, 801)
    f.curve((t, np.exp(-t ** 2 / 2)), color="ink", width=style.CTRL, dash="dashed")
    for x, y in zip(NN * TS, FN, strict=True):
        f.point(x, y, r=1.5)
    a.caption = "the samples"

    g = ph.Frame(b, (-1, 1), (0, 1.1), box=(0, 0, 2.3, 1.6))
    g.axes("\\nu", "", "kHz", "", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[0, 0.5, 1], grid=False)
    nu = np.linspace(-1, 1, 801)
    g.curve((nu, np.exp(-(2 * math.pi * SIG * nu) ** 2 / 2)), color="accent", width=style.CURVE)
    for x, y in zip(NU, VAL, strict=True):
        g.point(x, y, r=1.5)
    b.caption = "the discrete transform"
