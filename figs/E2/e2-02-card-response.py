"""E2, Chapter 2, fig:sig-card-response. The gain of a sound card with its output joined to its input, simulated from
the model of fig:sig-card-input: the high-pass of the input at 7.96 Hz, the high-pass of the output at 3.0 Hz, and a
low-pass in front of the converter, modelled as a Butterworth filter of order 24 with its corner at 22 kHz.

The gain is -2.5 dB at 10 Hz and within 0.15 dB of 0 dB from 50 Hz to 20 kHz.
"""

import math

from _e2_02 import db, log_ticks

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

F_IN, F_OUT, F_AA, ORDER = 1 / (2 * math.pi * 20e3 * 1e-6), 3.0, 22e3, 24


def card(f: float) -> complex:
    """The gain of the loop at the frequency f (Hz); the phase of the low-pass is left out, only the size is drawn."""
    hp = (1j * f / F_IN) / (1 + 1j * f / F_IN) * (1j * f / F_OUT) / (1 + 1j * f / F_OUT)
    return hp / math.sqrt(1 + (f / F_AA) ** (2 * ORDER))


assert abs(db(card(10.0)) + 2.5) < 0.05
assert all(abs(db(card(10 ** (math.log10(50) + k * (math.log10(2e4) - math.log10(50)) / 400)))) < 0.15
           for k in range(401))
assert db(card(24e3)) < -15

LO, HI = 0.0, 1.0                            # log10 f where the curve enters the frame at -20 dB, by bisection
for _ in range(60):
    LO, HI = ((LO + HI) / 2, HI) if db(card(10 ** ((LO + HI) / 2))) < -20 else (LO, (LO + HI) / 2)
assert abs(db(card(10 ** LO)) + 20) < 0.01

NAMES = {0: r"1\ \mathrm{Hz}", 1: r"10\ \mathrm{Hz}", 2: r"100\ \mathrm{Hz}", 3: r"1\ \mathrm{kHz}",
         4: r"10\ \mathrm{kHz}"}
TOP = math.log10(24e3)

ALT = ("A graph of the gain in decibels, from minus 20 to plus 2, against the frequency on a logarithmic axis from 1 "
       "hertz to 24 kilohertz, marked simulated. The curve rises from below minus 20 decibels at 1 hertz, passes "
       "minus 2.5 decibels at 10 hertz, is flat at 0 decibels from about 50 hertz to 20 kilohertz, and then drops "
       "steeply, below minus 15 decibels at 24 kilohertz.")


@figure("e2-02-card-response", size=(FULL, 1.9), alt=ALT)
def card_response(c):
    f = ph.Frame(c, (0, TOP), (-20, 2), box=(0, 0, 4.0, 1.4))
    f.axes("", r"G_\mathrm{dB}", "", "", xticks=[], yticks=[-20, -10, -3, 0],
           yticklabels=["-20", "-10", "-3", "0"], xat=-20)
    log_ticks(c, f, 0, 4, -20, NAMES)
    for lg in range(0, 5):
        c.path([f(lg, -20), f(lg, 2)], color="light", width=style.GRID)
    c.path([f(0, -3), f(TOP, -3)], color="light", width=style.GRID)
    f.curve(lambda lg: db(card(10 ** lg)), LO, TOP, n=900)
    f.point(1.0, db(card(10.0)), r=1.5)
    c.label(f(1.0, db(card(10.0))), r"-2.5\ \mathrm{dB}", pos="right", size="footnotesize")
    c.text(f(2.6, -12), "simulated", size="footnotesize", color="muted")
