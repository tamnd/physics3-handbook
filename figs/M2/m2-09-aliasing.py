"""M2, Chapter 9, fig:fou-aliasing. (a) Tones of 300 Hz and 100 Hz, cos(2 pi f t), through the same samples taken
400 times per second over 20 ms. (b) The frequency seen in the DFT against the frequency of the tone, at f_s = 400 Hz:
the line folds at the Nyquist frequency f_s/2 = 200 Hz. Dots: the peaks that sims/M2/fourier finds (aliasing.csv)."""

import os

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_09 import HERE

ALT = ("(a) A fast wave of 300 hertz and a slow wave of 100 hertz over 20 milliseconds. Dots taken 400 times a "
       "second lie on both waves, so the samples cannot tell them apart. (b) The frequency seen against the true "
       "frequency from 0 to 800 hertz: a zigzag that rises from 0 to 200 hertz, falls back to 0 at 400 hertz, rises "
       "again to 200 at 600 and falls to 0 at 800. Dots from the simulation lie on the zigzag. A dashed line marks "
       "the Nyquist frequency of 200 hertz.")

FS = 400.0


@figure("m2-09-aliasing", size=(FULL, 2.4), panels=2, ratios=(1.15, 1), share=False, alt=ALT)
def aliasing(a, b):
    fa = ph.Frame(a, (0, 20), (-1.25, 1.25), box=(0, 0, 4.6, 2.9))
    fa.axes("t", "x", "ms", "", xticks=[0, 5, 10, 15, 20], yticks=[-1, 0, 1], grid=False, xat=-1.25)
    fa.curve(lambda t: np.cos(2 * np.pi * 0.3 * t), 0, 20, color="muted", width=style.VECTOR, n=800)
    fa.curve(lambda t: np.cos(2 * np.pi * 0.1 * t), 0, 20, color="accent", width=style.CURVE, n=400)
    tn = np.arange(0, 20.01, 2.5)
    assert np.allclose(np.cos(2 * np.pi * 0.3 * tn), np.cos(2 * np.pi * 0.1 * tn))
    for t in tn:
        fa.point(t, np.cos(2 * np.pi * 0.1 * t), color="ink", r=2)
    a.label(fa(10, 1), "100\\ \\mathrm{Hz}", pos="above", color="accent", gap=4)
    a.label(fa(50 / 3, 1), "300\\ \\mathrm{Hz}", pos="above", color="muted", gap=4)
    a.caption = "one set of samples"
    fb = ph.Frame(b, (0, 800), (0, 260), box=(0, 0, 3.9, 2.9))
    fb.axes("f", "f_{\\text{seen}}", "Hz", "Hz", xticks=[0, 200, 400, 600, 800], yticks=[0, 100, 200], grid=False)
    b.segment(fb(0, 200), fb(800, 200), color="muted", width=style.CONSTR, dash="dashed")
    b.label(fb(800, 200), "f_\\mathrm{s}/2", pos="above left", gap=2)
    fb.curve(([0, 200, 400, 600, 800], [0, 200, 0, 200, 0]), color="accent", width=style.CURVE)
    d = ph.read_table(os.path.join(HERE, "..", "..", "sims", "M2", "fourier", "out", "aliasing.csv"))
    assert np.allclose(d["f_peak_Hz"], np.abs(d["f_in_Hz"] - FS * np.round(d["f_in_Hz"] / FS)))
    for f, p in zip(d["f_in_Hz"][2::4], d["f_peak_Hz"][2::4]):
        fb.point(f, p, color="ink", r=1.4)
    fb.point(300, 100, color="ink", hollow=True, r=3)
    b.segment(fb(312, 112), fb(345, 148), color="ink", width=style.CTRL)
    b.label(fb(405, 163), "300 \\to 100", pos="center")
    b.caption = "the frequency seen"
