"""M2, Chapter 9, fig:fou-widths. (a) Three pulses with the same rms width sigma_t = 1 ms (the rms width of |x|^2):
a Gaussian, a two-sided exponential and a Hann pulse cos^2(pi t/L) on |t| < L/2. (b) The plane of sigma_t and
sigma_f on log axes: the line sigma_f = 1/(4 pi sigma_t), which only a Gaussian reaches, and the region below it,
which no signal reaches. Dots: a Gaussian with sigma_t = 0.3 ms (sigma_f = 265 Hz), a two-sided exponential with
sigma_t = 1 ms (product 0.1125) and a Hann pulse with sigma_t = 3 ms (product 0.0817)."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("(a) Three pulses with the same rms width of 1 millisecond: a Gaussian bell, a sharp peak that falls off "
       "exponentially on both sides, and a smooth Hann pulse that ends at plus and minus 3.5 milliseconds. (b) A "
       "plot with the time width from 0.1 to 10 milliseconds across and the frequency width from 10 to 1000 hertz "
       "up, both on log scales. A straight falling line marks the product 1 over 4 pi; the shaded region below it "
       "is forbidden. A Gaussian sits on the line; an exponential pulse and a Hann pulse sit above it.")


def widths(t, x):
    """The rms widths of |x|^2 in time and of |X|^2 in frequency, by sums (t in s)."""
    dt = t[1] - t[0]
    p = np.abs(x) ** 2
    st = math.sqrt(np.sum(t ** 2 * p) / np.sum(p))
    f = np.fft.fftfreq(len(t), dt)
    P = np.abs(np.fft.fft(x)) ** 2
    sf = math.sqrt(np.sum(f ** 2 * P) / np.sum(P))
    return st, sf


def pulses(s):
    """The three pulses with sigma_t = s (s): Gaussian, two-sided exponential, Hann."""
    t0 = 2 * math.sqrt(math.pi) * s
    a = math.sqrt(2) * s
    L = s * math.pi / math.sqrt(math.pi ** 2 / 12 - 5 / 8)   # sigma_t of cos^2(pi t/L) is 0.14145 L
    return (lambda t: np.exp(-math.pi * t ** 2 / t0 ** 2),
            lambda t: np.exp(-np.abs(t) / a),
            lambda t: np.where(np.abs(t) < L / 2, np.cos(np.pi * t / L) ** 2, 0.0)), L


@figure("m2-09-widths", size=(FULL, 2.4), panels=2, ratios=(1, 1), share=False, alt=ALT)
def widths_fig(a, b):
    tt = np.linspace(-0.2, 0.2, 2 ** 20)
    (g, e, h), L = pulses(1e-3)
    prods = []
    for fn in (g, e, h):
        st, sf = widths(tt, fn(tt))
        assert abs(st - 1e-3) < 2e-5, st
        prods.append(st * sf)
    assert abs(prods[0] - 1 / (4 * math.pi)) < 2e-4
    assert abs(prods[1] - 1 / (2 * math.sqrt(2) * math.pi)) < 2e-3
    assert abs(prods[2] - 0.0817) < 5e-4, prods
    fa = ph.Frame(a, (-4, 4), (0, 1.15), box=(0, 0, 4.2, 2.9))
    fa.axes("t", "x", "ms", "", xticks=[-4, -2, 0, 2, 4], yticks=[0, 1], grid=False, yat=-4)
    t = np.linspace(-4, 4, 1601)
    for fn, col, dash, name, xy, pos in ((g, "accent", "solid", "\\text{Gaussian}", (-1.6, 0.9), "left"),
                                         (e, "ink", "solid", "\\text{exponential}", (1.0, 1.05), "right"),
                                         (h, "ink", "dashed", "\\text{Hann}", (2.8, 0.6), "right")):
        fa.curve((t, fn(t * 1e-3)), color=col, width=style.CURVE, dash=dash)
        a.label(fa(*xy), name, pos=pos, color=col, gap=3)
    a.segment(fa(2.3, float(h(2.3e-3))), fa(2.8, 0.6), color="ink", width=style.CTRL)
    a.caption = "$\\sigma_t = 1\\ \\mathrm{ms}$"
    # (b) on log axes: u = log10(sigma_t / ms), v = log10(sigma_f / Hz)
    fb = ph.Frame(b, (-1, 1), (1, 3), box=(0, 0, 4.2, 2.9))
    fb.axes("\\sigma_t", "\\sigma_f", "ms", "Hz", xticks=[-1, 0, 1], xticklabels=["0.1", "1", "10"],
            yticks=[1, 2, 3], yticklabels=["10", "100", "1000"], grid=False, yat=-1, xat=1)
    def bound(u):
        return math.log10(1 / (4 * math.pi * 10 ** u * 1e-3))
    us = np.linspace(-1, 1, 101)
    vs = np.array([bound(u) for u in us])
    keep = vs >= 1
    pts = [fb(u, v) for u, v in zip(us[keep], vs[keep])]
    b.path(pts + [fb(1, 1), fb(-1, 1)], color=None, closed=True, fill="ink!12")
    fb.curve((us[keep], vs[keep]), color="ink", width=style.CURVE)
    b.label(fb(-0.95, 1.2), "\\text{forbidden}", pos="right")
    b.label(fb(0.3, bound(0.3)), "\\sigma_t\\sigma_f = 1/(4\\pi)", pos="below left", gap=3)
    for s, p, col, name in ((0.3, 1 / (4 * math.pi), "accent", "\\text{Gaussian}"),
                            (1.0, prods[1], "ink", "\\text{exponential}"),
                            (3.0, prods[2], "ink", "\\text{Hann}")):
        u, v = math.log10(s), math.log10(p / (s * 1e-3))
        fb.point(u, v, color=col, r=2)
        b.label(fb(u, v), name, pos="above right", color=col, gap=3)
    b.caption = "the bound"
