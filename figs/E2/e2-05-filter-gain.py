"""E2, Chapter 5, fig:opa-filter-gain. The gains in dB of the active filters of fig:opa-active-filters, against
log10 f.

(a) The band-pass of ex:opa-band, eq:opa-bandpass with R_f / R_in = 10, f_in = 159 Hz and f_f = 3.39 kHz, from
10 Hz to 100 kHz, with its straight-line sketch dashed (20 dB between the corners, 20 dB per decade on each side).
The true curve peaks at 19.6 dB at 734 Hz, the geometric mean of the corners, and is 19.5 dB at 1 kHz.

(b) The Sallen-Key low-pass of ex:opa-sallen-key, eq:opa-sallen-key with f_0 = 1.07 kHz and Q = 0.742 (solid), and
an RC low-pass of the same corner (dashed), from 100 Hz to 100 kHz: at 10 kHz they give -38.8 and -19.4 dB.
"""

import math

from _e2_02 import log_ticks

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R_IN, C_IN, R_F, C_F = 10e3, 100e-9, 100e3, 470e-12
R, C1, C2 = 10e3, 22e-9, 10e-9
F_IN, F_F = 1 / (2 * math.pi * R_IN * C_IN), 1 / (2 * math.pi * R_F * C_F)
F_0, Q = 1 / (2 * math.pi * R * math.sqrt(C1 * C2)), 0.5 * math.sqrt(C1 / C2)


def db(h: complex) -> float:
    return 20 * math.log10(abs(h))


def band(f: float) -> complex:
    a, b = 1j * f / F_IN, 1j * f / F_F
    return -(R_F / R_IN) * a / ((1 + a) * (1 + b))


def sk(f: float) -> complex:
    x = f / F_0
    return 1 / (1 - x * x + 1j * x / Q)


def rc(f: float) -> complex:
    return 1 / (1 + 1j * f / F_0)


def sketch(lg: float) -> float:
    """The straight-line sketch of the band-pass (dB) at log10 f."""
    return 20 - 20 * max(0.0, math.log10(F_IN) - lg) - 20 * max(0.0, lg - math.log10(F_F))


F_PEAK = math.sqrt(F_IN * F_F)
assert abs(F_PEAK - 734.1) < 1 and round(db(band(F_PEAK)), 1) == 19.6 and round(db(band(1e3)), 1) == 19.5
assert round(abs(band(1e3)), 2) == 9.47 and round(abs(band(F_PEAK)), 2) == 9.55
assert round(F_0) == 1073 and round(Q, 3) == 0.742
assert round(db(sk(1e4)), 1) == -38.8 and round(db(rc(1e4)), 1) == -19.4
assert abs(Q / math.sqrt(1 - 1 / (4 * Q * Q)) - 1.004) < 0.0005

ALT = ("Two graphs of gain in decibels against the frequency on a logarithmic axis. (a) The band-pass, from 10 hertz "
       "to 100 kilohertz: a dashed sketch rises at 20 decibels for each factor of ten up to 159 hertz, is flat at 20 "
       "decibels up to 3.39 kilohertz, and falls at 20 decibels for each factor of ten above. The solid curve lies "
       "under the sketch, 3 decibels down at each corner, and peaks at 19.6 decibels near 734 hertz. (b) The "
       "low-pass, from 100 hertz to 100 kilohertz: two curves are flat at 0 decibels at low frequency and bend "
       "down near 1.07 kilohertz. The solid curve, the Sallen-Key filter, then falls at 40 decibels for each "
       "factor of ten; the dashed curve, an RC filter, falls at 20, so a decade above the corner the solid curve "
       "is near minus 39 decibels and the dashed one near minus 19.")


@figure("e2-05-filter-gain", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def filter_gain(a, b):
    f = ph.Frame(a, (1, 5), (-10, 25), box=(0, 0, 2.1, 1.4))
    f.axes("", r"G_\mathrm{dB}", "", "", xticks=[], yticks=[0, 10, 20], yticklabels=["0", "10", "20"], xat=-10)
    log_ticks(a, f, 1, 5, -10, {1: r"10\ \mathrm{Hz}", 3: r"1\ \mathrm{kHz}", 5: r"100\ \mathrm{kHz}"})
    for lg in range(1, 6):
        a.path([f(lg, -10), f(lg, 25)], color="light", width=style.GRID)
    f.curve(sketch, 1, 5, n=400, color="ink", dash="dashed", width=style.CTRL)
    f.curve(lambda lg: db(band(10 ** lg)), 1, 5, n=400, color="accent", width=style.CURVE)
    for fc, name in ((F_IN, r"159\ \mathrm{Hz}"), (F_F, r"3.39\ \mathrm{kHz}")):
        a.label(f(math.log10(fc), 20), name, pos="above", size="footnotesize", gap=3)
    a.caption = "the band-pass"
    g = ph.Frame(b, (2, 5), (-80, 10), box=(0, 0, 2.1, 1.4))
    g.axes("", r"G_\mathrm{dB}", "", "", xticks=[], yticks=[-80, -60, -40, -20, 0],
           yticklabels=["-80", "-60", "-40", "-20", "0"], xat=-80)
    log_ticks(b, g, 2, 5, -80, {2: r"100\ \mathrm{Hz}", 4: r"10\ \mathrm{kHz}"})
    for lg in range(2, 6):
        b.path([g(lg, -80), g(lg, 10)], color="light", width=style.GRID)
    g.curve(lambda lg: db(rc(10 ** lg)), 2, 5, n=400, color="ink", dash="dashed", width=style.VECTOR * 1.25)
    g.curve(lambda lg: max(db(sk(10 ** lg)), -80), 2, 5, n=400, color="accent", width=style.CURVE)
    b.label(g(4.3, db(rc(10 ** 4.3))), r"\mathrm{RC}", pos="above right", size="footnotesize", gap=2)
    b.label(g(4.2, db(sk(10 ** 4.2))), r"\mathrm{Sallen{-}Key}", pos="left", size="footnotesize", gap=4,
            color="accent")
    b.label(g(math.log10(F_0), 0), "f_0", pos="above", size="footnotesize", gap=3)
    b.caption = "the low-pass"
