"""Q1, Chapter 13, fig:sch-lab-spectra. The simulated sample record of the carrot lab, tbl:sch-lab-record: a model of
the band of beta-carotene, not a measurement. (a) The brightness I0 through clean oil and I1, I2 with one and two
teaspoons of carrot oil. (b) The absorbance A = log10(I0/I) of eq:sch-absorbance for one and two teaspoons, and the
parabola through the highest reading of A1 and its two neighbours, with its top marked. The program checks the
numbers of the Results: A1 = 0.525, 0.529 and 0.437 at 450, 460 and 470 nm, the top at 455.4 nm, the ratios A2/A1
from 1.90 to 2.01 with the mean 1.965 and the standard
error 0.014 (the second teaspoon also adds oil, so the law of Beer and Lambert gives 2 x 255/260 = 1.96), and the box length 1.782 nm for N = 22.
"""

import math

from _q1_01 import H

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs against the wavelength from 400 to 530 nanometres. Graph a: the brightness in counts from 0 to "
       "220. The curve for clean oil rises steeply from 45 at 410 nanometres and is nearly flat near 200 above 440. "
       "The curves for one and two teaspoons dip deeply between 420 and 500 nanometres, to about 57 and 17, and "
       "rejoin the first above 510. Graph b: the absorbance from 0 to 1.2. Two rows of dots rise from 410 "
       "nanometres, peak near 455, dip a little at 470, rise again at 480 and fall to zero at 510. The upper row is "
       "nearly twice the lower. A small parabola through the three highest dots of the lower row has its top marked with a "
       "short vertical line at 455.4 nanometres.")

TAB = [(410, 45, 29, 17), (420, 108, 50, 25), (430, 163, 63, 26), (440, 185, 66, 24), (450, 191, 57, 18),
       (460, 196, 58, 17), (470, 197, 72, 28), (480, 199, 68, 23), (490, 201, 93, 43), (500, 204, 159, 126),
       (510, 203, 197, 191), (520, 205, 206, 205)]
LAM = [r[0] for r in TAB]
A1 = [math.log10(r[1] / r[2]) for r in TAB]
A2 = [math.log10(r[1] / r[3]) for r in TAB]
i = A1.index(max(A1))
assert LAM[i] == 460 and [f"{A1[j]:.3f}" for j in (i - 1, i, i + 1)] == ["0.525", "0.529", "0.437"]
a, b_, c_ = A1[i - 1], A1[i], A1[i + 1]
PEAK = LAM[i] + 10 * (a - c_) / (2 * (a - 2 * b_ + c_))
assert f"{PEAK:.1f}" == "455.4"
CURV = (a - 2 * b_ + c_) / 200                        # the parabola A = TOPA + CURV (lam - PEAK)^2
TOPA = b_ - CURV * (LAM[i] - PEAK) ** 2
RAT = [A2[j] / A1[j] for j in range(len(LAM)) if 420 <= LAM[j] <= 490]
assert len(RAT) == 8 and f"{min(RAT):.2f}" == "1.90" and f"{max(RAT):.2f}" == "2.01"
MR = sum(RAT) / 8
assert f"{MR:.3f}" == "1.965" and f"{math.sqrt(sum((r - MR) ** 2 for r in RAT) / 56):.3f}" == "0.014"
ME, C = 9.1093837015e-31, 299792458.0
assert f"{math.sqrt(PEAK * 1e-9 * H * 23 / (8 * ME * C)) * 1e9:.3f}" == "1.782"


@figure("q1-13-lab-spectra", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def lab_spectra(pa, pb):
    g = ph.Frame(pa, (400, 530), (0, 240), box=(0, 0, 2.2, 1.7))
    g.axes(r"\lambda", "I", "nm", "", xticks=(400, 450, 500), yticks=(0, 100, 200), grid=False)
    for k, col in ((1, "series1"), (2, "series2"), (3, "series3")):
        ys = [r[k] for r in TAB]
        g.curve((LAM, ys), color=col, width=style.VECTOR)
        for x, y in zip(LAM, ys):
            g.point(x, y, color=col, r=1.5)
    pa.label(g(470, 197), "I_0", pos="above", size="footnotesize", gap=3)
    pa.label(g(455, 58), "I_1", pos="above", size="footnotesize", gap=4)
    pa.label(g(455, 37), "I_2", pos="center", size="footnotesize")
    pa.caption = "brightness"
    h = ph.Frame(pb, (400, 530), (0, 1.2), box=(0, 0, 2.2, 1.7))
    h.axes(r"\lambda", "A", "nm", "", xticks=(400, 450, 500), yticks=(0, 0.4, 0.8, 1.2), grid=False)
    for ys, col in ((A1, "series1"), (A2, "series2")):
        for x, y in zip(LAM, ys):
            h.point(x, y, color=col, r=1.8)
    h.curve(lambda x: TOPA + CURV * (x - PEAK) ** 2, LAM[i] - 13, LAM[i] + 13, color="ink", width=style.CTRL, n=60)
    pb.path([h(PEAK, TOPA - 0.08), h(PEAK, TOPA + 0.08)], color="ink", width=style.VECTOR)
    pb.label(h(430, A1[2]), "A_1", pos="left", size="footnotesize", gap=3)
    pb.label(h(430, A2[2]), "A_2", pos="left", size="footnotesize", gap=3)
    pb.caption = "absorbance"
