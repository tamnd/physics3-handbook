"""M2, Chapter 9, fig:fou-leakage. The DFT of 1 s of a tone sampled 1024 times per second (bins 1 Hz apart), in dB
below the tone, from sims/M2/fourier (tone.csv). (a) A tone at 100 Hz, on a bin: one line. (b) A tone at 100.5 Hz,
half way between two bins: with no window (the rectangle) the line leaks into many bins and falls slowly; with the
Hann window the peak is wider but the leakage falls fast."""

import os

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_09 import HERE

ALT = ("Two plots of level in decibels from minus 100 to 0 against frequency from 80 to 120 hertz, one dot for each "
       "bin. (a) A tone on a bin: one dot at 0 decibels at 100 hertz, all others below the bottom. (b) A tone half "
       "way between two bins. With no window, the dots fall slowly from about minus 4 decibels at the peak to about "
       "minus 35 decibels 20 bins away. With the Hann window, the dots fall fast, below minus 80 decibels 20 bins "
       "away.")


def db(a):
    return 20 * np.log10(np.maximum(a, 1e-5))


@figure("m2-09-leakage", size=(FULL, 2.4), panels=2, share=True, alt=ALT)
def leakage(a, b):
    d = ph.read_table(os.path.join(HERE, "..", "..", "sims", "M2", "fourier", "out", "tone.csv"))
    k = (d["f_Hz"] >= 80) & (d["f_Hz"] <= 120)
    f = d["f_Hz"][k]
    for c, cols, cap in ((a, (("tone_100Hz_rect", "ink", False),), "on a bin"),
                         (b, (("tone_100.5Hz_rect", "ink", True), ("tone_100.5Hz_hann", "accent", False)),
                          "between two bins")):
        fr = ph.Frame(c, (79, 121), (-100, 5), box=(0, 0, 4.4, 2.9))
        fr.axes("f", "\\text{level}", "Hz", "dB", xticks=[80, 90, 100, 110, 120], yticks=[-100, -80, -60, -40, -20, 0],
                grid=True)
        for col, color, hollow in cols:
            v = db(d[col][k])
            keep = v >= -100
            fr.curve((f[keep], v[keep]), color=color, width=style.CONSTR)
            for x, y in zip(f[keep], v[keep]):
                fr.point(x, y, color=color, hollow=hollow, r=1.3)
        c.caption = cap
    r = db(d["tone_100.5Hz_rect"][d["f_Hz"] == 120])[0]
    h = db(d["tone_100.5Hz_hann"][d["f_Hz"] == 120])[0]
    assert -40 < r < -25 and h < -80, (r, h)
    fb = ph.Frame(b, (79, 121), (-100, 5), box=(0, 0, 4.4, 2.9))
    b.label(fb(111, -30), "\\text{no window}", pos="above right", gap=2)
    b.label(fb(112, -62), "\\text{Hann}", pos="right", color="accent", gap=2)
