"""E2, Chapter 7, fig:nse-shot-record. The simulated sample record of lab:nse-shot-e (_e2_07.shot_record). (a) The band
mean S, referred to the input, against the photocurrent I = V/R_L for the dark run and six brightnesses of the LED,
with the straight line of least squares, S = 252.0 nV^2/Hz + (3.240e-11 V^2/Hz per A) I; the dashed level is the dark
run, the amplifier and the Johnson noise of R_L. (b) The residuals from the line, with the scatter of each record,
0.40 % of S (1032 bins of 60 segments), as error bars. e = slope/(2 R_L^2) = 1.627e-19 C with R_L read as 9.98 kohm.
"""

import math

from _e2_07 import QE
from _e2_07lab import BAND_LAB, M_LAB, RL_READ, shot_record

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

REC = shot_record()
NV2 = 1e-18
REL = 1 / math.sqrt(M_LAB * len(BAND_LAB))
PTS = [(i / 1e-6, s / NV2) for _, _, i, s in REC["rows"]]            # (uA, nV^2/Hz)
A, B = REC["a"] / NV2, REC["b"] * 1e-6 / NV2                         # nV^2/Hz, and nV^2/Hz per uA
RES = [(x, y - A - B * x, y * REL) for x, y in PTS]
assert abs(A - 252.0) < 0.05 and abs(REC["b"] - 3.240e-11) < 0.001e-11
assert abs(REC["sb"] / REC["b"] - 0.0016) < 0.0001
assert abs(REC["e"] - 1.627e-19) < 0.0005e-19 and abs(REC["e"] / QE - 1.0152) < 0.0001
assert abs(REC["b"] / (2 * RL_READ ** 2) - REC["e"]) < 1e-30
assert [round(x, 2) for x, _ in PTS] == [0.0, 2.11, 5.23, 10.45, 19.9, 35.48, 49.85]
assert all(abs(r) < 2 * e for _, r, e in RES) and max(abs(r) for _, r, _ in RES) < 4.0
assert abs(PTS[-1][1] - 1869.2) < 0.05

ALT = ("Two graphs against the photocurrent from 0 to 50 microamperes. (a) The noise density in nanovolts squared per "
       "hertz from 0 to 2000. Seven dots lie on a straight line that starts at 252 for the dark run and reaches "
       "about 1870 at 50 microamperes; a dashed level at 252 marks the dark run. (b) The residuals from the line, "
       "from minus 10 to plus 10 nanovolts squared per hertz. The seven dots lie within 4 of zero, with error bars "
       "that grow from about 1 at the left to 7.5 at the right.")


@figure("e2-07-shot-record", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def shot_record_fig(a, b):
    f = ph.Frame(a, (0, 50), (0, 2000), box=(0, 0, 2.2, 1.7))
    f.axes("I", r"\bar{S}", r"\text{µA}", r"nV^2/Hz", xticks=[0, 25, 50], yticks=[0, 1000, 2000], grid=False)
    f.curve(lambda x: A, 0, 50, n=2, color="ink", width=style.CTRL, dash="dashed")
    f.curve(lambda x: A + B * x, 0, 50, n=2, color="accent", width=style.CURVE)
    for x, y in PTS:
        f.point(x, y, color="ink", r=1.8)
    a.text(f(50, A), "dark", pos="above left", size="footnotesize")
    a.label(f(22, A + B * 22), r"\mathrm{slope}\ 2eR_\mathrm{L}^2", pos="above left", size="footnotesize",
            color="accent")
    a.caption = "the band means"

    g = ph.Frame(b, (0, 50), (-10, 10), box=(0, 0, 2.2, 1.7))
    g.axes("I", r"\mathrm{residual}", r"\text{µA}", r"nV^2/Hz", xticks=[0, 25, 50], yticks=[-10, 0, 10], grid=False)
    g.curve(lambda x: 0.0, 0, 50, n=2, color="accent", width=style.CTRL)
    g.errorbars([x for x, _, _ in RES], [r for _, r, _ in RES], yerr=[e for _, _, e in RES], color="ink", r=1.8)
    b.caption = "the residuals from the line"
