"""F3, Chapter 14, fig:fsr-timbre. Two notes of the same pitch, 220 Hz, with different harmonics: models.

The model guitar: the harmonic amplitudes |sin(n pi/5)|/n of the force of a string plucked at a fifth of its length
on the bridge, divided by the first, so the harmonics 5 and 10 are missing. The model flute: the amplitudes 1, 0.3
and 0.1 of the first three harmonics. Each harmonic is a sine with the sign of sin(n pi/5) (guitar) or + (flute).
The period is 1/220 s = 4.545 ms (asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

F0 = 220.0
PER = 1000 / F0                     # ms
NG = range(1, 13)
GUITAR = {n: math.sin(n * math.pi / 5) / n / math.sin(math.pi / 5) for n in NG}
FLUTE = {1: 1.0, 2: 0.3, 3: 0.1}
assert abs(PER - 4.545) < 1e-3 and abs(GUITAR[2] - 0.809) < 1e-3 and abs(GUITAR[5]) < 1e-12
assert abs(GUITAR[3] - 0.539) < 1e-3 and abs(GUITAR[10]) < 1e-12
TMS = np.linspace(0, 2 * PER, 1201)


def wave(amps):
    return sum(A * np.sin(2 * math.pi * n * F0 * TMS / 1000) for n, A in amps.items())


WG, WF = wave(GUITAR), wave(FLUTE)

ALT = ("Four panels. (a) The waveform of a model guitar note over two periods of 4.5 milliseconds: a jagged shape "
       "with sharp peaks. (b) Its line spectrum: lines at 220, 440, 660 hertz and up, of heights 1, 0.81, 0.54, "
       "0.25, none at 1100 hertz, and small lines above. (c) The waveform of a model flute note: nearly a sine, "
       "a little lopsided. (d) Its spectrum: three lines, 1, 0.3 and 0.1, at 220, 440 and 660 hertz.")


def trace(c, y, cap):
    f = ph.Frame(c, (0, 9.2), (-2.6, 2.6), box=(0, 0, 2.7, 1.05))
    f.axes("", "", xticks=(0, 2.27, 4.55, 6.82, 9.09), yticks=(-2, 0, 2),
           xticklabels=("0", "", "4.55", "", "9.09"), xat=-2.6)
    c.path([f(0, 0), f(9.2, 0)], color="light", width=style.GRID)
    c.label(f(9.2, -2.6) + (0.25, 0), r"t\;(\mathrm{ms})", pos="right", gap=2)
    f.curve((TMS, y), color="accent", width=style.VECTOR)
    c.caption = cap


def lines(c, amps, cap):
    f = ph.Frame(c, (0, 2.8), (0, 1.1), box=(0, 0, 1.55, 1.05))
    f.axes("", "", xticks=(0.22, 0.88, 1.54, 2.2), yticks=(0, 0.5, 1), xticklabels=("0.22", "0.88", "1.54", "2.2"))
    c.label(f(2.8, 0) + (0.2, 0), r"f\;(\mathrm{kHz})", pos="right", gap=2)
    for n, A in amps.items():
        if abs(A) > 1e-9:
            x = n * F0 / 1000
            c.path([f(x, 0), f(x, abs(A))], color="ink", width=style.VECTOR)
    c.caption = cap


@figure("f3-14-timbre", size=(FULL, 3.3), panels=4, cols=2, ratios=(1.6, 1.0), share=False, alt=ALT)
def timbre(a, b, c, d):
    trace(a, WG, "a model guitar")
    lines(b, GUITAR, "its harmonics")
    trace(c, WF, "a model flute")
    lines(d, FLUTE, "its harmonics")
