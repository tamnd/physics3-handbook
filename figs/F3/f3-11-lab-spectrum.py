"""F3, Chapter 11, fig:eig-lab-spectrum. The simulated video of @lab:eig-tower: the motion, its spectrum, the comparison.

The readings come from _f3_11 (seed 2032). (a) The shift of the top floor, read to 0.1 mm, in the first 2 s after the
tap on floor 1: it starts at zero, its largest shift in the whole record is 3.6 mm, and its slow sway is mode 1. (b)
The amplitude spectrum of the 4 s record of the top floor (Hann window, padded to 16 times), on a log scale from
1e-4 to 3 mm; the peaks of the top floor, by a parabola through the log of the three highest points, are at 4.424,
12.377 and 17.824 Hz, shown rounded to 4.42, 12.38 and 17.82. (c) The measured means 4.422, 12.374 and 17.824 Hz (the
three taps, each mode read on the floor where its peak is highest: the table of the text) less the model, in percent
of the model, with error bars of the model (0.032, 0.117 and 0.165 Hz) and of the mean added in quadrature: the
model from the static pull only (open circles, 4.471, 12.524 and 18.171 Hz: -1.1, -1.2 and -1.9 percent, -1.5, -1.3
and -2.1 uncertainties) and with the column mass (dots, 4.413, 12.343 and 17.869 Hz: +0.20, +0.26 and -0.25
percent, a quarter of an uncertainty each). Asserted with them: the ratios 2.798 and 4.031 measured, 2.801 and 4.065
in the model; the trace of M^-1 K, 20016 and 19389 per second squared, against the sum of the measured omega^2,
19359 (3.4 and 0.2 percent more); the errors of the means 0.001, 0.004 and 0.009 Hz; the gaps 0.049, 0.150 and
0.347 Hz.
"""

import numpy as np
from _f3_11 import BANDS, DM, LAB, kmat, peak

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = LAB["t"]
TOP = LAB["taps"][0]["x"][2]
FR, AMP = LAB["taps"][0]["specs"][2]
PK = [peak(FR, AMP, lo, hi) for lo, hi in BANDS]
assert [round(p, 3) for p, _ in PK] == [4.424, 12.377, 17.824] and round(float(np.abs(TOP).max()), 1) == 3.6
FPK, FM, UFM, FCOL = LAB["fpk"], LAB["fm"], LAB["ufm"], LAB["fcol"]
assert np.allclose(np.round(FPK, 3), [[4.424, 12.376, 17.840], [4.421, 12.367, 17.809], [4.422, 12.381, 17.822]])
FMEAN = LAB["fmean"]
UMEAN = LAB["fsd"] / np.sqrt(3)
assert np.allclose(np.round(FMEAN, 3), [4.422, 12.374, 17.824])
assert np.allclose(np.round(UMEAN, 3), [0.001, 0.004, 0.009])
assert np.allclose(np.round(FM, 3), [4.471, 12.524, 18.171]) and np.allclose(np.round(UFM, 3), [0.032, 0.117, 0.165])
assert np.allclose(np.round(FCOL, 3), [4.413, 12.343, 17.869])
U = np.sqrt(UFM ** 2 + UMEAN ** 2)
DEV = (FMEAN / FM - 1) * 100
DEVC = (FMEAN / FCOL - 1) * 100
assert np.allclose(np.round(FM - FMEAN, 3), [0.049, 0.150, 0.347])
assert np.allclose(np.round(DEV, 1), [-1.1, -1.2, -1.9])
assert np.allclose(np.round((FMEAN - FM) / U, 1), [-1.5, -1.3, -2.1])
assert np.allclose(DEVC, [0.20, 0.26, -0.25], atol=0.006) and np.all(np.abs((FMEAN - FCOL) / U) < 0.3)
assert np.allclose(np.round(FMEAN[1:] / FMEAN[0], 3), [2.798, 4.031])
assert np.allclose(np.round(FM[1:] / FM[0], 3), [2.801, 4.065])
K, MW = LAB["k"], LAB["mw"]
TR = np.trace(np.diag(1 / MW) @ kmat(K))
TRC = np.trace(np.diag(1 / (MW + DM)) @ kmat(K))
W2 = ((2 * np.pi * FMEAN) ** 2).sum()
assert round(TR) == 20016 and round(TRC) == 19389 and round(W2) == 19359
assert round((TR / W2 - 1) * 100, 1) == 3.4 and round((TRC / W2 - 1) * 100, 1) == 0.2
UDEV = U / FM * 100

