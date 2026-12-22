"""F4, Chapter 3, fig:ftr-exr-dft-decay. The discrete transform of a sampled decay, with and without the half sample.

f(t) = e^(-gamma t) for t >= 0, sampled with gamma T_s = 0.1, N = 100 samples (the record to gamma t = 10).
(a) e^(-gamma t) (dashed, zero before 0) and the samples (dots) against gamma t from -1 to 5, the sample at t = 0 an
open circle. (b) Re(gamma T_s F_k) with all samples (dots) and with the first sample halved (open circles), at
omega_k/gamma = 2 pi k/10 for k = 0..15, on 1/(1 + u^2) (accent), u = omega/gamma from 0 to 10. At k = 0 the values
are 1.0508332 and 1.0008332 (asserted, the record end adds e^(-10) x 1.05); the dots lie 0.05 above the curve to
within 0.003 for k <= 15, the open circles within 0.003 of it (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

G, N = 0.1, 100
n = np.arange(N)
fn = np.exp(-G * n)
K = np.arange(16)
U = 2 * math.pi * K / (N * G)
E = np.exp(-2j * math.pi * np.outer(K, n) / N)
FULLS = G * (E * fn).sum(axis=1)
HALF = FULLS - G / 2
assert abs(FULLS[0].real - G / (1 - math.exp(-G)) * (1 - math.exp(-G * N))) < 1e-12
assert round(FULLS[0].real, 4) == 1.0508 and round(HALF[0].real, 4) == 1.0008
L = 1 / (1 + U ** 2)
assert np.max(abs(FULLS.real - L - 0.05)) < 3e-3 and np.max(abs(HALF.real - L)) < 3e-3

ALT = ("(a) A graph against the time times the rate from minus 1 to 5: a dashed curve is zero before 0, jumps to 1 "
       "and decays; dots sit on it every 0.1, and the first one, at the jump, is an open circle. (b) A graph against "
       "the frequency over the rate from 0 to 10: a coloured bell that falls from 1, with dots a little above it and "
       "open circles on it.")


@figure("f4-03-exr-dft-decay", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def exr_dft_decay(a, b):
    f = ph.Frame(a, (-1, 5), (0, 1.15), box=(0, 0, 2.3, 1.6))
    f.axes("\\gamma t", "", xticks=[-1, 0, 1, 2, 3, 4, 5], yticks=[0, 0.5, 1], grid=False)
    t = np.linspace(0, 5, 501)
    f.curve((np.concatenate([[-1.0, 0.0], t]), np.concatenate([[0.0, 0.0], np.exp(-t)])), color="ink",
            width=style.CTRL, dash="dashed")
    for k in range(1, 51):
        f.point(G * k, math.exp(-G * k), r=1.2)
    f.point(0.0, 1.0, r=1.6, hollow=True)
    a.caption = "the samples"

    g = ph.Frame(b, (0, 10), (0, 1.15), box=(0, 0, 2.3, 1.6))
    g.axes("\\omega/\\gamma", "", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 0.5, 1], grid=False)
    u = np.linspace(0, 10, 501)
    g.curve((u, 1 / (1 + u ** 2)), color="accent", width=style.CURVE)
    for x, y in zip(U, FULLS.real, strict=True):
        g.point(x, y, r=1.5)
    for x, y in zip(U, HALF.real, strict=True):
        g.point(x, y, r=1.7, hollow=True)
    b.caption = "the real part of the transform"
