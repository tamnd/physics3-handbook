"""E3, Chapter 13, fig:lim-lab-fit. The record of the water prism lab (tbl:lim-lab-record, a simulated record, not a
measurement) against the index of water from Daimon and Masumura (2007), from _e3_13d.
(a) The index n against the wavelength in air, 395 to 590 nm. The dots are the four rows of the record (n = 1.34172,
1.33916, 1.33353, 1.33243 at 404.66, 435.83, 546.07, 578.0 nm), each with the bar of +-0.0017 (LAB_SIGMA); the curve
is the index of water at 20 C relative to air, daimon at 1.000277 times the wavelength divided by 1.00027. Asserted:
every dot lies 0.0009 to 0.0011 below the curve, inside its bar, and the record spreads 0.0093 from violet to yellow.
(b) 1/(n^2 - 1) against 1/lambda^2, lambda in vacuum in um. The dots are the record, the solid line its least squares
line, B = 0.7530 and lambda0 = 98.3 nm (asserted); the dashed line is the same fit to the four references,
B = 0.7551 and lambda0 = 98.9 nm (asserted). The record lies above the reference by 0.0039 to 0.0044 (asserted), as
n lies lower.
"""

import numpy as np

from _e3_13 import W
from _e3_13d import LAB_NM, LAB_SIGMA, N_AIR, VAC, daimon, lab_record, lab_ref, lab_vac_um, line_fit
from phb.figlib import figure, style
from phb.figlib import physics as ph

_, N_REC = lab_record()
N_REF = lab_ref()
DIFF = [a - b for a, b in zip(N_REC, N_REF, strict=True)]
assert all(-0.0011 < d < -0.0009 for d in DIFF) and max(abs(d) for d in DIFF) < LAB_SIGMA
assert [round(n, 5) for n in N_REC] == [1.34172, 1.33916, 1.33353, 1.33243]
assert round(N_REC[0] - N_REC[-1], 4) == 0.0093

LA = np.linspace(395.0, 590.0, 391)
NA = daimon(LA * VAC / 1000) / N_AIR
# the curve passes through the references at the three single lines (the yellow one is the mean of two lines)
assert all(abs(float(daimon(x * VAC / 1000) / N_AIR) - r) < 1e-6 for x, r in zip(LAB_NM[:3], N_REF[:3]))
assert (round(float(NA[0]), 3), round(float(NA[-1]), 3)) == (1.344, 1.333)
assert abs(float(daimon(LAB_NM[3] * VAC / 1000) / N_AIR) - N_REF[3]) < 5e-6

X = np.array([1 / u ** 2 for u in lab_vac_um()])
Y_REC = np.array([1 / (n * n - 1) for n in N_REC])
Y_REF = np.array([1 / (n * n - 1) for n in N_REF])
B, L0, SL, IC = line_fit(N_REC)
BR, L0R, SLR, ICR = line_fit(N_REF)
assert (round(B, 4), round(L0, 1), round(BR, 4), round(L0R, 1)) == (0.7530, 98.3, 0.7551, 98.9)
assert all(0.0039 < a - b < 0.0045 for a, b in zip(Y_REC, Y_REF, strict=True))
assert round(float(X[0]), 2) == 6.10 and round(float(X[-1]), 2) == 2.99

XB = (2.5, 6.5)
YB = (1.24, 1.30)
assert IC + SL * 6.2 < 1.284 - 0.01 and ICR + SLR * 4.2 > 1.256 + 0.01
assert YB[0] < min(Y_REF.min(), ICR + SLR * XB[1]) and max(Y_REC.max(), IC + SL * XB[0]) < YB[1]

BOX = (0.0, 0.0, 2.2, 1.6)

ALT = ("Two graphs of a simulated record of the water prism lab, not a measurement. (a) The index of water against "
       "the wavelength in air from 395 to 590 nanometres. A smooth curve, the index of water at 20 degrees relative "
       "to air, falls from about 1.344 to 1.333. Four dots with error bars, at 405, 436, 546 and 578 nanometres, "
       "follow it about 0.001 below; each bar reaches 0.0017 above and below its dot, so the curve passes inside "
       "every bar. (b) One over n squared minus 1 against one over the wavelength squared, from 2.5 to 6.5 per square "
       "micrometre. The four dots of the record lie on a straight falling line, which gives B = 0.7530 and lambda0 = "
       "98.3 nanometres. A dashed line fitted in the same way to the reference runs just below it, with B = 0.7551 "
       "and lambda0 = 98.9 nanometres.")


@figure("e3-13-lab-fit", size=(W(1.0), 2.0), panels=2, share=False, alt=ALT)
def lab_fit(a, b):
    f = ph.Frame(a, (395, 590), (1.330, 1.346), box=BOX)
    f.axes(r"\lambda", "n", "nm", xticks=[400, 450, 500, 550], yticks=[1.330, 1.335, 1.340, 1.345],
           yticklabels=["1.330", "1.335", "1.340", "1.345"], grid=False, over=(0.15, 0.1))
    f.curve((LA, NA), color="accent", width=style.CURVE)
    f.errorbars(LAB_NM, N_REC, yerr=LAB_SIGMA, r=1.6, cap=2.6)
    g = ph.Frame(b, XB, YB, box=BOX)
    g.axes(r"1/\lambda^2\;(\mu\mathrm{m}^{-2})", r"1/(n^2 - 1)", xticks=[3, 4, 5, 6],
           yticks=[1.24, 1.26, 1.28, 1.30], yticklabels=["1.24", "1.26", "1.28", "1.30"], grid=False,
           over=(0.15, 0.1))
    g.curve((list(XB), [ICR + SLR * x for x in XB]), color="ink", width=style.VECTOR, dash="dashed")
    g.curve((list(XB), [IC + SL * x for x in XB]), color="accent", width=style.CURVE)
    for x, y in zip(X, Y_REC, strict=True):
        g.point(x, y, r=1.6)
    # the values of each fit in two lines: the record's above the lines at the right, the reference's below them at
    # the left, both clear of the lines (asserted above)
    for x0, ys, b_, l0 in ((4.6, (1.293, 1.284), B, L0), (2.6, (1.256, 1.247), BR, L0R)):
        b.label(g(x0, ys[0]), rf"B = {b_:.4f}", pos="right", gap=0)
        b.label(g(x0, ys[1]), rf"\lambda_0 = {l0:.1f}\ \mathrm{{nm}}", pos="right", gap=0)
