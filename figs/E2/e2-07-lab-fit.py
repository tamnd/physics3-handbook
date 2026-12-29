"""E2, Chapter 7, fig:nse-lab-fit. The analysis of the simulated sample record of lab:nse-johnson-kb
(_e2_07.johnson_record). (a) The excess (S - S0)/hmean over the floor of the amplifier, corrected for the
capacitance at the input with the reader's 15 pF, against R: room temperature (dots) and ice water (open circles),
with the two lines through the origin, slopes 1.637e-20 and 1.514e-20 J. (b) k_B = excess/(4 R T) from each
resistor, with the scatter of its record as error bars: each band mean holds 1032 bins of 60 segments, so its
relative error is 1/sqrt(60 x 1032) = 0.40 %, and S0, the mean of two records, has 0.28 %. The dashed line is the
exact value 1.380649e-23 J/K, the solid line the fit at room temperature, 1.391e-23 J/K.
"""

import math

from _e2_07lab import BAND_LAB, JOHNSON_RUNS, M_LAB, hmean, johnson_record

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

REC = johnson_record()
REL = 1 / math.sqrt(M_LAB * len(BAND_LAB))
assert abs(REL - 0.0040) < 0.0001
NV2 = 1e-18
ROWS = []                                    # (name, R in ohm, T read, excess in nV^2/Hz, k, error of k), in 1e-23
for name, r, _, t_read, _ in JOHNSON_RUNS:
    if r == 0:
        continue
    ex = REC["excess"][name] / NV2
    err = math.hypot(REC["means"][name] * REL, REC["s0"] * REL / math.sqrt(2)) / hmean(r) / NV2
    k = ex * NV2 / (4 * r * t_read) / 1e-23
    ROWS.append((name, r, t_read, ex, k, k * err / ex))
K_SI = 1.380649
K_FIT = REC["k"] / 1e-23
assert abs(REC["slope"] - 1.637e-20) < 0.001e-20 and abs(REC["slope_ice"] - 1.514e-20) < 0.001e-20
assert abs(K_FIT - 1.391) < 0.0005 and abs(REC["k_ice"] / 1e-23 - 1.386) < 0.0005
assert abs(REC["slope_ice"] / REC["slope"] - 0.925) < 0.001
assert [round(x[4], 3) for x in ROWS] == [1.407, 1.403, 1.399, 1.389, 1.393, 1.391, 1.397, 1.383]
assert all(abs(x[4] - K_FIT) < 2 * x[5] for x in ROWS)
assert abs(ROWS[0][5] - 0.0089) < 0.0003 and abs(ROWS[5][5] - 0.0056) < 0.0003
NAMES = [r"10\ \mathrm{k}\Omega", r"47\ \mathrm{k}\Omega", r"100\ \mathrm{k}\Omega", r"220\ \mathrm{k}\Omega",
         r"470\ \mathrm{k}\Omega", r"1\ \mathrm{M}\Omega", r"470\ \mathrm{k}\Omega", r"1\ \mathrm{M}\Omega"]

ALT = ("Two graphs. (a) The excess noise over the floor, in thousands of nanovolts squared per hertz from 0 to 18, "
       "against the resistance from 0 to 1000 kilohms. Six dots at room temperature lie on a straight line through "
       "the origin that reaches about 16.3 at 1 megohm. Two open circles for ice water, at 470 kilohms and 1 megohm, "
       "lie on a second line through the origin, 7.5 percent lower. (b) Eight rows, one for each resistor, the last "
       "two in ice, against Boltzmann's constant from 1.36 to 1.42 in units of ten to the minus 23 joules per "
       "kelvin. Each row has a dot with a horizontal error bar of about 0.006 to 0.009. The dots lie between 1.383 "
       "and 1.407. A solid line at 1.391 marks the fit, and a dashed line at 1.381 the exact value.")


@figure("e2-07-lab-fit", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def lab_fit(a, b):
    f = ph.Frame(a, (0, 1000), (0, 18), box=(0, 0, 2.2, 2.1))
    f.axes("R", r"\mathrm{excess}", r"k\text{Ω}", r"10^3\ nV^2/Hz", xticks=[0, 500, 1000], yticks=[0, 6, 12, 18], grid=False)
    f.curve(lambda r: REC["slope"] * r * 1e3 / NV2 / 1e3, 0, 1000, n=2, color="accent", width=style.CURVE)
    f.curve(lambda r: REC["slope_ice"] * r * 1e3 / NV2 / 1e3, 0, 1000, n=2, color="ink", width=style.CTRL,
            dash="dashed")
    for name, r, _, ex, _, _ in ROWS:
        f.point(r / 1e3, ex / 1e3, color="ink", hollow="ice" in name, r=1.8)
    a.text(f(700, 16.5), "room", pos="left", size="footnotesize", color="accent")
    a.text(f(1000, 12.5), "ice", pos="below left", size="footnotesize")
    a.caption = r"excess against $R$"

    g = ph.Frame(b, (1.36, 1.42), (0.3, 8.7), box=(0, 0, 2.0, 2.1))
    g.axes(r"k_\mathrm{B}", "", r"10^{-23}\ J/K", "", xticks=[1.36, 1.38, 1.40, 1.42],
           xticklabels=["1.36", "1.38", "1.40", "1.42"], yticks=[], grid=False)
    b.segment(g(K_SI, 0.3), g(K_SI, 8.7), color="ink", width=style.CTRL, dash="dashed")
    b.segment(g(K_FIT, 0.3), g(K_FIT, 8.7), color="accent", width=style.CTRL)
    for i, ((name, _, _, _, k, e), tex) in enumerate(zip(ROWS, NAMES, strict=True)):
        y = 8 - i
        g.errorbars([k], [y], xerr=[e], color="ink", r=1.8)
        b.label(g(1.36, y), tex + (r"\ \mathrm{ice}" if "ice" in name else ""), pos="left", size="footnotesize")
    b.text(g(K_SI, 8.7), "exact", pos="above left", size="footnotesize")
    b.text(g(K_FIT, 8.7), "fit", pos="above right", size="footnotesize", color="accent")
    b.caption = r"$k_\mathrm{B}$ from each resistor"
