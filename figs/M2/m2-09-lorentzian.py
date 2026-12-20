"""M2, Chapter 9, fig:fou-lorentzian. Two notes at f_0 = 100 Hz with the amplitude e^{-gamma t/2}: gamma = 4 1/s
(Q = 2 pi f_0/gamma = 157) and gamma = 12 1/s (Q = 52.4). (a) The band between the envelopes. (b) The power spectrum
|X|^2 divided by its peak, the Lorentzian 1/(1 + (4 pi (f - f_0)/gamma)^2), with the full width gamma/(2 pi) at half
height marked. The dots are the power spectrum that sims/M2/fourier computes by the DFT for gamma = 4 1/s
(decay.csv, the run -gamma 2, which sets the rate gamma/2 of the amplitude)."""

import os

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_09 import HERE

ALT = ("(a) Two shaded bands that shrink with time from 1 to 0 over 1.5 seconds, the envelopes of two notes; the "
       "one that decays faster is gone after half a second. (b) The power spectra of the two notes from 97 to 103 "
       "hertz, each a peak at 100 hertz with height 1. The slow note gives a narrow peak, 0.64 hertz wide at half "
       "height; the fast note gives a peak three times wider, 1.91 hertz. Dots computed by the simulation lie on the "
       "narrow peak.")

F0 = 100.0
GS = (4.0, 12.0)


@figure("m2-09-lorentzian", size=(FULL, 2.3), panels=2, ratios=(1, 1.2), share=False, alt=ALT)
def lorentzian(a, b):
    fa = ph.Frame(a, (0, 1.5), (-1.1, 1.1), box=(0, 0, 4, 2.8))
    fa.axes("t", "x", "s", "", xticks=[0, 0.5, 1, 1.5], yticks=[-1, 0, 1], grid=False, xat=-1.1)
    t = np.linspace(0, 1.5, 301)
    for g, col, k in ((4.0, "accent", 0.8), (12.0, "ink", 0.6)):
        e = np.exp(-g * t / 2)
        a.path(np.vstack([fa.pts(t, e), fa.pts(t[::-1], -e[::-1])]), color=None, closed=True,
               fill=f"{'accent' if col == 'accent' else 'ink'}!{int(100 * (1 - k))}")
        fa.curve((t, e), color=col, width=style.CTRL)
        fa.curve((t, -e), color=col, width=style.CTRL)
    a.label(fa(0.9, np.exp(-1.8)), "\\gamma = 4\\ \\mathrm{s^{-1}}", pos="above right", color="accent")
    a.segment(fa(0.12, np.exp(-0.72)), fa(0.3, 0.8), color="ink", width=style.CTRL)
    a.label(fa(0.3, 0.8), "\\gamma = 12\\ \\mathrm{s^{-1}}", pos="right", color="ink", gap=2)
    a.caption = "the envelopes"
    fb = ph.Frame(b, (97, 103), (0, 1.12), box=(0, 0, 4.8, 2.8))
    fb.axes("f", "|X|^2", "Hz", "", xticks=[97, 98, 99, 100, 101, 102, 103], yticks=[0, 0.5, 1], grid=False)
    for g, col in zip(GS, ("accent", "ink")):
        fb.curve(lambda f: 1 / (1 + (4 * np.pi * (f - F0) / g) ** 2), 97, 103, color=col, n=600)
        w = g / (2 * np.pi)
        b.segment(fb(F0 - w / 2, 0.5), fb(F0 + w / 2, 0.5), color=col, width=style.VECTOR)
        for s in (-1, 1):
            b.tick(fb(F0 + s * w / 2, 0.5), (0, 1), length=4, color=col)
    b.label(fb(F0 + 1.95 / 2, 0.5), "1.91\\ \\mathrm{Hz}", pos="right", color="ink", gap=3)
    b.segment(fb(F0 + 0.32, 0.5), fb(F0 + 1.5, 0.8), color="accent", width=style.CTRL)
    b.label(fb(F0 + 1.5, 0.8), "0.64\\ \\mathrm{Hz}", pos="right", color="accent", gap=2)
    d = ph.read_table(os.path.join(HERE, "..", "..", "sims", "M2", "fourier", "out", "decay.csv"))
    k = (d["f_Hz"] >= 97) & (d["f_Hz"] <= 103)
    f, p = d["f_Hz"][k][::8], d["power"][k][::8]
    assert np.max(np.abs(d["power"][k] - 1 / (1 + (4 * np.pi * (d["f_Hz"][k] - F0) / 4.0) ** 2))) < 0.03
    for x, y in zip(f, p):
        fb.point(x, y, color="ink", r=1.1)
    b.caption = "the power spectra"
