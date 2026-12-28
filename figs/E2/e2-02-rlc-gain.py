"""E2, Chapter 2, fig:sig-rlc-gain. The gains in dB of the RLC band-pass and low-pass of Example ex:sig-bandpass,
L = 10 mH and C = 100 nF (f_0 = 5033 Hz), for R = 100, 316 and 1000 ohm (Q = 3.16, 1.00, 0.316), against log10 f
from 100 Hz to 100 kHz.

(a) The band-pass, Eq. eq:sig-bandpass: 0 dB at f_0 for every Q, and the bandwidth of Q = 3.16 marked at -3 dB from
f_- = 4300 Hz to f_+ = 5891 Hz. (b) The low-pass, Eq. eq:sig-lowpass2: +10.0 dB at f_0 and a peak of +10.1 dB at
4905 Hz for Q = 3.16, and -40 dB per decade far above.
"""

import math

from _e2_02 import F0, R_RLC, bandpass, db, log_ticks, lowpass2, q_of

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L0 = math.log10(F0)
GAMMA = R_RLC[0] / (2 * 10.0e-3)
W1 = math.sqrt((2 * math.pi * F0) ** 2 + GAMMA ** 2)
F_LO, F_HI = (W1 - GAMMA) / (2 * math.pi), (W1 + GAMMA) / (2 * math.pi)
X_PEAK = math.sqrt(1 - 1 / (2 * q_of(R_RLC[0]) ** 2))
assert round(F_LO) == 4300 and round(F_HI) == 5891
assert abs(db(bandpass(F_LO / F0, q_of(R_RLC[0]))) + 3.0103) < 1e-3
assert round(db(lowpass2(1.0, q_of(R_RLC[0]))), 1) == 10.0 and round(db(lowpass2(X_PEAK, q_of(R_RLC[0]))), 1) == 10.1
assert round(X_PEAK * F0) == 4905

STYLES = (("ink", "solid"), ("accent", "solid"), ("ink", "dashed"))
NAMES = {2: r"100\ \mathrm{Hz}", 4: r"10\ \mathrm{kHz}"}

ALT = ("Two graphs of gain in decibels against the frequency on a logarithmic axis from 100 hertz to 100 kilohertz, "
       "each with three curves: Q of 3.16 solid, Q of 1.00 in colour, and Q of 0.316 dashed. In the first, the "
       "band-pass, every curve peaks at 0 decibels at the centre, 5.03 kilohertz, and falls on both sides; the curve "
       "of the largest Q is the narrowest, and a short bar at minus 3 decibels marks its bandwidth, from 4300 to "
       "5891 hertz. In the second, the low-pass, all three curves are flat at 0 decibels at low frequency. Near the "
       "centre the solid curve rises to a peak of plus 10.1 decibels, the coloured curve to about plus 1 decibel, and "
       "the dashed curve sags below 0. Far above, all three fall together along a straight line, 40 decibels for "
       "each factor of ten.")


def gains(c, f, h, y0, y1):
    log_ticks(c, f, 2, 5, y0, NAMES)
    for lg in range(2, 6):
        c.path([f(lg, y0), f(lg, y1)], color="light", width=style.GRID)
    for r, (col, dash) in zip(R_RLC, STYLES):
        q = q_of(r)
        f.curve(lambda lg, q=q: max(db(h(10 ** (lg - L0), q)), y0), 2, 5, color=col, dash=dash,
                width=style.CURVE if col == "accent" else style.VECTOR * 1.25, n=400)


@figure("e2-02-rlc-gain", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def rlc_gain(a, b):
    f = ph.Frame(a, (2, 5), (-50, 5), box=(0, 0, 2.1, 1.4))
    f.axes("", r"G_\mathrm{dB}", "", "", xticks=[], yticks=[-40, -20, 0], yticklabels=["-40", "-20", "0"], xat=-50)
    gains(a, f, bandpass, -50, 5)
    lo, hi = math.log10(F_LO), math.log10(F_HI)
    a.path([f(lo, -3), f(hi, -3)], color="ink", width=1.6)
    # the name of the bar sits below the peak, where no curve passes, with a leader up to the bar
    a.path([f(L0, -5), f(L0, -30)], color="ink", width=style.CONSTR)
    a.label(f(L0, -30), r"\Delta f", pos="below", size="footnotesize")
    a.label(f(L0, 0), "f_0", pos="above", size="footnotesize")
    a.caption = "band-pass"
    g = ph.Frame(b, (2, 5), (-60, 15), box=(0, 0, 2.1, 1.4))
    g.axes("", r"G_\mathrm{dB}", "", "", xticks=[], yticks=[-60, -40, -20, 0],
           yticklabels=["-60", "-40", "-20", "0"], xat=-60)
    gains(b, g, lowpass2, -60, 15)
    lp_ = math.log10(X_PEAK * F0)
    g.point(lp_, db(lowpass2(X_PEAK, q_of(R_RLC[0]))), r=1.5)
    b.label(g(lp_, db(lowpass2(X_PEAK, q_of(R_RLC[0])))), r"+10.1\ \mathrm{dB}", pos="left", size="footnotesize")
    b.label(g(4.45, -40 * (4.45 - L0)), r"-40\ \mathrm{dB/decade}", pos="above right", size="footnotesize")
    b.caption = "low-pass"
