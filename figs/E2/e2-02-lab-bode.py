"""E2, Chapter 2, fig:sig-lab-bode. The simulated record of lab:sig-bode, the table of the text, with the models.

The record is simulated from the models with the load of the right channel, R_in = 20 kohm, and a coil with
R_coil = 30 ohm, plus small deviations, and rounded to 0.1 dB and 1 degree. The low-pass is 1.0 kohm and 100 nF,
H = 1/(1 + R/R_in + i w R C); the band-pass is 10 mH, 100 nF and 100 ohm, H = R'/(R' + R_coil + i w L + 1/(i w C)) with
R' = R || R_in = 99.5 ohm. The ideal models leave out R_in and R_coil.
"""

import math

from _e2_02 import db, log_ticks, phase

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R_IN, R_LO, C_LO = 20e3, 1.0e3, 100e-9
R_BP, R_L, L_BP, C_BP = 100.0, 30.0, 10e-3, 100e-9


def lowpass(f: float, load: bool = True) -> complex:
    w = 2 * math.pi * f
    return 1 / (1 + (R_LO / R_IN if load else 0.0) + 1j * w * R_LO * C_LO)


def bandpass(f: float, load: bool = True) -> complex:
    w = 2 * math.pi * f
    r = R_BP * R_IN / (R_BP + R_IN) if load else R_BP
    return r / (r + (R_L if load else 0.0) + 1j * w * L_BP + 1 / (1j * w * C_BP))


# the record of the text: f (kHz), gain (dB), phase (degrees)
LOW = ((0.1, -0.4, -3), (0.2, -0.5, -7), (0.5, -0.8, -16), (1, -1.7, -31), (1.59, -3.2, -43), (2, -4.3, -50),
       (5, -10.4, -72), (10, -16.1, -80), (20, -22.0, -86))
BAND = ((1, -23.7, 86), (2, -16.8, 79), (3, -11.3, 70), (4, -5.8, 48), (4.5, -3.5, 29), (5, -2.3, 2), (5.5, -3.0, -24),
        (6, -4.7, -41), (7, -8.0, -59), (10, -13.8, -74), (20, -21.5, -84))
for rec, model in ((LOW, lowpass), (BAND, bandpass)):
    for fk, g, p in rec:
        assert abs(g - db(model(1e3 * fk))) < 0.11 and abs(p - phase(model(1e3 * fk))) < 1.2, (fk, g, p)
assert db(bandpass(600.0)) > -30 and db(bandpass(600.0, load=False)) > -30
assert abs(db(lowpass(1.0)) + 0.42) < 0.005 and abs(db(bandpass(5032.9)) + 2.29) < 0.01

NAMES = {1: r"10\ \mathrm{Hz}", 2: r"100\ \mathrm{Hz}", 3: r"1\ \mathrm{kHz}", 4: r"10\ \mathrm{kHz}"}
LO, HI = math.log10(50.0), math.log10(2.5e4)

ALT = ("Two graphs against the frequency on a logarithmic axis from 50 hertz to 25 kilohertz, each marked simulated. "
       "The first is the gain in decibels from minus 30 to plus 3. The dots of the low-pass start near minus 0.4 "
       "decibels and fall past minus 3 near 1.6 kilohertz to minus 22 at 20 kilohertz, on a solid model curve; a "
       "dashed ideal curve runs slightly above them below a few kilohertz. The open dots of the band-pass rise from "
       "minus 24 decibels at 1 kilohertz to a top of minus 2.3 at 5 kilohertz and fall again, on a solid curve, while "
       "the dashed ideal curve peaks at 0 decibels and is narrower. The second graph shows the phases, from plus 90 "
       "to minus 90 degrees: the low-pass falls from 0 to near minus 90, and the band-pass falls from near plus 90 "
       "through 0 at 5 kilohertz to near minus 90, each on its model.")


def frame(c, y0, y1, ticks, labels, ylab):
    f = ph.Frame(c, (LO, HI), (y0, y1), box=(0, 0, 2.1, 1.5))
    f.axes("", ylab, "", "", xticks=[], yticks=ticks, yticklabels=labels, xat=y0)
    log_ticks(c, f, 2, 4, y0, NAMES)
    for hz in (50, 60, 70, 80, 90, 2e4):
        c.tick(f(math.log10(hz), y0), (0, 1), length=1.6)
    for lg in range(2, 5):
        c.path([f(lg, y0), f(lg, y1)], color="light", width=style.GRID)
    return f


def draw(c, f, pick):
    for model in (lowpass, bandpass):
        # the gain of the band-pass is below the frame under 600 Hz, so its curves start there
        x0 = math.log10(600.0) if (model is bandpass and pick is db) else LO
        f.curve(lambda lg, m=model: pick(m(10 ** lg)), x0, HI, n=600, color="accent")
        f.curve(lambda lg, m=model: pick(m(10 ** lg, load=False)), x0, HI, n=600, color="ink", dash="dashed",
                width=style.VECTOR)
    for fk, g, p in LOW:
        f.point(math.log10(1e3 * fk), g if pick is db else p, r=1.6)
    for fk, g, p in BAND:
        f.point(math.log10(1e3 * fk), g if pick is db else p, r=1.6, hollow=True)


@figure("e2-02-lab-bode", size=(FULL, 2.1), panels=2, share=False, alt=ALT)
def lab_bode(a, b):
    f = frame(a, -30, 3, [-30, -20, -10, 0], ["-30", "-20", "-10", "0"], r"G_\mathrm{dB}")
    draw(a, f, db)
    a.text(f(2.2, -24), "simulated", size="footnotesize", color="muted")
    a.caption = "gain"
    g = frame(b, -100, 100, [-90, 0, 90], [r"-90^\circ", r"0^\circ", r"90^\circ"], r"\arg H")
    b.path([g(LO, 0), g(HI, 0)], color="light", width=style.GRID)
    draw(b, g, phase)
    b.text(g(2.2, -75), "simulated", size="footnotesize", color="muted")
    b.caption = "phase"
