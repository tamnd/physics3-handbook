"""Q1, Chapter 12, fig:wpk-opening. A short beep and a short packet of a matter wave, side by side with their spectra.
(a) The pressure of a beep of 1000 Hz, cos(2 pi f t) times the envelope exp(-t^2/(4 sigma_t^2)) with sigma_t = 2 ms,
so that the power has the standard deviation sigma_t. (b) Its power spectrum, a Gaussian at 1000 Hz with the
standard deviation 1/(4 pi sigma_t) = 39.8 Hz. (c) The real part of a Gaussian electron packet, eq:wpk-gauss-x, with
Delta x = 1 nm and the mean wavelength 0.2 nm. (d) Its momentum density, a Gaussian at h/(0.2 nm) = 3.31e-24 kg m/s
with the standard deviation hbar/(2 Delta x) = 5.27e-26 kg m/s. The program checks these numbers.
"""

import math

from _q1_01 import H

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Four graphs in two rows of two, labelled a to d. Graph a: the pressure of a beep against the time in "
       "milliseconds, from minus 8 to 8, an oscillation of about 16 cycles whose size rises and falls in a "
       "bell-shaped curve drawn dashed. Graph b: the power of the beep against the frequency, from 800 to 1200 hertz, "
       "one bell-shaped peak at 1000 hertz. Graph c: the real part of a wave packet against the position in "
       "nanometres, from minus 4 to 4, an oscillation of about 40 crests inside a dashed bell-shaped envelope. Graph "
       "d: the probability density against the momentum, from 3.1 to 3.5 in units of 10 to the minus 24 kilogram "
       "metres per second, one bell-shaped peak near 3.3.")

HBAR = H / (2 * math.pi)
F0, ST = 1000.0, 2.0e-3                  # Hz, s
SF = 1 / (4 * math.pi * ST)              # Hz
DX, LAM = 1.0e-9, 0.2e-9                 # m
P0 = H / LAM                             # kg m/s
SP = HBAR / (2 * DX)                     # kg m/s
assert round(SF, 1) == 39.8
assert round(P0 / 1e-24, 2) == 3.31 and round(SP / 1e-26, 2) == 5.27
assert abs(F0 * 16e-3 - 16) < 1e-9 and abs(8e-9 / LAM - 40) < 1e-9

BOX = (0, 0, 2.15, 1.05)


def beep(t):                             # t in ms
    return math.exp(-t * t / (4 * (ST * 1e3) ** 2)) * math.cos(2 * math.pi * F0 * t * 1e-3)


def env_t(t):
    return math.exp(-t * t / (4 * (ST * 1e3) ** 2))


def spec(f):
    return math.exp(-((f - F0) ** 2) / (2 * SF ** 2))


def packet(x):                           # x in nm
    return math.exp(-x * x / 4) * math.cos(2 * math.pi * x / (LAM * 1e9))


def env_x(x):
    return math.exp(-x * x / 4)


def mom(p):                              # p in 1e-24 kg m/s
    return math.exp(-((p - P0 / 1e-24) ** 2) / (2 * (SP / 1e-24) ** 2))


@figure("q1-12-opening", size=(FULL, 3.4), panels=4, cols=2, share=False, alt=ALT)
def opening(a, b, c, d):
    g = ph.Frame(a, (-8, 8), (-1.1, 1.1), box=BOX)
    g.axes("t", "p", "ms", None, xticks=(-8, -4, 0, 4, 8), yticks=(), grid=False, xat=-1.1)
    for s in (1, -1):
        g.curve(lambda t, s=s: s * env_t(t), -8, 8, color="muted", width=style.CTRL, dash="dashed")
    g.curve(beep, -8, 8, color="ink", width=style.VECTOR, n=1600)
    a.caption = "the beep"
    h = ph.Frame(b, (800, 1200), (0, 1.15), box=BOX)
    h.axes("f", "S", "Hz", None, xticks=(800, 900, 1000, 1100, 1200), yticks=(), grid=False)
    h.curve(spec, 800, 1200, color="accent", width=style.CURVE)
    b.caption = "its spectrum"
    k = ph.Frame(c, (-4, 4), (-1.1, 1.1), box=BOX)
    k.axes("x", r"\mathrm{Re}\,\psi", "nm", None, xticks=(-4, -2, 0, 2, 4), yticks=(), grid=False, xat=-1.1)
    for s in (1, -1):
        k.curve(lambda x, s=s: s * env_x(x), -4, 4, color="muted", width=style.CTRL, dash="dashed")
    k.curve(packet, -4, 4, color="ink", width=style.VECTOR, n=3200)
    c.caption = "an electron packet"
    m = ph.Frame(d, (3.1, 3.5), (0, 1.15), box=BOX)
    m.axes("p", r"|\phi|^2", r"10^{-24}\,kg\,m/s", None, xticks=(3.1, 3.2, 3.3, 3.4, 3.5), yticks=(), grid=False)
    m.curve(mom, 3.1, 3.5, color="accent", width=style.CURVE)
    d.caption = "its momenta"
