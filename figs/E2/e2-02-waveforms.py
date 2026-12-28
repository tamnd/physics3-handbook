"""E2, Chapter 2, fig:sig-waveforms. Five kinds of signal over the same two periods.

(a) DC, a steady level. (b) A sine. (c) A square wave. (d) A train of short pulses, on for a tenth of each period.
(e) Noise: Gaussian numbers about a mean of zero, from a fixed seed, smoothed a little, as an illustration; no
measurement is behind it.
"""

import math

import numpy as np

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Five small graphs of voltage against time over the same two periods. The first is a flat line, a steady "
       "voltage. The second is a sine. The third is a square wave that jumps between two levels. The fourth is a row "
       "of narrow pulses, two in the stretch shown. The fifth is noise, a jagged trace that wanders at random about "
       "zero.")

RNG = np.random.default_rng(20261228)
NOISE_T = np.linspace(0, 2, 161)
NOISE_V = np.convolve(RNG.normal(0, 0.45, 165), np.ones(5) / 5 * 1.6, mode="valid")[:161]


def frame(c, caption: str):
    f = ph.Frame(c, (0, 2), (-1.3, 1.3), box=(0, 0, 0.85, 0.85))
    f.axes("t", "", "", "", xticks=[], yticks=[], grid=False, xat=0)
    c.caption = caption
    return f


@figure("e2-02-waveforms", size=(FULL, 1.25), panels=5, alt=ALT)
def waveforms(a, b, c, d, e):
    f = frame(a, "DC")
    f.curve(([0, 2], [0.8, 0.8]))
    f = frame(b, "sine")
    f.curve(lambda t: math.sin(2 * math.pi * t), 0, 2)
    f = frame(c, "square wave")
    xs, ys = [0.0], [0.8]
    for k in range(2):
        xs += [k + 0.5, k + 0.5, k + 1.0, k + 1.0]
        ys += [0.8, -0.8, -0.8, 0.8]
    f.curve((xs[:-1], ys[:-1]))
    f = frame(d, "pulses")
    xs, ys = [0.0], [0.0]
    for k in range(2):
        xs += [k + 0.3, k + 0.3, k + 0.4, k + 0.4]
        ys += [0.0, 1.0, 1.0, 0.0]
    xs.append(2.0)
    ys.append(0.0)
    f.curve((xs, ys))
    f = frame(e, "noise")
    f.curve((list(NOISE_T), list(np.clip(NOISE_V, -1.25, 1.25))), width=0.8)
