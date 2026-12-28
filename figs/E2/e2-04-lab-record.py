"""E2, Chapter 4, fig:trn-lab-record. The simulated record of lab:trn-amp, the two tables of the text, with the model.

(a) The gain v_c/v_A against the frequency. The model: I_C = 0.947 mA, g_m = I_C/V_T, a collector load
R_C' = 4.7 kohm || 16.7 kohm = 3.566 kohm (the output divider and the card input behind 10 uF), and in the emitter
100 ohm plus 820 ohm || 22 uF, seen from the base side as (beta + 1)/beta times its impedance:
A = R_C'/(1/g_m + 100 ohm + Z_E2 (beta + 1)/beta). Midband 28.05; the bypass corner near 65 Hz.

(b) The second-harmonic distortion at 1 kHz against the amplitude at the collector, from a discrete Fourier transform
of one cycle of the current, with the 100 ohm in place and with a wire across it (the bypassed 820 ohm is then a short
for signals). The record was simulated from the same models with a noise of 0.2 %.
"""

import math

from _e2_02 import log_ticks
from _e2_04 import BETA, V_T

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

IC, RC_LOAD, RE1, RE2, CE = 0.947e-3, 3566.0, 100.0, 820.0, 22e-6
GM = IC / V_T
N = 256


def gain(f: float) -> float:
    w = 2 * math.pi * f
    ze2 = 1 / (1 / RE2 + 1j * w * CE)
    return abs(RC_LOAD / (1 / GM + RE1 + ze2 * (BETA + 1) / BETA))


def wave(v: float, r: float) -> list[float]:
    out = []
    for n in range(N):
        u = v * math.cos(2 * math.pi * n / N)
        if r == 0.0:
            out.append(IC * math.expm1(u / V_T))
            continue
        lo, hi = -IC * (1 - 1e-12), IC * 50
        for _ in range(70):
            m = (lo + hi) / 2
            if V_T * math.log1p(m / IC) + r * m > u:
                hi = m
            else:
                lo = m
        out.append(lo)
    return out


def harmonic(w: list[float], k: int) -> float:
    re = sum(w[n] * math.cos(2 * math.pi * k * n / N) for n in range(N))
    im = sum(w[n] * math.sin(2 * math.pi * k * n / N) for n in range(N))
    return 2 * math.hypot(re, im) / N


def point(v: float, r: float) -> tuple[float, float]:
    """The collector amplitude (V) and the distortion (%) for the amplitude v at node A."""
    w = wave(v, r)
    h1 = harmonic(w, 1)
    return h1 * RC_LOAD, 100 * harmonic(w, 2) / h1


# the record of the text: f (Hz), gain; and the card amplitude (V) with the collector (V) and HD_2 (%) of each case
GAIN = ((20, 8.9), (30, 12.1), (50, 17.2), (70, 20.5), (100, 23.5), (200, 26.7), (500, 27.8), (1000, 28.1),
        (2000, 27.9), (5000, 28.0), (10000, 28.2), (20000, 28.0))
DEG = ((0.1, 0.058, 0.09), (0.2, 0.116, 0.18), (0.5, 0.29, 0.46), (1.0, 0.58, 0.93))
WIRE = ((0.1, 0.27, 2.0), (0.2, 0.55, 4.0), (0.5, 1.39, 10.0))
A_NODE = 0.02075                                   # the amplitude at node A per volt of the card
assert abs(gain(1e4) - 28.05) < 0.02
for fq, g in GAIN:
    assert abs(g - gain(fq)) < 0.25, (fq, g, gain(fq))
for rows, r in ((DEG, RE1), (WIRE, 0.0)):
    for card, vc, hd in rows:
        mv, mh = point(card * A_NODE, r)
        assert abs(vc - mv) < 0.01 * max(1.0, vc) + 0.006 and abs(hd - mh) < 0.06 + 0.01 * hd, (card, mv, mh)

NAMES = {1: r"10\ \mathrm{Hz}", 2: r"100\ \mathrm{Hz}", 3: r"1\ \mathrm{kHz}", 4: r"10\ \mathrm{kHz}"}
LO, HI = 1.0, math.log10(3e4)

ALT = ("Two graphs, each marked simulated. The first shows the gain, from 0 to 30, against the frequency on a "
       "logarithmic axis from 10 hertz to 30 kilohertz. The dots lie on a model curve that is flat at 28 from a few "
       "hundred hertz up and falls at the low end, through 17 at 50 hertz to 9 at 20 hertz. The second graph shows the "
       "second-harmonic distortion in percent, from 0 to 12, against the amplitude at the collector, from 0 to 1.5 "
       "volts. Two straight lines start at zero. With the 100 ohm resistor in place the dots reach only 0.9 percent at "
       "0.58 volts; with a wire across it the open dots climb to 10 percent at 1.39 volts, about five times as steep.")


@figure("e2-04-lab-record", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def lab_record(a, b):
    f = ph.Frame(a, (LO, HI), (0, 30), box=(0, 0, 2.1, 1.5))
    f.axes("", "A", "", "", xticks=[], yticks=[0, 10, 20, 30], xat=0)
    log_ticks(a, f, 1, 4, 0, NAMES)
    c3 = math.log10(3e4)
    a.tick(f(c3, 0), (0, 1), length=1.6)
    for lg in range(1, 5):
        a.path([f(lg, 0), f(lg, 30)], color="light", width=style.GRID)
    f.curve(lambda lg: gain(10 ** lg), LO, HI, n=400)
    for fq, g in GAIN:
        f.point(math.log10(fq), g, r=1.6, color="ink")
    a.text(f(2.6, 10), "simulated", size="footnotesize", color="muted")
    a.caption = "gain"
    g = ph.Frame(b, (0, 1.5), (0, 12), box=(0, 0, 2.1, 1.5))
    g.axes("v_\\mathrm{c}", r"\mathrm{HD}_2", "V", r"\%", xticks=[0, 0.5, 1.0, 1.5],
           xticklabels=["0", "0.5", "1.0", "1.5"], yticks=[0, 4, 8, 12], grid=True)
    for r, top, width in ((RE1, 60e-3, style.VECTOR), (0.0, 12e-3, None)):
        pts = [point(top * k / 40, r) for k in range(1, 41)]
        pts = [p for p in pts if p[0] <= 1.5 and p[1] <= 12]
        xs, ys = [0.0] + [p[0] for p in pts], [0.0] + [p[1] for p in pts]
        if width is None:
            g.curve((xs, ys))
        else:
            g.curve((xs, ys), color="ink", width=width)
    for _, vc, hd in DEG:
        g.point(vc, hd, r=1.6, color="ink")
    for _, vc, hd in WIRE:
        g.point(vc, hd, r=1.6, hollow=True)
    b.label(g(0.8, 5.8), r"\text{wire across}", pos="above left", size="footnotesize", gap=3, halo=True)
    y_deg = point(1.1 / RC_LOAD / GM * (1 + GM * RE1), RE1)[1]
    b.label(g(1.1, y_deg), r"100\ \Omega", pos="above", size="footnotesize",
            gap=4, halo=True)
    b.text(g(0.95, 9.5), "simulated", size="footnotesize", color="muted")
    b.caption = "second-harmonic distortion"
