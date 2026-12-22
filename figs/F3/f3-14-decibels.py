"""F3, Chapter 14, fig:fsr-decibels. The spectra of the square and the triangle wave in decibels.

The level of harmonic n below the first, L_n = 20 log10(A_n/A_1): for the square wave -9.5, -14.0 and -16.9 dB for
n = 3, 5 and 7 (slope -20 dB for each factor 10 of n); for the triangle -19.1, -28.0 and -33.8 dB (asserted). Each line
rises from the floor at -50 dB, as on the screen of a spectrum analyser.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

NS = list(range(1, 16, 2))
SQ = {n: 20 * math.log10(1 / n) for n in NS}
TR = {n: 20 * math.log10(1 / n ** 2) for n in NS}
assert [round(SQ[n], 1) for n in (3, 5, 7)] == [-9.5, -14.0, -16.9]
assert [round(TR[n], 1) for n in (3, 5, 7)] == [-19.1, -28.0, -33.8]
FLOOR = -50

ALT = ("Two spectra against the harmonic number n from 1 to 15, with the level in decibels from minus 50 to 0. "
       "(a) The square wave: lines at the odd harmonics, at 0, minus 9.5, minus 14, minus 16.9 decibels and so on, "
       "falling slowly to minus 23.5 at n = 15. (b) The triangle wave: lines at 0, minus 19.1, minus 28, minus "
       "33.8 and then below minus 40, falling twice as fast.")


def panel(c, lev, cap):
    f = ph.Frame(c, (0, 16.5), (FLOOR, 5), box=(0, 0, 2.1, 1.7))
    f.axes("", "", xticks=(1, 3, 5, 7, 9, 11, 13, 15), yticks=(-50, -40, -30, -20, -10, 0),
           xticklabels=("1", "3", "5", "7", "9", "11", "13", "15"))
    c.label(f(0, 5) + (0, 0.2), r"L_n\;(\mathrm{dB})", pos="right", gap=2)
    c.label(f(16.5, FLOOR) + (0.2, 0), r"n", pos="right", gap=2)
    for n in NS:
        if lev[n] > FLOOR:
            c.path([f(n, FLOOR), f(n, lev[n])], color="accent", width=style.VECTOR)
            c.point(f(n, lev[n]), color="accent", r=1.4)
    c.caption = cap


@figure("f3-14-decibels", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def decibels(a, b):
    panel(a, SQ, "the square wave")
    panel(b, TR, "the triangle")
