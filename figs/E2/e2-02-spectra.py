"""E2, Chapter 2, fig:sig-spectra. Two spectra of signals that repeat at 1 kHz: the amplitude of each sine.

(a) A square wave between -0.5 V and 0.5 V: amplitude (4 x 0.5/pi)/n = 0.637/n V at the odd n. (b) Pulses from 0 V
to 1 V, on for a tenth of each period: the mean is 0.1 V, and the harmonic n has the amplitude
(2/(n pi)) |sin(n pi/10)| V, 0.197 V at n = 1, falling slowly, and zero at n = 10 and 20.
"""

import math

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

SQ = {n: 2 / (math.pi * n) for n in range(1, 16, 2)}
PU = {n: abs(2 / (math.pi * n) * math.sin(n * math.pi / 10)) for n in range(1, 21)}
assert abs(SQ[1] - 0.637) < 0.001 and abs(SQ[3] - 0.212) < 0.001 and abs(SQ[5] - 0.127) < 0.001
assert abs(PU[1] - 0.197) < 0.001 and PU[10] < 1e-12

ALT = ("Two bar graphs of amplitude in volts against frequency in kilohertz, from 0 to 20. The first, a square "
       "wave, has lines only at 1, 3, 5 and the other odd kilohertz, of heights 0.637, 0.212, 0.127 volts and "
       "smaller, falling as one over the frequency. The second, a train of narrow pulses, has a line at every "
       "kilohertz: about 0.2 volts at first, falling slowly to zero at 10 kilohertz, then small lines again up to 20 "
       "kilohertz, where they vanish once more.")


def stems(c, f, amps: dict):
    for n, v in amps.items():
        if v > 1e-9:
            c.path([f(n, 0), f(n, v)], color="accent", width=2.0)


@figure("e2-02-spectra", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def spectra(a, b):
    f = ph.Frame(a, (0, 20), (0, 0.7), box=(0, 0, 2.0, 1.4))
    f.axes("f", "A", "kHz", "V", xticks=[0, 5, 10, 15, 20], yticks=[0, 0.2, 0.4, 0.6],
           yticklabels=["0", "0.2", "0.4", "0.6"])
    stems(a, f, SQ)
    a.label(f(1, SQ[1]), r"0.637\ \mathrm{V}", pos="right", size="footnotesize")
    a.caption = "a square wave"
    g = ph.Frame(b, (0, 20), (0, 0.25), box=(0, 0, 2.0, 1.4))
    g.axes("f", "A", "kHz", "V", xticks=[0, 5, 10, 15, 20], yticks=[0, 0.1, 0.2], yticklabels=["0", "0.1", "0.2"])
    stems(b, g, PU)
    b.caption = "narrow pulses"
