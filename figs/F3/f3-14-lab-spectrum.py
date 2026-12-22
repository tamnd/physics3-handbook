"""F3, Chapter 14, fig:fsr-lab-spectrum. The simulated spectrum of @lab:fsr-square-wave, as phone B shows it.

The first of the five spectra of the square wave of 200 Hz in _f3_14_lab (seed 2052), in decibels below its highest
line, from 0 to 3 kHz, with the floor at -60 dB. The highest line is the harmonic 3 at 600 Hz; the fundamental is
10.1 dB below it, the harmonic 5 is 2.7 dB below and the harmonic 7 is 6.6 dB below (asserted). The even harmonics,
which the wave does not have, come from the speaker, 36 to 41 dB below the harmonic 3.
"""

import math

import numpy as np
from _f3_14_lab import F0, LAB, peak

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

FR, AMP = LAB["spec"]
TOP = peak(FR, AMP, 3 * F0)
LEV = {n: 20 * math.log10(peak(FR, AMP, n * F0) / TOP) for n in range(1, 16)}
assert [round(LEV[n], 1) for n in (1, 3, 5, 7)] == [-10.1, 0.0, -2.7, -6.6]
assert all(-42 < LEV[n] < -36 for n in (2, 4, 6))
FLOOR = -60
DB = np.maximum(20 * np.log10(np.maximum(AMP, 1e-12) / TOP), FLOOR)
SEL = (FR >= 100) & (FR <= 3100)

ALT = ("Simulated readings. A spectrum: the level in decibels, from minus 60 to 0, against the frequency from 0 to "
       "3 kilohertz. Sharp lines, each labelled with its harmonic number, stand at 200, 600, 1000 and 1400 hertz and "
       "on at every 400 hertz. The highest is the harmonic 3 at 600 hertz. The fundamental at 200 hertz is 10 "
       "decibels lower, and the harmonics 5 and 7 are 3 and 7 decibels lower. Small lines near minus 40 decibels "
       "stand at 400, 800, 1200 hertz and so on, the even harmonics 2, 4, 6, which come from the speaker.")


@figure("f3-14-lab-spectrum", size=(WIDE, 2.2), alt=ALT)
def lab_spectrum(c):
    f = ph.Frame(c, (0, 3200), (FLOOR, 5), box=(0, 0, 3.4, 1.9))
    f.axes("", "", xticks=(0, 600, 1000, 1400, 2000, 3000), yticks=(-60, -40, -20, 0),
           xticklabels=("0", "600", "1000", "1400", "2000", "3000"), grid=False, over=0.15, xat=FLOOR)
    c.label(f(0, 5) + (0, 0.2), r"\text{level (dB)}", pos="right", gap=2)
    c.label(f(3200, FLOOR) + (0.2, 0), r"f\;(\mathrm{Hz})", pos="right", gap=2)
    f.curve((FR[SEL], DB[SEL]), color="ink", width=style.CTRL)
    for n in range(1, 16):
        col = "accent" if n % 2 else "mutedtext"
        c.label(f(n * F0, LEV[n]), f"{n}", pos="above", gap=2, color=col)
