"""F3, Chapter 14, fig:fsr-lab-ratios. The simulated readings of @lab:fsr-square-wave: the chain and the ratios.

From _f3_14_lab (seed 2052). (a) The peak that a sine of the same setting gives at 200, 600, 1000 and 1400 Hz, the
mean of five, in decibels below the peak at 1000 Hz, with the error of the mean: -21.3, -1.4, 0 and -0.8 dB. The chain
of speaker and microphone passes 200 Hz almost twelve times weaker than 1000 Hz. (b) The ratio A_n/A_1 of the harmonics 3, 5
and 7 to the fundamental, on log-log axes: as read (open circles, 3.207, 2.337 and 1.493) and with the chain divided
out (dots with error bars, 0.327(7), 0.202(3) and 0.141(3)), against the line 1/n of the square wave. All asserted.
"""

import math

import numpy as np
from _f3_14_lab import HS, LAB

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

H, HU = LAB["h"], LAB["h_u"]
HDB = 20 * np.log10(H / H[2])
HDBU = 20 / math.log(10) * HU / H
assert np.allclose(np.round(HDB, 1), [-21.3, -1.4, 0.0, -0.8])
RAW, COR, CU = LAB["raw"], LAB["corr"], LAB["corr_u"]
assert np.allclose(np.round(RAW, 3), [1, 3.207, 2.337, 1.493])
assert np.allclose(np.round(COR, 3), [1, 0.327, 0.202, 0.141]) and np.allclose(np.round(CU, 3), [0, 0.007, 0.003, 0.003])
FS = [n * 200 for n in HS]

ALT = ("Simulated readings, two graphs. (a) The response of the speaker and the microphone: the peak of a sine in "
       "decibels below the peak at 1000 hertz, against the frequency. Four dots with small error bars: minus 21 "
       "decibels at 200 hertz, near minus 1.4 at 600, 0 at 1000 and minus 0.8 at 1400. (b) The ratio of the "
       "harmonic n to the fundamental against n from 1 to 7, on log-log axes. Open circles, the ratios as read, lie "
       "high, at 3.2, 2.3 and 1.5. Dots with error bars, the ratios after the response is divided out, lie on a "
       "falling line 1 over n, at 0.33, 0.20 and 0.14.")


@figure("f3-14-lab-ratios", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def lab_ratios(a, b):
    f = ph.Frame(a, (0, 1600), (-25, 3), box=(0, 0, 2.2, 1.9))
    f.axes("", "", xticks=(0, 200, 600, 1000, 1400), yticks=(-25, -20, -15, -10, -5, 0),
           xticklabels=("0", "200", "600", "1000", "1400"), xat=-25)
    a.label(f(0, 3) + (0, 0.2), r"\text{peak (dB)}", pos="right", gap=2)
    a.label(f(1600, -25) + (0.2, 0), r"f\;(\mathrm{Hz})", pos="right", gap=2)
    a.path([f(x, y) for x, y in zip(FS, HDB)], color="muted", width=style.CONSTR)
    f.errorbars(FS, HDB, yerr=HDBU, cap=2.5, r=1.8, color="accent")
    a.label(f(200, HDB[0]), "-21.3", pos="right", gap=4)
    a.caption = "the chain, from the sines"

    lx = (0.0, math.log10(8.0))
    g = ph.Frame(b, lx, (-1.0, 0.7), box=(0, 0, 2.2, 1.9))
    g.axes("", "", xticks=[math.log10(n) for n in (1, 3, 5, 7)], yticks=(-1, -0.5, 0, 0.5),
           xticklabels=("1", "3", "5", "7"), yticklabels=("0.1", "0.3", "1", "3"), xat=-1.0)
    b.label(g(0, 0.7) + (0, 0.2), r"A_n/A_1", pos="right", gap=2)
    b.label(g(lx[1], -1.0) + (0.2, 0), r"n", pos="right", gap=2)
    b.path([g(0, 0), g(lx[1], -lx[1])], color="ink", width=style.CTRL, dash="dashed")
    b.label(g(0.2, -0.2), r"1/n", pos="above right", gap=3)
    xs = [math.log10(n) for n in HS[1:]]
    for x, r in zip(xs, RAW[1:]):
        b.point(g(x, math.log10(r)), color="ink", hollow=True, r=1.8)
    lo = np.log10(COR[1:] - CU[1:])
    hi = np.log10(COR[1:] + CU[1:])
    mid = np.log10(COR[1:])
    g.errorbars(xs, mid, yerr=np.vstack([mid - lo, hi - mid]).max(0), cap=2.5, r=1.8, color="accent")
    b.point(g(0, 0), color="accent", r=1.8)
    b.label(g(xs[0], math.log10(RAW[1])), r"\text{as read}", pos="right", gap=5)
    b.label(g(xs[0], mid[0]), r"\text{divided by the chain}", pos="below left", gap=5, color="accent")
    b.caption = "the harmonics"