ALT = ("Simulated readings, three graphs. (a) The shift of the top floor in millimetres, from minus 4 to 4, against "
       "the time from 0 to 2 seconds after a tap on floor 1: a sway of about 4.4 hertz, with faster wiggles on it, "
       "that slowly dies down. (b) Its spectrum: the size in millimetres on a log scale from 0.0001 to 1, against "
       "the frequency from 0 to 24 hertz, with three sharp peaks labelled 4.42, 12.38 and 17.82 hertz, the first "
       "the highest, near 0.8 millimetres. (c) For the three modes, the measured frequency less the model, in "
       "percent from minus 3 to 1: open circles near minus 1.1, minus 1.2 and minus 1.9 percent for the model from "
       "the static pull, and dots near plus 0.2, plus 0.3 and minus 0.3 percent for the model with the mass of the "
       "columns, all with error bars of about 0.7 to 0.9 percent; a thin line marks zero.")


def lg(v):
    return np.log10(np.maximum(v, 1e-4))


@figure("f3-11-lab-spectrum", size=(FULL, 2.4), panels=3, ratios=(1.1, 1.2, 0.8), share=False, alt=ALT)
def lab_spectrum(a, b, c):
    f = ph.Frame(a, (0, 2.0), (-4.5, 4.5), box=(0, 0, 2.8, 2.3))
    f.axes("t", "x_3", "s", "mm", xticks=[0, 1, 2], yticks=[-4, 0, 4], grid=False, over=0.15, xat=-4.5)
    a.path([f(0, 0), f(2.0, 0)], color="muted", width=style.CONSTR)
    sel = T <= 2.0
    f.curve((T[sel], TOP[sel]), color="ink", width=style.CTRL)
    a.caption = "the top floor"

    g = ph.Frame(b, (0, 24), (-4, 1.0), box=(0, 0, 3.1, 2.3))
    g.axes("f", "", "Hz", "", xticks=[0, 5, 10, 15, 20], yticks=[-4, -3, -2, -1, 0],
           yticklabels=["$10^{-4}$", "", "$10^{-2}$", "", "1"], grid=False, over=0.15)
    b.text(g(0, 1.0) + (0, 0.15), "size (mm)", pos="right", gap=4)
    sel = FR <= 24
    g.curve((FR[sel], lg(AMP[sel])), color="ink", width=style.CTRL)
    for p, h in PK:
        b.label(g(p, np.log10(h)), f"{p:.2f}", pos="above", gap=2, color="accent", size="footnotesize")
    b.caption = "its spectrum"

    h = ph.Frame(c, (0.4, 3.6), (-3.0, 2.0), box=(0, 0, 2.0, 2.3))
    h.axes("", "", xticks=[1, 2, 3], yticks=[-3, -2, -1, 0, 1], xticklabels=["1", "2", "3"], grid=False, over=0.15)
    c.text(h(3.6, -3.0) + (0.15, 0), "mode", pos="right", gap=3)
    c.text(h(0.4, 2.0) + (0, 0.15), "gap (\\%)", pos="right", gap=4)
    c.path([h(0.4, 0), h(3.6, 0)], color="muted", width=style.CONSTR)
    h.errorbars([0.85, 1.85, 2.85], DEV, yerr=UDEV, cap=2.5, r=1.8, hollow=True)
    h.errorbars([1.15, 2.15, 3.15], DEVC, yerr=UDEV, cap=2.5, r=1.8, color="accent")
    c.caption = "measured less model"
